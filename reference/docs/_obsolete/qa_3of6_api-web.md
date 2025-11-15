# API & Web Interface Testing for rapyuta.io Platform

**For Round 3 Interview with Abhishek Sharma - PA-AMR Architect**

---

## 🌐 The Big Picture: Testing a Cloud Robotics Platform

rapyuta.io is fundamentally a **distributed system** with three layers:

```
┌─────────────────────────────────────────────────┐
│  ERP/MRP/WMS Systems (Customer)                 │
│  - SAP, Oracle, custom MRP                      │
│  - Sends pick/place tasks                       │
└────────────────┬────────────────────────────────┘
                 │ REST API / Webhooks
┌────────────────▼────────────────────────────────┐
│  rapyuta.io Cloud Layer                         │
│  - REST APIs (task submission)                  │
│  - Fleet Coordinator (task allocation)          │
│  - Web Dashboard (operator monitoring)          │
│  - Database (fleet state, task history)         │
│  - Message Broker (ROS2 DDS bridge)             │
└────────────────┬────────────────────────────────┘
                 │ Network (5G/WiFi)
┌────────────────▼────────────────────────────────┐
│  Edge Layer (Robots in Warehouse)               │
│  - io_amr software stack                        │
│  - Perception, navigation, control              │
│  - Peer-to-peer communication                   │
└─────────────────────────────────────────────────┘
```

**Testing strategy must cover all three layers + integration between them.**

---

## 🔌 1. REST API Testing (rapyuta.io Backend)

### A. API Contract Testing

**Tools:**
- **pytest + requests library** - Python API testing (your movie_db_qa expertise!)
- **Postman / Newman** - API testing with CI integration (detailed below)
- **Swagger/OpenAPI** - API documentation & contract validation (detailed below)

**Example test structure:**
```python
import pytest
import requests
from jsonschema import validate

BASE_URL = "https://api.rapyuta.io/v1"
AUTH_TOKEN = "your_api_token"

@pytest.fixture
def auth_headers():
    return {"Authorization": f"Bearer {AUTH_TOKEN}"}

def test_submit_task_valid(auth_headers):
    """Test valid task submission"""
    payload = {
        "task_type": "pick",
        "item_sku": "SKU-12345",
        "source_location": "A-01-02",
        "destination_location": "B-05-03",
        "priority": "normal",
        "deadline": "2025-11-04T18:00:00Z"
    }

    response = requests.post(
        f"{BASE_URL}/tasks",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert "task_id" in response.json()
    assert response.json()["status"] == "queued"

def test_submit_task_invalid_location(auth_headers):
    """Test error handling for invalid location"""
    payload = {
        "task_type": "pick",
        "item_sku": "SKU-12345",
        "source_location": "INVALID-LOCATION",  # Bad location
        "destination_location": "B-05-03",
    }

    response = requests.post(
        f"{BASE_URL}/tasks",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 400
    assert "error" in response.json()
    assert "location" in response.json()["error"].lower()

def test_api_rate_limiting(auth_headers):
    """Test rate limiting (e.g., 100 requests/minute)"""
    for i in range(150):
        response = requests.get(f"{BASE_URL}/fleet/status", headers=auth_headers)

        if i < 100:
            assert response.status_code == 200
        else:
            # Should be rate limited after 100 requests
            assert response.status_code == 429
            assert "rate limit" in response.json()["error"].lower()
            break

def test_task_status_polling(auth_headers):
    """Test task status updates"""
    # Submit task
    task_id = submit_test_task(auth_headers)

    # Poll for status updates
    timeout = 60  # seconds
    start_time = time.time()

    while time.time() - start_time < timeout:
        response = requests.get(
            f"{BASE_URL}/tasks/{task_id}",
            headers=auth_headers
        )

        assert response.status_code == 200
        status = response.json()["status"]

        if status == "completed":
            break

        time.sleep(1)

    assert status in ["completed", "in_progress"]  # Should not be stuck in "queued"
```

