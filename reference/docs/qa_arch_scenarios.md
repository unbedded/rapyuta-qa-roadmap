# Round 3 - Technical Scenarios Practice Guide

**Interviewer:** Abhishek Sharma (Staff Engineer, PA-AMR Architect)
**Interview:** Tuesday Nov 4, 5:00 PM PST
**Focus:** QA Architect Thinking + Technical Depth

---

## How to Use This Document

**Practice Method:**
1. Read scenario out loud
2. Pause - formulate your answer (30 seconds thinking time)
3. Answer out loud (aim for 60-90 seconds)
4. Compare to provided answer
5. Iterate until you can deliver smoothly

**Delivery Tips:**
- Use whiteboard/paper if offered
- Ask clarifying questions first (shows QA mindset)
- Structure your answer (step 1, step 2, step 3...)
- Reference real experience when relevant
- Show trade-off thinking

---

## Scenario 1: API Endpoint Test Design - Robot Battery Status

**Setup:**
```
You're testing a REST API endpoint for PA-AMR robot battery status:

GET /api/v1/robots/{robot_id}/battery

Response schema:
{
  "robot_id": "string",
  "battery_percentage": integer (0-100),
  "state": "charging" | "discharging" | "idle" | "error",
  "time_remaining_minutes": integer (0-480),
  "voltage": float (0.0-100.0),
  "temperature_celsius": integer (-20 to 80)
}

Requirements:
- Battery percentage: 0-100 (inclusive)
- Time remaining: 0-480 minutes (8 hours max)
- Temperature: -20°C to 80°C operating range
- State transitions: idle→discharging→charging→idle
- Error state if temperature > 60°C or voltage < 10.0V
```

**Question:** "How would you design test cases for this endpoint using boundary value analysis, equivalence partitioning, and decision tables?"

---

### ANSWER (Practice delivering this in 90 seconds):

"I'd approach this systematically using three test design techniques:

**1. Boundary Value Analysis (BVA) - 5 critical boundaries:**
- Battery: 0%, 1%, 50%, 99%, 100% (valid boundaries)
- Battery: -1%, 101% (invalid - expect error)
- Temperature: -20°C, -19°C, 60°C, 61°C, 80°C, 81°C
- Time remaining: 0, 1, 480, 481 minutes
- Voltage: 0.0, 9.9, 10.0, 10.1, 100.0, 100.1

**2. Equivalence Partitioning (EP) - 3 partitions per field:**
- Battery: {valid: 0-100}, {invalid low: <0}, {invalid high: >100}
- State: {valid states}, {invalid state string}, {null/missing}
- Temperature: {normal: -20 to 60}, {warning: 61-80}, {invalid: >80}

**3. Decision Table - State transitions:**
```
Conditions:
- Battery > 20%: Y/N
- Charging cable: Y/N
- Temp > 60°C: Y/N
- Voltage < 10V: Y/N

Actions:
- State = idle: Y if battery>20%, not charging, temp OK, voltage OK
- State = charging: Y if cable connected, temp OK
- State = discharging: Y if battery<=20%, no cable
- State = error: Y if temp>60 OR voltage<10
```

This gives me **~25 test cases** covering boundaries, partitions, and state logic.

**Real-world addition:** I'd also test **negative scenarios** - invalid robot_id, malformed requests, network timeouts, concurrent requests (two clients polling same robot). That's where production bugs hide.

From my movie_db_qa project, I used this exact approach and caught 3 defects through systematic BVA that exploratory testing missed."

---

## Scenario 2: Multi-Robot Coordination Testing - 5 Robots, 1 Charger

**Setup:**
```
You have 5 PA-AMR robots sharing 1 charging station in a warehouse.

System behavior:
- Robots queue for charging when battery < 20%
- Charging takes 45 minutes (0% → 100%)
- Queue priority: lowest battery first
- Robots continue working until battery critical (<5%)
- Charger status API: /api/v1/charger/status
- Robot dispatch system coordinates queue

Edge cases to consider:
- Two robots hit 20% simultaneously
- Robot disconnects mid-charge
- Charger hardware failure
- New robot added to fleet mid-shift
```

