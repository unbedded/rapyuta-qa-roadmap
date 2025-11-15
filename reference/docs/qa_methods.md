# QA METHODS & TOOLS - QUICK REFERENCE

**Quick lookup for testing methodologies, frameworks, and tools mentioned in Rapyuta job description**

---

## 📖 TESTING METHODOLOGIES

### Core Methodologies (from job requirements)

| **Method** | **Definition** | **When to Use** | **Example** |
|------------|---------------|-----------------|-------------|
| **BVA** (Boundary Value Analysis) | Test edges: min, max, min-1, max+1 | Numeric ranges, limits, thresholds | Pagination (page 0, 1, last, last+1) |
| **EP** (Equivalence Partitioning) | Group inputs, test one from each group | Large input domains, categorical data | Genre selection (test one per category) |
| **Decision Tables** | Test combinations of conditions | Multiple conditions interact | Filter combos (genre + year + rating) |
| **TDD** (Test-Driven Development) | Write tests FIRST, then code | New feature development | GTest for C++ modules, pytest for Python |
| **BDD** (Behavior-Driven Development) | Given/When/Then format, Gherkin syntax | User-facing features, stakeholder communication | Acceptance criteria: "Given robot at dock, When charged, Then status=ready" |
| **Black-Box Testing** | Test without knowledge of internal code | Functional validation, user perspective | API testing, UI testing, end-to-end flows |
| **White-Box Testing** | Test with knowledge of internal code | Unit tests, code coverage, logic paths | GTest unit tests, branch coverage analysis |
| **Regression Testing** | Re-test after changes to catch breaks | After every code change, in CI/CD | Automated test suites run on every commit |
| **FMEA** (Failure Mode Effects Analysis) | Systematic risk analysis using RPN = Severity × Occurrence × Detection | Safety-critical systems, high-risk features, bug prioritization | Robotics, automotive, medical devices. **Key insight:** A bad bug you can't observe (low detection) could live in the system causing chaos for a long time! |
| **HWIL** (Hardware-In-the-Loop) | Testing with real hardware | Robotics, embedded systems, real-world integration | Robot control systems, sensor integration |

---

## 🔧 TESTING FRAMEWORKS & TOOLS

### Frameworks Mentioned in Job Description

| **Tool** | **Language** | **Purpose** | **Your Experience** |
|----------|-------------|------------|---------------------|
| **Pytest** | Python | Unit/integration testing, fixtures, parametrization | ✅ Used in movie_db_qa project with markers, fixtures, parametrize |
| **Playwright** | Multi-language | Browser automation, modern async API | ✅ Used in movie_db_qa for UI testing with Page Object Model |
| **Selenium** | Multi-language | Browser automation, widely adopted | 🔶 Aware - older alternative to Playwright |
| **GTest** | C++ | Unit testing for C++ | ✅ **PRIMARY TOOL** - Used for all C++ projects, XML reporting, CMake/CTest integration |
| **CTest** | CMake | Test runner for CMake projects | ✅ Integrated with GTest for automated test execution |
| **JUnit** | Java | Unit testing for Java | 🔶 Familiar with concept (Java equivalent of GTest) |
| **TestNG** | Java | Testing framework inspired by JUnit | 🔶 Aware - similar to JUnit with annotations |
| **rostest** | ROS | Testing for ROS nodes and systems | ✅ Used for HWIL testing with ROS workcells |

### Testing Types by Layer

| **Test Type** | **Scope** | **Tools** | **Example** |
|--------------|-----------|-----------|-------------|
| **Unit Tests** | Single function/class | GTest (C++), pytest (Python) | Test `calculateDistance()` function |
| **Integration Tests** | Multiple components together | pytest, rostest | Test LiDAR → perception → planning pipeline |
| **System Tests** | End-to-end system | Playwright, Selenium, rostest | Test robot from start → pick → place → dock |
| **Acceptance Tests** | User stories/requirements | BDD (Gherkin), manual testing | "Robot picks 100 items/hour with 99% accuracy" |
| **API Tests** | HTTP endpoints | pytest + requests, Postman | Test rapyuta.io cloud API endpoints |
| **Performance Tests** | Speed, throughput, latency | Profiling tools, custom scripts | Test robot cycle time, ROS topic frequency |