**What to test:**
- ✅ Valid requests (happy path)
- ✅ Invalid requests (malformed JSON, missing fields, type errors)
- ✅ Authentication/Authorization (invalid tokens, expired tokens, insufficient permissions)
- ✅ Error handling (meaningful error messages, correct HTTP status codes)
- ✅ Rate limiting (prevent API abuse)
- ✅ Idempotency (same request twice = same result, no duplicate tasks)
- ✅ Schema validation (response matches documented schema)

---

### B. API Performance / Load Testing

**Tools:**
- **locust** - Python-based load testing
- **k6** - Modern load testing tool
- **JMeter** - Traditional load testing (heavy)

**Example locust test:**
```python
from locust import HttpUser, task, between

class RapyutaAPIUser(HttpUser):
    wait_time = between(1, 3)  # 1-3 seconds between requests

    def on_start(self):
        """Login and get auth token"""
        response = self.client.post("/auth/login", json={
            "username": "test_user",
            "password": "test_password"
        })
        self.token = response.json()["token"]

    @task(3)  # Weight: 3x more likely than other tasks
    def get_fleet_status(self):
        """Most common operation - check fleet status"""
        self.client.get(
            "/fleet/status",
            headers={"Authorization": f"Bearer {self.token}"}
        )

    @task(2)
    def submit_task(self):
        """Submit a new task"""
        self.client.post(
            "/tasks",
            json={
                "task_type": "pick",
                "item_sku": f"SKU-{random.randint(1000, 9999)}",
                "source_location": "A-01-02",
                "destination_location": "B-05-03",
            },
            headers={"Authorization": f"Bearer {self.token}"}
        )

    @task(1)
    def get_task_history(self):
        """Query task history (expensive operation)"""
        self.client.get(
            "/tasks?limit=100&status=completed",
            headers={"Authorization": f"Bearer {self.token}"}
        )

# Run with: locust -f api_load_test.py --host=https://api.rapyuta.io
# Simulate 100 concurrent users submitting tasks
```

**Load test scenarios:**
- Can the API handle **100 task submissions per minute**?
- Can coordinator allocate tasks to 20 robots without queueing delay?
- What's the response time at P95, P99 under load?
- Does performance degrade gracefully under overload?
- Spike test: What if ERP batch-submits 500 tasks at once?

**Target SLAs:**
- Task submission: < 100ms (P95)
- Fleet status query: < 50ms (P95)
- Task history query: < 500ms (P95)
- System remains responsive at 2× normal load

---

### C. API Integration Testing (End-to-End)

**Full workflow test:**
```python
def test_end_to_end_task_workflow():
    """Test: MRP → rapyuta.io → robot execution → status callback"""

    # 1. MRP submits task via API
    task_id = submit_task_via_api({
        "task_type": "pick",
        "item_sku": "SKU-TEST-001",
        "source_location": "A-01-02",
        "destination_location": "B-05-03",
    })

    # 2. Verify task appears in coordinator queue
    assert task_in_coordinator_queue(task_id)

    # 3. Wait for task to be assigned to robot
    robot_id = wait_for_task_assignment(task_id, timeout=10)
    assert robot_id is not None

    # 4. Monitor robot execution (via telemetry)
    assert wait_for_robot_at_location(robot_id, "A-01-02", timeout=30)
    assert wait_for_robot_at_location(robot_id, "B-05-03", timeout=60)

    # 5. Verify task marked as completed
    task_status = get_task_status(task_id)
    assert task_status["status"] == "completed"
    assert task_status["completed_by"] == robot_id

    # 6. Verify callback to MRP
    assert callback_received_by_mrp(task_id, expected_status="completed")
```

**What to test:**
- Task flows through entire system (API → coordinator → robot → callback)
- Retry logic if steps fail (robot dies mid-task → reassigned)
- Timeout handling (task stuck → escalate to operator)
- Webhook/callback delivery (status updates reach customer ERP)

---

## 🖥️ 2. Web Dashboard Testing