**Question:** "How would you test this multi-robot coordination system? What's your test strategy?"

---

### ANSWER (Practice delivering this in 90 seconds):

"I'd use a **testing pyramid approach** with four levels:

**1. Unit Tests (Fast, Deterministic):**
- Queue algorithm: Does lowest-battery robot get priority?
- Test cases: [Robot1: 15%, Robot2: 10%, Robot3: 18%] → Robot2 should be first
- Simultaneous arrival: Tie-breaking logic (robot_id alphabetical? FIFO?)
- State machine: idle → queued → charging → complete transitions

**2. Integration Tests (API + Queue Logic):**
- Mock 5 robots sending battery status to dispatch system
- Verify charger assignment API calls correct robot
- Test race conditions: Two robots call queue API at same timestamp
- Test disconnection handling: Robot1 charging, goes offline → Robot2 promoted

**3. Simulation Tests (ROS2 Gazebo):**
- Full 5-robot fleet in simulated warehouse
- Run 8-hour shift with realistic battery drain curves
- Metrics: How many charging conflicts? Any deadlocks? Queue wait times?
- Inject failures: Charger offline, robot stuck at charger

**4. Field Validation (Hardware-in-Loop):**
- 2-3 real robots, 1 real charger
- Run overnight test (16 hours)
- Monitor: ROSBAGs, system logs, charge completion rates
- Exploratory: What happens if robot parks incorrectly? Alignment sensors fail?

**Critical tests:**
- **Deadlock scenario:** All 5 robots at 5% battery, fighting for 1 charger (should gracefully handle)
- **Starvation:** One robot never gets charger time (queue fairness)
- **Thundering herd:** 5 robots finish tasks simultaneously → all queue at once

This mirrors my **Facebook AR workcell testing** - we had 3 robots, 2 conveyors, 1 robotic arm. Testing coordination required this exact pyramid approach, with ROSBAGs capturing production failures that became regression tests."

---

## Scenario 3: Simulation-to-Reality Gap - Performance Drop

**Setup:**
```
Your PA-AMR fleet achieves 95% task completion in Gazebo simulation:
- Navigation accuracy: 95%
- Pick success rate: 98%
- Charging docking: 99%
- Average task time: 180 seconds

Field deployment shows 70% task completion:
- Navigation accuracy: 70%
- Pick success rate: 85%
- Charging docking: 75%
- Average task time: 240 seconds

Customer is asking: "Why did your simulation show 95%?"
```

**Question:** "How do you diagnose this sim-to-real gap and improve simulation fidelity?"

---

### ANSWER (Practice delivering this in 90 seconds):

"This is a **classic sim-to-real gap** - I've hit this at DeepX (14% → 87.5% improvement story). Here's my diagnostic approach:

**Step 1: Identify the largest deltas (Pareto Analysis):**
- Charging docking: 99% sim → 75% field = **24% gap** ← START HERE
- Navigation: 95% → 70% = 25% gap ← SECOND PRIORITY
- Pick rate: 98% → 85% = 13% gap

**Step 2: Root cause analysis for docking failure:**

Likely causes (from experience):
1. **Sensor noise not modeled:** Gazebo has perfect lidar, real sensors have dust/reflections
2. **Floor irregularities:** Sim has flat floor, field has bumps/cracks
3. **Lighting conditions:** Sim has constant lighting, field has shadows/glare
4. **Network latency:** Sim has instant communication, field has WiFi jitter
5. **Hardware wear:** Sim has perfect motors, field has wheel slip/encoder drift

**Step 3: Improve simulation fidelity:**
1. **Add sensor noise models:** Gaussian noise to lidar (±5cm), camera blur, dropout packets
2. **Terrain modeling:** Import actual warehouse floor scan into Gazebo
3. **Lighting variation:** Randomize light intensity (50-100% brightness)
4. **Network simulation:** Add 50-200ms latency jitter to ROS2 topics
5. **Physics parameters:** Model wheel slip, contact friction, mass distribution