---

## 🛠️ TOOLS ECOSYSTEM

### CI/CD & Automation

| **Tool** | **Purpose** | **Your Experience** |
|----------|------------|---------------------|
| **GitHub Actions** | CI/CD automation on GitHub | ✅ Built CI/CD pipeline in movie_db_qa project |
| **Jenkins** | CI/CD automation server | 🔶 Familiar - industry standard |
| **CircleCI** | Cloud-based CI/CD | 🔶 Aware - similar to GitHub Actions |
| **Docker** | Containerization for consistent test environments | ✅ Dockerized development environments |

### Version Control & Collaboration

| **Tool** | **Purpose** | **Your Experience** |
|----------|------------|---------------------|
| **Git** | Version control | ✅ Daily use - branching strategies, code review |
| **GitHub** | Git hosting + collaboration | ✅ Used for all projects |
| **Confluence** | Agile planning, documentation | ✅ Used for sprint planning, DoD (Definition of Done) |
| **Jira** | Issue tracking, Agile project management | ✅ Decompose epics → testable tasks paired with unit tests |

### ROS/Robotics Specific

| **Tool** | **Purpose** | **Your Experience** |
|----------|------------|---------------------|
| **rosbag** | Record/playback ROS messages | ✅ Critical for reproducing intermittent failures |
| **rostest** | ROS testing framework | ✅ Used for HWIL testing platforms |
| **Gazebo** | Robot simulation | 🔶 Familiar - simulation for bulk testing before hardware |
| **RViz** | ROS visualization | ✅ Used for debugging sensor data, planning paths |

### API Testing

| **Tool** | **Purpose** | **Your Experience** |
|----------|------------|---------------------|
| **pytest + requests** | HTTP API testing in Python | ✅ Used in movie_db_qa for REST API testing |
| **Postman** | API testing GUI tool | 🔶 Familiar - manual API exploration |
| **curl** | Command-line HTTP client | ✅ Quick API testing from terminal |

### Test Design Patterns

| **Pattern** | **Purpose** | **Your Experience** |
|------------|------------|---------------------|
| **Page Object Model (POM)** | Separate test logic from UI locators | ✅ Used in movie_db_qa Playwright tests for maintainability |
| **Fixtures** | Reusable test setup/teardown | ✅ pytest fixtures in movie_db_qa |
| **Parametrization** | Run same test with different inputs | ✅ pytest parametrize for BVA/EP testing |
| **Markers** | Tag tests for selective execution | ✅ pytest markers (@smoke, @regression) |

---

## 🎯 TESTING STRATEGY - When to Use What

### For Robot Picking System Testing

| **What to Test** | **Method** | **Tool** |
|-----------------|-----------|----------|
| Pick accuracy at edge cases | BVA | Manual + automated regression tests |
| Different object types | EP | Automated test suite with representative samples |
| Combined conditions (size + weight + shape) | Decision Tables | Automated test matrix |
| API endpoints | Black-box API testing | pytest + requests |
| ROS node logic | White-box unit testing | rostest + GTest |
| Full pick-place cycle | System testing | HWIL + manual validation |
| Safety behaviors (collision avoidance) | FMEA + HWIL | Physical testing with sensors |

### Testing Pyramid (Rapyuta Approach)

```
         /\
        /  \  Few: Manual exploratory + Hardware validation
       /____\
      /      \  Some: Integration tests (ROS pipelines, API)
     /________\
    /          \  Many: Unit tests (GTest, pytest)
   /__Simulation_\  Bulk: Automated simulation testing
```

**Strategy:**
- **Unit tests (MANY)**: Fast, cheap, run in CI/CD on every commit
- **Integration tests (SOME)**: Test component interactions, rosbag playback
- **System tests (FEW)**: Expensive, run on hardware, manual validation
- **Simulation (BULK)**: Gazebo for large-scale scenario testing before hardware

---

## 🎯 FMEA & RPN - BUG PRIORITIZATION

**FMEA (Failure Mode Effects Analysis)** uses **RPN (Risk Priority Number)** to prioritize bugs:

### **RPN = Severity × Occurrence × Detection**

**Why 3 factors (not just 2)?**