### A. UI Automation Testing

**Tools:**
- **Playwright** - Modern browser automation (your movie_db_qa expertise!)
- **Selenium** - Traditional browser automation
- **Cypress** - JavaScript-based E2E testing

**Example Playwright test:**
```python
import pytest
from playwright.sync_api import Page, expect

@pytest.fixture
def authenticated_page(page: Page):
    """Login to dashboard"""
    page.goto("https://dashboard.rapyuta.io")
    page.fill('input[name="email"]', "test@example.com")
    page.fill('input[name="password"]', "test_password")
    page.click('button[type="submit"]')
    expect(page).to_have_url("https://dashboard.rapyuta.io/fleet")
    return page

def test_fleet_status_dashboard(authenticated_page: Page):
    """Test fleet monitoring dashboard"""
    page = authenticated_page

    # Verify fleet overview visible
    expect(page.locator(".fleet-summary")).to_be_visible()

    # Check robot count
    robot_count = page.locator(".robot-count").inner_text()
    assert int(robot_count) >= 18  # At least 18 robots active

    # Check utilization metric
    utilization = page.locator(".fleet-utilization").inner_text()
    assert "%" in utilization

def test_task_queue_visualization(authenticated_page: Page):
    """Test task queue display"""
    page = authenticated_page
    page.goto("https://dashboard.rapyuta.io/tasks")

    # Submit a test task via UI
    page.click('button:text("New Task")')
    page.fill('input[name="sku"]', "SKU-TEST-002")
    page.select_option('select[name="source"]', "A-01-02")
    page.select_option('select[name="destination"]', "B-05-03")
    page.click('button:text("Submit")')

    # Verify task appears in queue
    expect(page.locator('text="SKU-TEST-002"')).to_be_visible(timeout=5000)

    # Verify task status updates (polling)
    expect(page.locator('.task-status:text("In Progress")')).to_be_visible(timeout=30000)

def test_robot_detail_view(authenticated_page: Page):
    """Test individual robot monitoring"""
    page = authenticated_page
    page.goto("https://dashboard.rapyuta.io/fleet")

    # Click on first robot
    page.click('.robot-card:first-child')

    # Verify detail view loads
    expect(page.locator('.robot-detail')).to_be_visible()

    # Check telemetry displays
    expect(page.locator('.battery-level')).to_be_visible()
    expect(page.locator('.current-location')).to_be_visible()
    expect(page.locator('.current-task')).to_be_visible()

    # Check live position updates (wait for position to change)
    initial_pos = page.locator('.position-x').inner_text()
    page.wait_for_timeout(5000)  # Wait 5 seconds
    updated_pos = page.locator('.position-x').inner_text()
    # Position should update if robot is moving
    # (or stay same if idle - both are valid)

def test_emergency_stop_button(authenticated_page: Page):
    """Test emergency stop functionality"""
    page = authenticated_page
    page.goto("https://dashboard.rapyuta.io/fleet")

    # Verify E-Stop button present
    expect(page.locator('button.emergency-stop')).to_be_visible()

    # Click E-Stop (in test environment!)
    page.click('button.emergency-stop')

    # Confirm dialog
    page.click('button:text("Confirm Emergency Stop")')

    # Verify all robots stop
    page.wait_for_timeout(2000)

    # Check fleet status shows "STOPPED"
    expect(page.locator('.fleet-status:text("EMERGENCY STOP")')).to_be_visible()
```

**What to test:**
- Operator workflows (monitor fleet, assign tasks, handle alerts)
- Dashboard updates (real-time metrics refresh correctly?)
- Responsive design (works on tablets for warehouse supervisors)
- Error states (what if robot telemetry missing? graceful degradation)
- Performance (can dashboard handle 100 robots without lag?)

---

### B. Cross-Browser Testing

**Test matrix:**
- Chrome (primary)
- Firefox
- Safari (macOS/iOS)
- Edge (Windows warehouse terminals)