**Step 4: Validation loop:**
- Capture **ROSBAGs from field failures** (docking attempts that failed)
- Replay in simulation - can we reproduce the failure?
- If NO → simulation still missing something
- If YES → fix the algorithm, regression test in sim + field

**Key insight from DeepX:** We went from 14% → 87.5% by:
1. Field instrumentation (understand WHERE failures happen)
2. ROSBAG replay (deterministic debugging)
3. Simulation tuning (add noise models)
4. FMEA-driven prioritization (fix highest-impact failures first)

The goal isn't 100% sim accuracy - it's **95% correlation** between sim and field ranking of failure modes."

---

## Scenario 4: Scale Testing - 100 Robot Fleet

**Setup:**
```
Rapyuta's PA-AMR platform currently supports 10 robots per warehouse.
Customer wants to deploy 100 robots in a mega-warehouse (500,000 sq ft).

System components:
- Fleet management server (cloud)
- Task dispatch API (assigns pick tasks to robots)
- SLAM map server (shared map for all robots)
- Telemetry pipeline (robot status every 1 second)
- Charger coordination (10 charging stations)

Performance requirements:
- Task assignment latency: <500ms
- Map server queries: <100ms
- Telemetry ingestion: 100 robots × 1 Hz = 100 msgs/sec
- API availability: 99.9% (8.7 hours downtime/year)
```

**Question:** "How would you test system performance and scalability for 100 robots?"

---

### ANSWER (Practice delivering this in 90 seconds):

"I'd approach this as **progressive load testing with bottleneck analysis**:

**Phase 1: Identify Bottlenecks (Hypothesize)**
Likely choke points:
1. **Fleet management server:** 100 robots × 1 Hz telemetry = 100 req/sec
2. **Map server:** 100 robots querying SLAM map simultaneously
3. **Database:** Task state updates (100 robots × 10 tasks/hr = 1000 writes/hr)
4. **Network:** 100 robots on same WiFi access points
5. **Charger queue:** 100 robots competing for 10 chargers

**Phase 2: Load Testing (Progressive Validation)**
```
Test 1: 10 robots  (baseline - should pass)
Test 2: 25 robots  (2.5x scale)
Test 3: 50 robots  (5x scale)
Test 4: 75 robots  (7.5x scale)
Test 5: 100 robots (10x scale)
Test 6: 150 robots (15x scale - stress test)
```

For each test:
- **Measure:** API latency (p50, p95, p99), DB query time, CPU/memory/network
- **Inject failures:** Kill 10 robots mid-test (do others slow down?)
- **Chaos engineering:** Disconnect map server for 30 seconds (graceful degradation?)

**Phase 3: Simulation + Real Hardware**
- **Simulation:** 100 virtual robots in Gazebo (cheap, repeatable)
  - Validates: Fleet management logic, task dispatch algorithms, charger queue
  - Limitation: Doesn't test network/DB/infrastructure load

- **Hardware-in-Loop (HWIL):** 10 real robots + 90 simulated robots
  - Validates: Real robot telemetry at scale, network congestion, WiFi handoffs
  - Use: Traffic generators to simulate 90 robots worth of API calls

**Phase 4: Bottleneck Mitigation**
Common solutions:
1. **Caching:** Map server uses Redis cache (reduce DB load)
2. **Rate limiting:** Robots batch telemetry (send every 5 sec instead of 1 sec)
3. **Sharding:** Split 100 robots across 10 regional fleet managers
4. **CDN:** Serve map tiles from edge locations
5. **Database:** Add read replicas, index optimization

**Metrics to track:**
- Task assignment latency: target <500ms at p95
- Map server response: target <100ms at p99
- API availability: target 99.9% (use Prometheus + Grafana)
- Cost: cloud infrastructure cost per robot (should be ~linear, not exponential)