| Factor | Question | Scale (1-10) |
|--------|----------|--------------|
| **Severity** | How bad is the impact? **Can user work around it or is it a showstopper?** | 1=cosmetic with workaround, 5=annoying but operational, 10=showstopper/safety issue |
| **Occurrence** | How often does it happen? | 1=rare, 10=constant |
| **Detection** | How hard is it to observe? | 1=easy to see, 10=hidden |

### **Key Insight: Detection Matters!**

A bug you **can't observe** could live in the system causing chaos for a long time!

**Example:**
- **Bug A:** Robot crashes on startup - **showstopper** (severity=10), rare (2), easy to detect (2) → RPN = 40 → **Must fix** (but you'll catch it fast in testing)
- **Bug B:** Robot occasionally drops items - **workaround exists** (operator can retry, severity=5), common (8), hard to detect (9) → RPN = 360 → **HIGHER PRIORITY!** (silent chaos - operators frustrated, productivity down, but they won't report it as "broken")
- **Bug C:** UI button misaligned - **cosmetic, full workaround** (severity=2), constant (10), obvious (1) → RPN = 20 → **Ship it, fix later**

### **Application: Quality vs Speed Decisions**

Use RPN to make **data-driven** decisions (removes emotion):
- Safety-critical bugs → High severity → Must fix before ship
- Hard-to-detect bugs → May need better logging/monitoring before ship
- Rare, low-severity bugs → Can document and ship with known issues

**Business context changes priority:**
- **Demo for 1 customer:** Medium bugs might be acceptable with monitoring - you can watch for issues and hot-patch
- **Deploying to 100 field locations:** Same bugs become CRITICAL - you can't monitor 100 sites 24/7, frustrated operators at scale = business impact

**Ask: "Is this a quick demo or getting installed into 100 field locations?"** - Scale dramatically changes risk calculation!

**Your talking point:** "I use FMEA's RPN formula to make hard decisions driven by data and methodology, not just gut feeling. That's empathy in action - understanding the impact on operators using our robots."

---

## 🚨 COMMON INTERVIEW QUESTIONS - QUICK ANSWERS

### "What's the difference between BVA and EP?"
**BVA** tests boundaries (0, 1, 99, 100, 101 for 1-100 range)
**EP** tests one representative from each group (child, adult, senior)

### "What's the difference between black-box and white-box?"
**Black-box**: Test without seeing code (functional, user perspective)
**White-box**: Test with code knowledge (coverage, branch logic)

### "Why use TDD?"
- Forces you to think about interface FIRST before implementation
- Confidence to refactor - tests catch breaks
- Tests become living documentation
- Fewer bugs reach production

### "What's HWIL and why is it important for robotics?"
**HWIL** = Hardware-In-the-Loop testing
Test with REAL sensors/actuators, not just simulation
**Why**: Catches issues simulation misses (sensor noise, timing, physical interactions)
**Example**: My 20×20m ROS workcell with 6-DOF arm for SLAM testing

### "How do you prioritize testing with limited time?"
1. **Risk-based**: Safety FIRST (collision avoidance, e-stops)
2. **Testing pyramid**: Many unit tests (fast), fewer system tests (slow)
3. **Happy path + critical errors**: Cover main flows + edge cases that break things
4. **Document gaps**: Track what you DIDN'T test for future iterations

---

## 🚀 MODERN DEPLOYMENT & TESTING STRATEGIES

### Production Deployment Strategies (Testing in Production)

These strategies are **critical for cloud robotics at scale** - you can't test every warehouse environment in the lab!

| **Strategy** | **What It Is** | **How It Works** | **When to Use** | **Rapyuta Application** |
|--------------|---------------|------------------|-----------------|------------------------|
| **Blue/Green Deployment** | Two identical environments: **Blue** (current prod) and **Green** (new version). Switch traffic instantly. | Deploy to Green → Test Green → Switch traffic Blue→Green → Keep Blue as rollback | **Immediate rollback needed**. Zero-downtime deployments. Database schema changes. | Cloud platform updates: Deploy new rapyuta.io version to Green env, switch WebSocket endpoint, instant rollback if issues |
| **Canary Deployment** | Deploy new version to **small subset** (5-10% "canaries"), monitor, gradually increase to 100% | Deploy to 5% → Monitor metrics → 25% → 50% → 100% (or abort if canaries fail) | **Gradual risk reduction**. When confidence low. New algorithm changes. | New fleet coordination algorithm: Deploy to 2 robots (10%), monitor task success rate, expand if 95%+ success |
| **A/B Testing** | Run **two versions simultaneously** (A=control, B=variant), measure which performs better | 50% traffic → A (old), 50% → B (new). Measure KPIs (speed, errors). Choose winner. | **Comparing alternatives**. Algorithm optimization. UI changes. Feature experiments. | Path planning algorithm A vs B: 10 robots use A, 10 use B, measure: cycle time, collision rate, battery usage. Choose winner. |
| **Testing in Production (TiP)** | **Validate in REAL environment** with safety controls (feature flags, monitoring, kill switches) | Deploy with feature flag OFF → Enable for internal users → Enable 1% → Monitor → Expand | **Reality ≠ Lab**. Customer-specific environments. Scale testing. | Each warehouse unique (WiFi, layout, obstacles). Can't replicate in lab. Test at 1 customer site with kill switch. |
| **Feature Flags** | Code deployed, but feature **OFF by default**. Enable remotely per user/robot/customer. | `if (featureFlag.enabled("new_nav")) { useNewNav(); }` Toggle flag in dashboard. | **Decoupling deployment from release**. Kill switch for bad features. Progressive rollout. | New obstacle avoidance: Deploy code (flag OFF), enable for Robot #7 only, test, enable fleet-wide if good |
| **Shadow Testing** | New version **processes real traffic** but results **discarded**. Compare with production. | Prod (A) handles requests, Shadow (B) gets COPY of requests. Log differences. No user impact. | **Risk-free validation**. Comparing new algorithm without affecting users. Performance testing. | New path planner: Shadow runs alongside current planner, compare: path quality, compute time, decisions. Zero risk. |
| **Chaos Engineering** | **Intentionally inject failures** to test resilience (kill servers, drop packets, etc.) | Netflix Chaos Monkey: Randomly kill instances. Observe: does system recover? | **Testing failure recovery**. Ensuring graceful degradation. Building confidence in resilience. | Kill WebSocket to 1 robot: Does it queue tasks locally? Reconnect gracefully? Other robots unaffected? |
| **Rolling Deployment** | **Gradually replace** old instances with new (one at a time or batches) | Replace 1 server → test → replace next → repeat until all replaced | **No downtime** needed. Stateless services. Gradual rollout. | Update cloud backend: Replace 1 of 5 servers, test, replace next. Robots reconnect to new servers gradually. |
| **Progressive Delivery** | **Combination** of feature flags + canary + monitoring for fine-grained control | Feature flag → 1% users → Monitor → 10% → 50% → 100%. Rollback at any step. | **Maximum control**. High-risk features. Enterprise deployments. | Combines all above: Flag-controlled, canary rollout, monitored at each step |

---

### **Deep Dive: Blue/Green vs Canary vs A/B**

These are often confused! Here's the difference:

#### **Blue/Green: Instant Switch, Binary Choice**
```
BEFORE:                    AFTER:
┌─────────┐               ┌─────────┐
│ BLUE    │ ←─ 100%       │ BLUE    │ (standby, ready for rollback)
│ (v1.0)  │               │ (v1.0)  │
└─────────┘               └─────────┘

┌─────────┐               ┌─────────┐
│ GREEN   │ (deploying)   │ GREEN   │ ←─ 100% (SWITCHED!)
│ (v2.0)  │               │ (v2.0)  │
└─────────┘               └─────────┘

All traffic switches AT ONCE (like flipping a light switch)
```

**Use when:**
- ✅ Need instant rollback (just switch back to Blue)
- ✅ Zero downtime required
- ✅ Database schema changes (can test Green with copy of prod data)

**Example (Rapyuta):**
Cloud platform update: Deploy v2.0 to Green environment, test with 5 robots, switch ALL 500 robots at once.

---

#### **Canary: Gradual Expansion, Risk Reduction**
```
STEP 1: Deploy to 5% (canaries)
┌─────────┐
│ v1.0    │ ←─ 95% traffic
└─────────┘
┌─────────┐
│ v2.0    │ ←─ 5% traffic (CANARIES - watch closely!)
└─────────┘

STEP 2: If canaries healthy, expand to 50%
┌─────────┐
│ v1.0    │ ←─ 50%
└─────────┘
┌─────────┐
│ v2.0    │ ←─ 50%
└─────────┘

STEP 3: If still good, 100%
┌─────────┐
│ v2.0    │ ←─ 100% (SUCCESS!)
└─────────┘

Gradual expansion over hours/days
```

**Use when:**
- ✅ Low confidence in new version (new algorithm, major refactor)
- ✅ Want to limit blast radius (if it fails, only 5% affected)
- ✅ Monitoring infrastructure in place (observe canaries vs baseline)

**Example (Rapyuta):**
New fleet coordination algorithm: 2 robots (5%) → monitor for 1 hour → 10 robots (25%) → 1 day → all robots.

**Key Metrics to Monitor:**
- Task success rate (95%+ required)
- Average cycle time (should match or beat baseline)
- Error rate (should be ≤ baseline)
- Resource usage (CPU, memory, battery)

---

#### **A/B Testing: Compare Alternatives, Measure Winner**
```
Ongoing (could run for weeks):

┌─────────┐
│ GROUP A │ ←─ 50% traffic (control - algorithm A)
│ (v1.0)  │    Measure: cycle time, battery, errors
└─────────┘

┌─────────┐
│ GROUP B │ ←─ 50% traffic (variant - algorithm B)
│ (v2.0)  │    Measure: cycle time, battery, errors
└─────────┘

After 1000 tasks each:
- Algorithm A: avg 45 sec/task, 5% battery/hour, 2% error rate
- Algorithm B: avg 42 sec/task, 6% battery/hour, 1% error rate

DECISION: Choose B (faster, fewer errors, slight battery trade-off acceptable)
```

**Use when:**
- ✅ **Comparing** two alternatives (not just testing one new version)
- ✅ Need **statistical significance** (run long enough for meaningful data)
- ✅ Both versions are "production-ready" (not experimental)

**Example (Rapyuta):**
Path planning: A* algorithm vs Dijkstra - which is faster for warehouse? Run both for 1 week, measure.

**Key Difference from Canary:**
- **Canary:** Testing v2.0 (goal: reach 100% v2.0)
- **A/B:** Comparing A vs B (goal: choose winner, could stick with A!)

---

### **Testing in Production (TiP) - Framework**

**TiP is NOT "testing directly on customers" - it's a disciplined methodology with safety controls.**

#### **TiP Safety Controls (Required!):**

| Control | What It Is | Example (Rapyuta) |
|---------|-----------|-------------------|
| **Feature Flags** | Code deployed but OFF, enable remotely | New navigation deployed (OFF), enable for 1 robot, test, expand |
| **Observability** | Real-time monitoring of key metrics | Grafana dashboard: task success, errors, latency - watch closely during TiP |
| **Kill Switch** | Instant disable if things go wrong | Feature flag OFF → robot reverts to old algorithm immediately |
| **Gradual Rollout** | 1 user → 10 users → 100 users | 1 robot → 1 warehouse → 10 warehouses |
| **Synthetic Monitoring** | Automated checks (health pings, test tasks) | Every 5 min: send test task to robot, verify completion |
| **Alerting** | Automatic notifications if metrics degrade | Alert if error rate >5% or task time >2x baseline |
| **Rollback Plan** | Document how to revert (< 5 min) | Feature flag OFF (instant), or rollback deployment (15 min) |

#### **TiP Process (Safe):**

```
1. DEPLOY with feature flag OFF
   └─ Code in production, but inactive

2. ENABLE for internal team
   └─ Rapyuta engineers test with their own robots

3. ENABLE for 1 friendly customer (alpha)
   └─ Customer agrees to be early tester, closely monitored

4. ENABLE for 5% production (canary)
   └─ Automated monitoring, alerts configured

5. MONITOR for 24-48 hours
   └─ No degradation? Proceed. Issues? Rollback.

6. EXPAND to 25% → 50% → 100%
   └─ Gradual increase with monitoring at each step

7. REMOVE feature flag (hardcode feature ON)
   └─ After 2 weeks stable, clean up code
```

#### **Why TiP is Critical for Rapyuta:**

**You CANNOT replicate customer environments in lab:**
- Each warehouse has unique WiFi (signal strength, interference, AP placement)
- Each has unique layout (racks, obstacles, traffic patterns)
- Each has unique workflow (pick rates, product types, operator behavior)

**Lab testing misses:**
- ✅ Real WiFi handoffs (robot moving between APs)
- ✅ Real interference (forklifts, metal racks, people)
- ✅ Real scale (20 robots coordinating, not 2)
- ✅ Real edge cases (that weird corner where GPS is weak)

**TiP gives you:**
- ✅ **Reality testing** (actual environment, not simulation)
- ✅ **Gradual risk** (1 robot, not 500 at once)
- ✅ **Fast feedback** (hours, not months of lab setup)
- ✅ **Customer validation** (does it actually work for them?)

---

### **When to Use Which Strategy:**

| Scenario | Best Strategy | Why |
|----------|--------------|-----|
| **Cloud platform update** (breaking change) | Blue/Green | Instant rollback, zero downtime, test with prod data |
| **New robot algorithm** (unproven) | Canary | Gradual rollout, limit blast radius, monitor closely |
| **Comparing 2 algorithms** | A/B Testing | Statistical comparison, choose winner |
| **Customer-specific testing** | TiP with Feature Flags | Reality ≠ lab, controlled rollout |
| **High-confidence update** (bug fix) | Rolling Deployment | Simple, gradual, low risk |
| **Risky refactor** (architecture change) | Shadow Testing THEN Canary | Validate first (shadow), then cautious rollout (canary) |
| **Want to break things** (resilience testing) | Chaos Engineering | Inject failures, test recovery |

---

### **Interview Talking Points:**

**"How would you test a new fleet coordination algorithm for PA-AMR?"**

> "I'd use a progressive delivery approach combining multiple strategies:
>
> **Step 1: Shadow Testing** - Run new algorithm alongside current in production, compare outputs, zero customer impact. Validate it makes sensible decisions.
>
> **Step 2: Feature Flag Deployment** - Deploy code to production but OFF by default. This decouples deployment from release.
>
> **Step 3: Internal Alpha** - Enable for 1 Rapyuta-owned robot in our test warehouse. Engineers monitor closely.
>
> **Step 4: Customer Beta** - Enable for 1 friendly customer (pre-agreed), 2 robots. Monitor: task success rate, cycle time, error rate, battery usage. Run for 48 hours.
>
> **Step 5: Canary Rollout** - 5% production (2-3 warehouses) → 25% → 50% → 100%. At each step: monitor for 24 hours, require metrics match or beat baseline.
>
> **Step 6: Kill Switch Ready** - Feature flag can disable instantly if issues detected. Automated alerts if error rate spikes.
>
> This isn't 'cowboy testing in production' - it's disciplined Testing in Production with safety controls. Because reality is the ultimate test environment, and each warehouse is unique."

---

## ✅ YOUR STRENGTHS TO EMPHASIZE

- ✅ **GTest expert** - XML reporting, CMake/CTest, 238/238 coverage
- ✅ **TDD practitioner** - "I LOVE TDD!" - pioneered AI-assisted TDD before ClaudeCode
- ✅ **Movie_db_qa** - Demonstrated pytest, Playwright, POM, BVA/EP/Decision Tables, GitHub Actions
- ✅ **HWIL experience** - 20×20m ROS workcell, real robotics hardware testing
- ✅ **Agile/SCRUM** - Jira epics, bi-weekly sprints, Confluence, DoD with test automation
- ✅ **Functional Safety** - V-model, TÜV certification (IEC 61010), FMEA, verification matrices
- ✅ **ROS ecosystem** - rosbag for debugging, rostest, SLAM testing

---

**🎯 KEY MESSAGE:**
"I've used these methodologies throughout my career - not just theory, but hands-on implementation. The movie_db_qa project demonstrates I can apply modern QA practices (pytest, Playwright, CI/CD) while my 20+ years of robotics gives me the systems thinking to test complex hardware/software interactions."