**Use Playwright's browser context:**
```python
@pytest.mark.parametrize("browser_type", ["chromium", "firefox", "webkit"])
def test_dashboard_cross_browser(browser_type, playwright):
    browser = playwright[browser_type].launch()
    page = browser.new_page()
    page.goto("https://dashboard.rapyuta.io")
    # ... run tests ...
    browser.close()
```

---

## 🔗 3. ERP/MRP/WMS Integration Testing

**Challenge:** Rapyuta writes custom interfaces for each customer's ERP system.

### A. Schema Validation Testing

```python
def test_sap_integration_schema():
    """Test SAP ERP task format parsing"""

    # SAP sends tasks in their specific format
    sap_task = {
        "AUFNR": "0000123456",  # SAP order number
        "MATNR": "SKU-12345",   # Material number
        "LGORT": "A-01-02",     # Storage location
        "MENGE": 1,             # Quantity
    }

    # rapyuta.io must transform to internal format
    rapyuta_task = transform_sap_task(sap_task)

    assert rapyuta_task["task_id"] == "SAP-0000123456"
    assert rapyuta_task["item_sku"] == "SKU-12345"
    assert rapyuta_task["source_location"] == "A-01-02"
    assert rapyuta_task["quantity"] == 1

def test_oracle_integration_schema():
    """Test Oracle WMS task format"""

    oracle_task = {
        "OrderID": 123456,
        "ItemCode": "SKU-12345",
        "PickLocation": "A-01-02",
        "DropLocation": "B-05-03",
    }

    rapyuta_task = transform_oracle_task(oracle_task)

    assert rapyuta_task["task_type"] == "pick_and_place"
    # ... validate transformation ...
```

### B. Error Handling Testing

```python
def test_erp_invalid_location():
    """ERP sends non-existent warehouse location"""

    invalid_task = {
        "item_sku": "SKU-12345",
        "source_location": "Z-99-99",  # Doesn't exist in warehouse map
        "destination_location": "B-05-03",
    }

    response = submit_task_from_erp(invalid_task)

    # Should reject gracefully, not crash
    assert response["status"] == "error"
    assert "location" in response["error_message"].lower()
    assert "Z-99-99" in response["error_message"]

    # Should send error callback to ERP
    assert erp_received_error_callback(task_id, error_type="invalid_location")

def test_erp_duplicate_task_detection():
    """ERP retries same task due to network timeout"""

    task_1 = {"task_id": "ERP-12345", "item_sku": "SKU-001"}

    # Submit task
    response_1 = submit_task_from_erp(task_1)
    assert response_1["status"] == "accepted"

    # ERP times out, retries same task (idempotency test)
    response_2 = submit_task_from_erp(task_1)  # Same task_id!

    # Should detect duplicate, not create second task
    assert response_2["status"] == "duplicate"
    assert response_2["original_task_id"] == response_1["rapyuta_task_id"]

    # Verify only ONE task in system
    tasks = get_tasks_by_erp_id("ERP-12345")
    assert len(tasks) == 1
```

### C. Performance Testing (Batch Submissions)

```python
def test_erp_batch_submission():
    """ERP sends 500 tasks at start of shift"""

    batch_tasks = [
        generate_random_task(i) for i in range(500)
    ]

    start_time = time.time()
    response = submit_task_batch(batch_tasks)
    duration = time.time() - start_time

    # Should handle batch quickly
    assert duration < 5.0  # < 5 seconds for 500 tasks
    assert response["accepted"] == 500
    assert response["rejected"] == 0

    # Verify all tasks queued in coordinator
    time.sleep(2)  # Allow propagation
    queued_tasks = get_coordinator_queue()
    assert len(queued_tasks) >= 500
```

### D. Status Callback Testing