**Real-world reference:** At DeepX, we scaled from 1 → 6 autonomous vehicles. Performance dropped to 14% due to WiFi interference between vehicles. We fixed it through systematic load testing, identifying the choke point (DDS discovery timeout), and implementing retry logic. Same approach applies here at 100× scale."

---

## Scenario 5: AI in QA - Log Analysis for Robot Failures

**Setup:**
```
Customer reports: "Robot AMR-047 failed task #8472 at 2:35 PM today."

You have access to:
- 20 GB of ROS2 logs (node stdout/stderr across 15+ nodes)
- 5 GB of ROSBAG data (sensor data, /tf, /cmd_vel topics)
- PostgreSQL database (task history, robot state)
- Prometheus metrics (CPU, memory, network)

Manual debugging takes 2-4 hours per incident.
You get 10-15 incidents per week.
```

**Question:** "How would you use AI to accelerate root cause analysis?"

---

### ANSWER (Practice delivering this in 90 seconds):

"This is **exactly what I built at TFS** - AI-powered log correlation reduced debugging from hours to minutes. Here's how I'd apply it to PA-AMR:

**Step 1: Structured Logging + Correlation IDs**
```python
# Bad logging (current state)
logger.info("Task failed")

# Good logging (AI-friendly)
logger.info(
    "Task failed",
    extra={
        "correlation_id": "task-8472-robot-047",
        "robot_id": "AMR-047",
        "task_id": 8472,
        "failure_mode": "navigation_timeout",
        "timestamp": "2025-11-04T14:35:12Z"
    }
)
```

**Step 2: AI-Powered Correlation**
1. **Identify failure timestamp:** 2:35 PM ± 5 minutes
2. **Extract relevant logs:** All logs with correlation_id="task-8472-robot-047"
3. **Cross-node correlation:** Find logs from navigation node, SLAM node, task planner within ±30 seconds
4. **Pattern matching:** AI recognizes patterns:
   - "Lost localization" in SLAM node at 2:34:45 PM
   - "No valid path" in path planner at 2:35:00 PM
   - "Task timeout" in task executor at 2:35:12 PM
5. **Root cause inference:** AI suggests: "Root cause: SLAM localization failure → cascaded to path planning → task timeout"

**Step 3: ROSBAG Replay Automation**
```bash
# AI automatically generates replay command
rosbag play amr_047_task_8472.bag --topics /scan /tf /odom
# Replays failure scenario in Gazebo for deterministic debugging
```

**Step 4: Knowledge Base Learning**
- Store diagnosis in vector database:
  - Input: Log patterns (SLAM lost, no valid path, timeout)
  - Output: Root cause (localization failure)
  - Fix: Check lidar calibration, verify map server connection
- Next time similar pattern appears → AI suggests known fix

**Step 5: Automated Triage**
AI classifies incidents:
- **Critical (page engineer):** Safety violation, robot collision, battery fire
- **High (investigate today):** Task failure rate >10%, charger failure
- **Medium (batch debug):** Single task timeout, recoverable errors
- **Low (log only):** Minor warnings, retries successful

**Real-world metrics from Facebook AR:**
- Manual debugging: 2-3 hours avg → AI-assisted: 15-20 minutes
- False positive rate: <5% (AI suggests wrong root cause)
- Engineer acceptance: 85% (engineers trust AI suggestions)

**Key enabler:** Structured logging with correlation IDs. Without that, AI can't correlate logs across nodes.

**Future vision:** Real-time anomaly detection - AI monitors logs in production, alerts BEFORE failure happens. Example: 'Battery voltage dropping faster than expected - predict failure in 30 minutes.'"

---

## Scenario 6: Test Automation ROI - Manual vs Automated Testing