```python
def test_status_callback_to_erp():
    """Test rapyuta.io → ERP status updates"""

    # Submit task from (mock) ERP
    task_id = submit_task_with_callback_url({
        "item_sku": "SKU-12345",
        "callback_url": "http://mock-erp:8080/status",
    })

    # Wait for task to complete
    wait_for_task_completion(task_id, timeout=60)

    # Verify callback was sent to ERP
    callbacks = get_mock_erp_callbacks()

    assert any(
        cb["task_id"] == task_id and cb["status"] == "completed"
        for cb in callbacks
    )

    # Verify callback format matches ERP expectation
    callback = next(cb for cb in callbacks if cb["task_id"] == task_id)
    assert "completion_time" in callback
    assert "robot_id" in callback
```

---

## 🔥 Your PREACT Experience Connection

> "At PREACT, I built a dashboard for managers to classify collision incidents from the delivery van fleet. The key challenges were:
>
> **1. Video playback under low bandwidth:**
> - Large ROSBAG files + video (100MB+)
> - Solution: Progressive loading, thumbnail preview, on-demand full video
>
> **2. Pagination with 1000s of incidents:**
> - Can't load all incidents at once
> - Solution: Server-side pagination, filtering, search
>
> **3. Race conditions:**
> - Two managers classifying same incident simultaneously
> - Solution: Optimistic locking, show conflict resolution UI
>
> **4. Session timeouts:**
> - Managers spend 10+ minutes reviewing video
> - Solution: Activity-based session refresh, save draft classifications
>
> This taught me that web dashboards for fleet management have unique constraints - they're not typical CRUD apps, they're mission-critical real-time systems."

---

## 🎯 Test Pyramid for API/Web

```
         ┌─────────────┐
         │  10% E2E UI │  Playwright full workflows
         │   Testing   │  Slow, brittle, expensive
         └─────────────┘
       ┌───────────────────┐
       │  30% Integration  │  API → DB → Message Broker
       │     Testing       │  Medium speed, good coverage
       └───────────────────┘
   ┌─────────────────────────────┐
   │   60% API Contract Testing  │  Fast, isolated, reliable
   │   (pytest + requests)       │  Run in CI on every PR
   └─────────────────────────────┘
```

**Rationale:**
- API tests are fast (milliseconds), run thousands per day
- Integration tests are slower (seconds), run on every merge
- UI tests are slowest (minutes), run nightly or pre-release
- Focus effort where you get most coverage per dollar

---

## 🛠️ Postman/Newman & Swagger/OpenAPI - Deep Dive

### 📮 Postman - Interactive API Testing

**What it is:** GUI application for building, testing, and documenting APIs

**Key Features:**

**1. Build API Requests with Collections**
```javascript
// Postman Test Script (JavaScript)
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Fleet has active robots", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData.active_robots).to.be.above(0);
});

pm.test("Response time is less than 200ms", function () {
    pm.expect(pm.response.responseTime).to.be.below(200);
});
```

**2. Environment Variables**
```
{{base_url}}  = https://api.rapyuta.io/v1
{{auth_token}} = your_token_here

Request: GET {{base_url}}/fleet/status
         Authorization: Bearer {{auth_token}}
```

---

### 🤖 Newman - Command-Line Runner for CI/CD

**Why Newman matters:** Postman is GUI-based, Newman runs same tests in CI/CD!

```bash
# Install
npm install -g newman

# Run tests
newman run rapyuta-api-tests.json \
  --environment prod.json \
  --reporters cli,json,html

# CI/CD Integration (GitHub Actions)
# .github/workflows/api-tests.yml
name: API Tests
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Install Newman
        run: npm install -g newman
      - name: Run API Tests
        run: newman run tests/rapyuta-api-tests.json
```

**Result:** Every PR automatically runs full API test suite! ✅

---

### 📖 Swagger/OpenAPI - API Contract Definition

**What it is:** Standard format for describing REST APIs (source of truth!)