**Setup:**
```
Your QA team has:
- 500 manual test cases (regression suite)
- 3 QA engineers
- Manual test execution: 40 hours per release
- Release cadence: Every 2 weeks (26 releases/year)

Automation proposal:
- Upfront investment: 200 hours to automate 300 test cases
- Maintenance cost: 20 hours/release to update automated tests
- Automated test execution: 2 hours per release
- Manual tests remaining: 200 cases (16 hours per release)
```

**Question:** "Should you invest in test automation? Calculate ROI and justify your decision."

---

### ANSWER (Practice delivering this in 60 seconds):

"Let me calculate the **break-even point**:

**Current state (manual only):**
- 40 hours/release × 26 releases = **1,040 hours/year**

**With automation:**
- **Year 1:**
  - Upfront: 200 hours (automation development)
  - Execution: (2 automated + 16 manual) × 26 = 468 hours
  - Maintenance: 20 hrs/release × 26 = 520 hours
  - **Total Year 1: 200 + 468 + 520 = 1,188 hours** (WORSE than manual!)

- **Year 2+:**
  - Execution: (2 + 16) × 26 = 468 hours
  - Maintenance: 520 hours
  - **Total Year 2+: 988 hours** (BETTER than manual by 52 hours/year)

**Break-even: Month 15** (1,040 hours saved by month 15 = 200 hour upfront cost)

**Decision: YES, invest in automation IF:**
1. Release cadence stays at 2 weeks (if it drops to monthly, ROI breaks)
2. Test maintenance stays at 20 hrs/release (flaky tests destroy ROI)
3. Team has Python/Pytest skills (learning curve adds cost)

**Strategic factors beyond ROI:**
- **Quality:** Automated tests run consistently (no human error)
- **Speed:** 2-hour CI run enables rapid iteration
- **Coverage:** Can run tests overnight, weekends (more total coverage)
- **Morale:** QA engineers focus on exploratory testing (higher value work)

**Risk:** Flaky tests. One flaky test that fails 10% of the time → team stops trusting CI → automation ROI collapses.

**From movie_db_qa:** I automated 8 foundation tests with Page Object Model + CI/CD. Caught 3 defects immediately. My maintenance cost is near-zero because I used type hints, pre-commit hooks, and deterministic test design."

---

## Scenario 7: Safety-Critical Testing - Collision Avoidance

**Setup:**
```
PA-AMR robots operate in warehouses with human workers.

Safety requirement: Robot must stop within 0.5 meters if human detected in path.

System components:
- 2D lidar (front-facing, 270° FOV, 10 Hz scan rate)
- Safety PLC (independent hardware watchdog)
- E-stop button (physical + wireless)
- Collision detection algorithm (filters lidar for human-sized objects)

Test environment:
- Simulation (Gazebo with human models)
- Lab (controlled environment, test mannequins)
- Field (real warehouse with real workers - LIMITED ACCESS)
```

**Question:** "How do you test collision avoidance to ensure safety compliance?"

---

### ANSWER (Practice delivering this in 90 seconds):

"This is **safety-critical testing** - I'd use a **risk-based approach with multiple validation layers**:

**Step 1: Risk Analysis (FMEA)**
Failure modes:
1. **Lidar failure:** Sensor blocked/dirty → robot doesn't see human (RPN: 8×10×9 = 720 HIGH)
2. **Algorithm failure:** Software bug → doesn't classify human correctly (RPN: 6×10×8 = 480 MEDIUM)
3. **Brake failure:** Motor controller doesn't respond to stop command (RPN: 4×10×10 = 400 MEDIUM)
4. **Network failure:** ROS2 message delay → late stop command (RPN: 5×8×7 = 280 LOW)

Priority: Fix lidar failure mode first.

**Step 2: Testing Pyramid (Safety-Focused)**

**Layer 1: Unit Tests (Safety Algorithm)**
```python
def test_human_detection_boundary_values():
    # BVA: 0.4m, 0.5m, 0.6m distances
    assert detect_human(distance=0.4) == True   # Inside safety zone
    assert detect_human(distance=0.5) == True   # Exactly at boundary
    assert detect_human(distance=0.6) == False  # Outside safety zone

def test_human_classification():
    # EP: Human-sized object vs cart vs wall
    assert classify_object(width=0.4, height=1.7) == "human"
    assert classify_object(width=1.2, height=0.9) == "cart"
    assert classify_object(width=5.0, height=2.5) == "wall"
```

**Layer 2: Simulation Tests (Gazebo)**
- 50 test scenarios with virtual humans walking in front of robot
- Test cases:
  - Human walking perpendicular to robot path
  - Human standing still in path
  - Child (smaller target) at 0.5m
  - Person in wheelchair (different height profile)
  - Person crouching (edge case)
  - Reflective clothing (lidar noise)
- Metric: 100% stop rate within 0.5m ± 5cm

**Layer 3: Lab Tests (Physical Robot + Mannequins)**
- Test mannequins at exact distances: 0.4m, 0.5m, 0.6m
- Inject failures:
  - Cover lidar with cardboard (blocked sensor) → Should trigger safety PLC watchdog
  - Disconnect motor power (brake failure) → Should engage physical brake
  - Kill ROS2 navigation node (software crash) → Should trigger failsafe
- Environmental tests:
  - Bright sunlight (sensor saturation)
  - Dust/fog (lidar attenuation)
  - Wet floor (brake distance changes)

**Layer 4: Field Validation (Controlled Access)**
- Real human volunteers with safety harnesses
- Test at 0.3m, 0.4m, 0.5m (do NOT test at boundary with real humans!)
- Observe: Does robot behavior match simulation? Any unexpected edge cases?

**Layer 5: Regression Testing (Continuous Validation)**
- Every software release runs full safety test suite
- ROSBAG replay of past near-miss incidents
- Monitor field telemetry: How many emergency stops per day? (Baseline metric)

**Compliance Testing (ISO 3691-4 for AGVs):**
- Document test plan, results, traceability matrix
- Independent safety review (not QA engineer who wrote tests)
- Field failure monitoring: Track any safety incidents (target: ZERO)

**Key principle:** Safety tests NEVER get disabled. If safety test is flaky, fix the test - do not skip it.

**Real-world reference:** At NAVLAB (CMU), we tested autonomous vehicles with similar collision avoidance. We used progressive validation: sim → closed course → real roads. Same principle applies here."

---

## Scenario 8: Regression Test Prioritization - Limited CI Time

**Setup:**
```
Your CI pipeline has 500 regression tests:
- Full suite takes 6 hours to run
- CI budget: 2 hours max (fast feedback for developers)
- Tests breakdown:
  - 200 unit tests (fast, 15 min total)
  - 150 integration tests (medium, 90 min total)
  - 100 system tests (slow, 3 hours total)
  - 50 HWIL tests (very slow, 1.5 hours total)

Business constraint: Must ship release by Friday (2 days away)
Recent change: Navigation algorithm refactored (high risk area)
```

**Question:** "How do you prioritize which tests to run in CI vs overnight vs manual?"

---

### ANSWER (Practice delivering this in 90 seconds):

"I'd use **risk-based test prioritization** with a tiered CI strategy:

**Tier 1: Fast Feedback (CI - 30 minutes max)**
```
Priority = (Risk × Frequency × Execution_Speed)

Run in CI:
- All 200 unit tests (15 min) - ALWAYS RUN
- 30 integration tests covering navigation (recent change = HIGH RISK)
- 10 smoke tests (system-level, critical paths)

Total: ~30 minutes

Goal: Catch 80% of bugs in <30 minutes (Pareto principle)
```

**Tier 2: Nightly Regression (Overnight - 6 hours available)**
```
Run overnight:
- All 150 integration tests
- All 100 system tests
- 25 HWIL tests (highest priority: navigation, collision avoidance)

Total: ~5 hours (fits in overnight window)

Goal: Full validation before next morning standup
```