**Example OpenAPI Spec:**
```yaml
openapi: 3.0.0
info:
  title: rapyuta.io Fleet API
  version: 1.0.0

paths:
  /tasks:
    post:
      summary: Submit a new task
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [task_type, item_sku, source_location, destination_location]
              properties:
                task_type:
                  type: string
                  enum: [pick, place, transport]
                item_sku:
                  type: string
                source_location:
                  type: string
                  pattern: '^[A-Z]-\d{2}-\d{2}$'
      responses:
        '201':
          description: Task created successfully
        '400':
          description: Invalid request
```

**What OpenAPI gives you:**
1. **Auto-generated documentation** (Swagger UI)
2. **Contract validation** (validate responses match spec)
3. **Client code generation** (auto-generate typed clients)
4. **Mock server generation** (test before backend ready)

---

### 🔄 How They Work Together

```
1. Define API Contract (OpenAPI YAML)
   ↓
2a. Generate Docs      2b. Import to Postman
   (Swagger UI)            (API collection)
                            ↓
                       3. Write Test Scripts
                            ↓
                       4. Export Collection (JSON)
                            ↓
                       5. Run with Newman (CI/CD)
```

**Workflow for rapyuta.io:**
1. Backend team writes `rapyuta-api-spec.yaml`
2. Import to Postman → creates collection with all endpoints
3. Add test assertions in Postman
4. Export → `rapyuta-api-tests.json`
5. Run in CI/CD → `newman run rapyuta-api-tests.json`
6. Every PR triggers tests automatically!

---

### 💡 Why This Matters for rapyuta.io

> "For testing rapyuta.io APIs, I'd use Postman/Newman + OpenAPI:
>
> **OpenAPI spec** defines the contract - source of truth for what endpoints exist.
>
> **Postman** lets me build test collections interactively - great for exploration and documentation.
>
> **Newman** runs those same tests in CI/CD - every PR validates the API contract before merge.
>
> This is critical for rapyuta.io because you have multiple API consumers:
> - Web dashboard
> - Mobile apps
> - Customer ERP systems (each with custom integration)
> - Internal services
>
> Contract testing ensures all consumers stay compatible when backend changes."

---

### 🔗 Connection to Your movie_db_qa Project

**You already know this pattern!**

```python
# Your movie_db_qa: pytest + requests
def test_api_endpoint():
    response = requests.get(BASE_URL + "/movies")
    assert response.status_code == 200

# Postman/Newman: Same concept, GUI-friendly
# Both run in CI/CD pipelines
```

**In interview:**
> "I'm comfortable with both approaches - pytest + requests for programmatic testing (my movie_db_qa project uses this), and Postman/Newman for teams that prefer GUI-based test building. Both achieve the same goal: automated API contract testing in CI/CD."

---

## 🛠️ Tool Summary

| Tool | Use Case | Your Experience |
|------|----------|-----------------|
| **pytest + requests** | API contract testing | ✅ movie_db_qa project! |
| **Playwright** | Web UI automation | ✅ movie_db_qa project! |
| **Postman/Newman** | API testing + CI | Standard in industry |
| **locust / k6** | Load/performance testing | Learn if needed |
| **Swagger/OpenAPI** | API documentation & validation | Common in REST APIs |
| **Wireshark** | Debug API/network issues | Useful for integration debugging |

**You already know the core tools (pytest + Playwright)!**

---

## 🎯 Key Interview Talking Points

1. **"API testing is about contracts, not just requests"** - Schema validation, error handling, idempotency
2. **"Web dashboards for fleet management are mission-critical"** - Not just CRUD apps, real-time systems
3. **"Your movie_db_qa project demonstrates these skills"** - pytest + Playwright, BDD approach, CI integration
4. **"ERP integration is where things get messy"** - Each customer has custom schema, need contract testing
5. **"Test pyramid for APIs: 60% contract, 30% integration, 10% UI"** - Focus effort on fast, reliable tests
6. **"PREACT dashboard experience"** - Video playback, pagination, race conditions, session management

---

**Bottom line:** API and web testing for rapyuta.io is about validating a distributed system where the cloud platform connects customer ERPs to robot fleets. Your pytest + Playwright skills from movie_db_qa directly apply!