**Tier 3: Pre-Release Validation (Manual trigger - 8 hours)**
```
Run before Friday release:
- Full 500 test suite
- All 50 HWIL tests
- Exploratory testing on physical robot (2 hours)

Total: ~8 hours

Goal: Final confidence before production deployment
```

**Risk-Based Prioritization (How to pick 30 integration tests):**
```
Score each test:
- Risk: How critical is this function? (1-10)
  - Navigation: 10 (safety-critical)
  - Reporting API: 3 (low impact)
- Change frequency: How often does this code change? (1-10)
  - Navigation (just refactored): 10
  - Database schema (stable): 2
- Defect history: How many bugs found here historically? (1-10)
  - Navigation: 8 (lots of past bugs)
  - Login API: 2 (stable)

Priority = Risk × Change × Defects
- Navigation test: 10 × 10 × 8 = 800 (RUN IN CI)
- Reporting API test: 3 × 2 × 2 = 12 (NIGHTLY ONLY)
```

**Special case: Flaky tests**
- If a test is flaky (fails <5% of time), QUARANTINE IT
- Do NOT run in CI (destroys trust)
- Move to manual validation, fix the flakiness
- Track quarantined tests in dashboard (FMEA-style RPN exposure)

**Monitoring:**
- Track CI failure rate: target <5% (if >10%, tests too sensitive)
- Track bug escape rate: How many bugs reach production? (if >2/release, CI too lenient)
- Track test execution time trend (should stay flat as codebase grows)

**Real-world example:** At movie_db_qa, I had 8 foundation tests. I prioritized the 5 highest-risk tests to run on every commit, remaining 3 run nightly. CI time: 45 seconds. Overnight: 2 minutes. This enabled fast iteration without sacrificing coverage."

---

## Practice Schedule Recommendation

**Monday (Today - Assuming interview is Tuesday):**
- **Morning (9 AM - 12 PM):** Read all 8 scenarios, take notes
- **Lunch break**
- **Afternoon (1 PM - 4 PM):** Practice scenarios 1-4 OUT LOUD (record yourself)
- **Evening (7 PM - 9 PM):** Practice scenarios 5-8 OUT LOUD

**Tuesday (Interview Day):**
- **Morning (9 AM - 11 AM):** Quick review of all scenarios (read, don't practice)
- **Lunch break**
- **Afternoon (12 PM - 3 PM):** Practice 30-second versions (concise answers)
- **3 PM - 5 PM:** Rest, light review, mental prep
- **5:00 PM:** INTERVIEW TIME

**During Interview:**
- Don't try to deliver "perfect" scripted answer
- Use scenarios as mental framework: "This is similar to scenario 4..."
- Ask clarifying questions first
- Reference real experience (Facebook AR, DeepX, movie_db_qa)
- Show thought process, not just answer

---

## Quick Reference Card (Print This!)

**Scenario Cheat Sheet:**

1. **API Testing:** BVA → EP → Decision Tables → Negative cases
2. **Multi-Robot:** Testing Pyramid (Unit → Integration → Sim → HWIL)
3. **Sim-to-Real Gap:** Pareto analysis → RCA → Improve fidelity → ROSBAG validation
4. **Scale Testing:** Progressive load → Bottleneck analysis → Mitigation → Metrics
5. **AI in QA:** Structured logging → Correlation → ROSBAG replay → Knowledge base
6. **Automation ROI:** Calculate break-even → Consider quality/speed/morale → Watch flaky tests
7. **Safety Testing:** FMEA → Testing pyramid → Compliance → NEVER skip safety tests
8. **Test Prioritization:** Risk × Frequency × Speed → Tiered CI → Monitor escape rate

**Delivery Formula:**
1. Clarify (ask questions)
2. Structure (step 1, 2, 3...)
3. Example (reference real experience)
4. Trade-offs (show thinking)
5. Close (concise summary)

**Time yourself:** 60-90 seconds per scenario answer.

---

**Last Updated:** November 3, 2025 (Round 3 Prep)
