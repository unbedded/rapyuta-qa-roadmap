# Root Cause Analysis & Tiger Team Leadership - Round 2 Reference

**Purpose:** Quick reference for RCA methods and incident response in Jean-Noel interview

**Date:** November 3, 2025 (Interview Day)

---

## 🎯 Core Philosophy

> **"Fix the ROOT cause, not the symptom"**

**Bad:** Robot stopped → Restart it → Problem solved (temporarily)
**Good:** Robot stopped → Why? → Motor timeout → Why? → CAN bus error → Why? → Loose connector → Why? → Missing torque spec in assembly → **Fix assembly procedure**

---

## 🔍 ROOT CAUSE ANALYSIS METHODS

### **1. 5 Whys** ⭐ START HERE

**When to use:** Simple, single-point failures. Quick initial analysis.

**How it works:**
```
Problem: Robot stopped moving in warehouse

Why? → Motor controller didn't respond
Why? → Lost CAN bus communication
Why? → CAN cable disconnected
Why? → Vibration from floor roughness loosened connector
Why? → Connector wasn't properly torqued during assembly

ROOT CAUSE: Assembly procedure missing connector torque specification
FIX: Update assembly checklist with torque spec (2.5 Nm)
```

**Strengths:**
- ✅ Fast (5-10 minutes)
- ✅ Simple (anyone can do it)
- ✅ Forces you past symptoms to root

**Weaknesses:**
- ❌ Only finds one causal chain (may miss multiple causes)
- ❌ Relies on asking right "why" questions

**Interview talking point:**
> "I start with 5 Whys - ask 'why' 5 times to get from symptom to root cause. Fast and effective for straightforward failures. Then verify the root with testing - if I fix it, does the problem go away?"

---

### **2. Fishbone Diagram (Ishikawa)** ⭐ COMPLEX FAILURES

**When to use:** Complex failures with multiple potential causes. Organizing hypotheses.

**How it works:**
```
                                    Robot Navigation
                                       Failure
                                          |
        +-----------+----------+----------+----------+-----------+
        |           |          |          |          |           |
     Hardware    Software   Method    Material   Measurement  Environment
        |           |          |          |          |           |
    • LiDAR      • Path    • Tuning   • Floor    • Sensor     • WiFi
      failed      planner    params    surface    accuracy     interference
    • IMU          bug      missing   uneven     drift        • Lighting
      drift      • Map                           • Pose         (sun glare)
    • Wheel        data                           error        • Dynamic
      encoder      corrupt                                       obstacles
      error
```

**Six M's Categories:**
1. **Man** - Human error, training, procedures
2. **Machine** - Hardware failures, wear
3. **Method** - Process, algorithms, tuning
4. **Material** - Floor surface, obstacles, environment
5. **Measurement** - Sensor accuracy, calibration
6. **Environment** - Temperature, lighting, interference

**Strengths:**
- ✅ Organizes brainstorming across categories
- ✅ Reveals multiple contributing factors
- ✅ Good for team collaboration

**Interview talking point:**
> "For complex failures, fishbone diagram helps organize hypotheses across six categories - Man, Machine, Method, Material, Measurement, Environment. Gets the whole team thinking systematically about potential causes."

---

### **3. FMEA (Failure Mode Effects Analysis)** ⭐ YOU ALREADY USE THIS

**When to use:**
- **Proactive:** BEFORE failures happen (design phase)
- **Reactive:** After escape, ask "Why wasn't this in our FMEA?"

**How it works:**
```
Component: WiFi Communication Module

Failure Mode: Connection timeout
Severity (S): 8 (robot stops)
Occurrence (O): 6 (happens weekly)
Detection (D): 7 (usually caught in field, not QA)

RPN = S × O × D = 8 × 6 × 7 = 336 (HIGH PRIORITY)

Action: Add WiFi stress testing to HWIL, install monitoring
New Detection: 3 (caught in QA)
New RPN = 8 × 6 × 3 = 144 (REDUCED)
```

**RPN Scale:**
- **1-100:** Low priority
- **100-500:** Medium priority
- **500-1000:** High priority (address immediately)

**Strengths:**
- ✅ Quantitative prioritization (not gut feel)
- ✅ Proactive (identify risks before they happen)
- ✅ Living document (update as you learn)

**CRITICAL for QA Metrics:**
> "When defects escape to production, I ask: Was it in our FMEA? If yes, was the RPN accurate? If no, why didn't we identify it as a risk? That tells me if our risk-based testing strategy is working."

**Interview talking point:**
> "FMEA isn't just for design - I use it for test prioritization. High RPN = high priority testing. At movie_db_qa, I used FMEA/RPN to prioritize high-risk scenarios like XSS vulnerabilities. When defects escape, I ask: was it in our FMEA? Was RPN wrong? That's continuous improvement."

---

### **4. Pareto Analysis (80/20 Rule)**

**When to use:** Understanding which failures matter most. Resource allocation.

**Example:**
```
Field Failures Analysis (Last Quarter - 250 incidents):

Failure Type               Count    %      Cumulative
────────────────────────────────────────────────────
WiFi connectivity           112    45%      45%  ← Focus here
Battery management           58    23%      68%  ← And here
Path planning errors         30    12%      80%  ← Maybe here
Motor control issues         20     8%      88%
Sensor calibration drift     15     6%      94%
Other (15 types)             15     6%     100%

→ Top 3 failures = 80% of incidents
→ Focus QA resources here first
```

**Strengths:**
- ✅ Shows where to focus limited resources
- ✅ Data-driven prioritization
- ✅ Easy to communicate to management

**Interview talking point:**
> "Pareto analysis: 80% of field failures come from 20% of components. I analyze field data quarterly, identify the vital few vs trivial many, and focus QA resources on high-impact areas. More bang for buck."

---

### **5. Fault Tree Analysis (FTA)** - Safety-Critical

**When to use:** Understanding how system-level failures occur from component failures. Safety analysis.

**Example:**
```
                Robot Collision with Person (Top Event)
                              |
                    +---------+---------+
                    |                   |
            Sensor System Fail      Software Safety Fail
                    |                   |
            +-------+-------+      +----+----+
            |               |      |         |
        LiDAR Fail      Camera   Path     Safety
            |           Fail    Planner   Monitor
        +---+---+              Bug       Bug
        |       |
    Hardware  Blocked
     Fault    by Dust
```

**Logic Gates:**
- **AND gate:** Both must fail for parent to fail (redundancy)
- **OR gate:** Either can cause parent to fail (single point of failure)

**Use for:**
- ✅ Identifying single points of failure
- ✅ Designing redundancy
- ✅ Safety certification (ISO 26262, IEC 61508)

**Interview talking point:**
> "For safety-critical failures like collisions, fault tree analysis shows all paths to the top-level failure. Identifies single points of failure where we need redundancy - if LiDAR fails, camera should catch it. Helps design fail-safe systems."

---

### **6. ROSBAG Analysis** ⭐ ROBOTICS-SPECIFIC

**When to use:** Reproducing intermittent failures. Deterministic debugging.

**How it works:**
```
1. Field Failure Occurs
   └─> Robot records all sensor data, messages, state to ROSBAG

2. Download ROSBAG from robot
   └─> /data/failure_2024-11-03_15-23-45.bag (2.3 GB)

3. Replay in Lab (Deterministic)
   └─> ros2 bag play failure.bag
   └─> Same inputs → Same behavior → Reproducible

4. Debug with Tools
   └─> Slow motion replay
   └─> Step through frame-by-frame
   └─> Visualize in RViz
   └─> Inject modified data (what if LiDAR saw obstacle?)

5. Add to Regression Suite
   └─> tests/regression/rosbag_failure_2024_11_03.py
```

**Strengths:**
- ✅ **Deterministic reproduction** (same inputs every time)
- ✅ Time-travel debugging (replay, rewind, slow-mo)
- ✅ Becomes permanent regression test
- ✅ No need for physical robot to debug

**At Facebook AR:**
> "We built a library of ROSBAG failure scenarios from field. Became our regression test suite - replay in CI nightly. Field Intelligence Loop in action."

**Interview talking point:**
> "For robotics, ROSBAGs are critical - record all sensor data during field failures, replay deterministically in lab. At Facebook AR, we captured failure scenarios as ROSBAGs, replayed in CI as regression tests. When you fix a bug, the ROSBAG ensures it never comes back."

---

### **7. Log Correlation / Distributed Tracing** - Multi-Robot Systems

**When to use:** Multi-robot coordination failures. Distributed system debugging.

**The Problem:**
```
Robot 1 log: [ERROR] Task execution failed
Robot 2 log: [WARN] Unexpected state transition
Robot 3 log: [INFO] Normal operation
Cloud log:   [ERROR] Database timeout
```
**Which are related? Manual correlation = hours/days**

**The Solution: Correlation IDs**
```
Request ID: req-12345-abcde

Robot 1: [10:23:15.234] [req-12345] Requested task assignment
Cloud:   [10:23:15.567] [req-12345] DB query for available tasks
Cloud:   [10:23:18.890] [req-12345] ERROR: DB timeout after 3 sec
Robot 1: [10:23:19.123] [req-12345] ERROR: Task request timeout
```

**Now it's obvious:** Robot 1 error caused by cloud DB timeout (same request ID)

**At Facebook AR:**
> "20+ ROS nodes across distributed workcell. Built AI-powered log correlation - pattern recognition to identify related events. Reduced debugging time from hours to minutes."

**Interview talking point:**
> "For distributed robotics, log correlation with correlation IDs across robots and cloud. At Facebook AR with 20+ ROS nodes, I built AI-powered log analysis - pattern recognition identifies related events. What took hours manually now takes minutes."

---

### **8. Timeline Analysis** - Intermittent Issues

**When to use:** "It fails every day at 3 PM" type problems. Environmental correlation.

**Example:**
```
Customer: "Robots fail navigation around 3 PM every day"

Timeline Analysis:
14:55 - Normal operation, 10 robots active
15:00 - Shift change begins, 50 workers enter warehouse
15:02 - WiFi connected devices: 15 → 65 (50 phones connect)
15:05 - WiFi AP CPU utilization: 30% → 95%
15:07 - Robot coordination messages start dropping packets
15:10 - First robot reports "Task assignment timeout"
15:12 - 5 robots now stuck waiting for task assignment
15:15 - All 10 robots experiencing intermittent connectivity

ROOT CAUSE: WiFi AP overloaded during shift change
FIX: Add 2 more WiFi APs, enable band steering, QoS for robot traffic
```

**Strengths:**
- ✅ Correlates failures with environmental events
- ✅ Reveals patterns (time-of-day, day-of-week, seasonal)
- ✅ Identifies triggers

**Example - Your ESI Story:**
> "That ESD issue at ESI? Timeline analysis showed failures correlated with winter dry air (humidity < 20%). Not a software bug - environmental trigger."

**Interview talking point:**
> "For intermittent failures that happen at specific times, timeline analysis correlates with environmental events. Customer says 'fails at 3 PM' - I plot failures against shift changes, weather data, network traffic. Often reveals the trigger."

---

### **9. Controlled Experiments (A/B Testing in Field)**

**When to use:** Hypothesis validation with production data. Multiple competing theories.

**Example:**
```
Hypothesis: 2.4 GHz WiFi interference causes navigation failures

Experiment Design:
- Fleet A (50 robots): Original WiFi config (2.4 GHz + 5 GHz)
- Fleet B (50 robots): 5 GHz only + channel bonding disabled
- Duration: 1 week
- Metrics: Navigation success rate, task completion time, WiFi latency

Results:
- Fleet A: 78% navigation success, 150ms avg latency
- Fleet B: 91% navigation success, 85ms avg latency
- Statistical significance: p < 0.01

ROOT CAUSE CONFIRMED: 2.4 GHz interference in warehouse
FIX: Migrate all fleets to 5 GHz, disable channel bonding
```

**Strengths:**
- ✅ Validates hypothesis with real production data
- ✅ Statistical confidence (not guessing)
- ✅ Safe (controlled rollout)

**Interview talking point:**
> "For intermittent field issues, controlled experiments - A/B test hypotheses with production fleets. Measure, compare, validate root cause with data instead of guessing. Used this for WiFi optimization - proved 5 GHz reduced failures by 23%."

---

### **10. Chaos Engineering** - Proactive Failure Testing

**When to use:** Finding failures BEFORE customers do. Resilience validation.

**What it is:**
- Intentionally inject failures in controlled way
- Observe system response
- Fix weaknesses

**Example Chaos Tests:**
```python
# Chaos test suite
def test_robot_fails_mid_task():
    """Kill one robot mid-task - does fleet rebalance?"""
    fleet.assign_task(robot_1, task_A)
    wait_until(robot_1.status == "executing")
    robot_1.kill()  # Simulate crash
    assert fleet.reassigns_task(task_A, timeout=30)

def test_wifi_disconnection():
    """Disconnect WiFi for 30 sec - graceful degradation?"""
    robot.disconnect_wifi()
    time.sleep(30)
    # Should continue with cached map, reconnect gracefully
    assert robot.state != "crashed"
    robot.reconnect_wifi()
    assert robot.resumes_task()

def test_sensor_noise_injection():
    """Inject LiDAR noise - navigation still works?"""
    inject_lidar_noise(stddev=0.1)  # 10cm noise
    success = robot.navigate_to(goal)
    assert success  # Should handle noisy sensors

def test_task_queue_overload():
    """Overload with 1000 tasks - system doesn't crash?"""
    for i in range(1000):
        fleet.assign_task(f"task_{i}")
    assert fleet.status != "crashed"
    assert fleet.processes_queue_gracefully()
```

**At Facebook AR:**
> "We ran chaos tests on workcell - injected network latency, sensor failures, unexpected obstacles. Found resilience gaps before customers did."

**Interview talking point:**
> "Chaos engineering: intentionally break things in controlled environments to find weaknesses. At Facebook AR, we injected network latency, sensor failures, obstacle surprises. Validates graceful degradation and error handling. Better we find it than customers."

---

## 🚨 TIGER TEAM LEADERSHIP - Day 1 Response Plan

**Scenario:** Customer calls Monday 8 AM - "10 robots stuck at Osaka warehouse, DDS timeout errors"

**You lead the response. Here's your Day 1 plan:**

### **Hour 1: Form Tiger Team & Kickoff (8:00-9:00 AM)**

**Tiger Team Composition:**
- **Customer Service Lead** - Customer communication, workaround implementation
- **Software Engineering Lead** - Code analysis, hot patch development
- **QA Lead (You)** - Root cause analysis, reproduction, test coverage analysis
- **PA-AMR Architect** (if critical) - System-level decisions

**Kickoff Meeting (30 min):**
1. **Problem statement** (5 min) - What broke? When? How many robots?
2. **Immediate actions** (10 min) - Assign roles, parallel workstreams
3. **End-of-day goals** (5 min) - What must be done by 5 PM?
4. **Communication plan** (5 min) - Who talks to customer? Update frequency?
5. **Next sync** (5 min) - When do we meet again? (Hourly? Every 4 hours?)

---

### **Hour 2-8: Parallel Workstreams (9:00 AM - 5:00 PM)**

#### **Workstream 1: Customer Workaround (URGENT - Customer Service Lead)**
- **Goal:** Get robots operational TODAY (even if hacky)
- **Actions:**
  - Remote desktop to site
  - Try manual restart, config tweaks
  - Implement temporary mitigation (disable feature, revert version)
  - Document workaround for customer
- **Deliverable:** Robots back online by EOD

#### **Workstream 2: Instrumentation & Data Collection (QA Lead - YOU)**
- **Goal:** Get observability into the problem
- **Actions:**
  - **Enable debug logging** at customer site (DDS layer, network stack)
  - **Download ROSBAGs** from affected robots
  - **Pull telemetry data** from last 24 hours
  - **Search historical logs** for pattern (has this happened before?)
- **Deliverable:** Data package for root cause analysis

#### **Workstream 3: Lab Reproduction (SW Engineering Lead)**
- **Goal:** Reproduce failure in controlled environment
- **Actions:**
  - Replay customer ROSBAGs in lab
  - Simulate customer network topology (WiFi APs, latency)
  - Try to trigger DDS timeout locally
  - If reproduced → attach debugger, analyze
- **Deliverable:** Reproducible test case OR "cannot reproduce" analysis

#### **Workstream 4: Code Analysis (SW Engineering Lead)**
- **Goal:** Understand DDS timeout code path
- **Actions:**
  - Review DDS timeout handling code
  - Check recent commits (did we change something?)
  - Review FMEA (was DDS timeout identified? What's RPN?)
  - Identify potential hot patch locations
- **Deliverable:** Probable cause hypotheses + hot patch candidates

---

### **End of Day 1: 5:00 PM Status Meeting (30 min)**

**Required Deliverables:**

1. **Problem Statement** (QA Lead)
   ```
   Title: DDS Discovery Timeout in Osaka Warehouse

   Symptoms:
   - 10 out of 12 robots affected
   - Occurs intermittently, ~5 times/hour
   - Robots freeze for 30 seconds, then recover
   - DDS error code: TIMEOUT_DISCOVERY

   Impact:
   - Customer warehouse at 60% capacity
   - Estimated revenue impact: $5K/day

   Probable Causes (prioritized by likelihood):
   1. Network congestion during shift change (WiFi overload)
   2. DDS participant discovery timing too aggressive
   3. Customer network firewall blocking multicast
   4. Software regression in v1.2.3 DDS config
   5. Environmental (WiFi interference from new equipment)
   ```

2. **Customer Workaround Status** (Customer Service)
   ```
   Workaround Implemented: Increased DDS discovery timeout from 5s → 15s
   Result: Reduced failure rate from 5/hour → 1/hour
   Status: Customer operational at 85% capacity
   Limitation: Not a permanent fix, still seeing occasional timeouts
   ```

3. **Lab Reproduction Status** (SW Engineering)
   ```
   Reproduction Attempt: Replayed customer ROSBAGs
   Result: Cannot reproduce in lab environment

   Key Differences:
   - Lab WiFi: Clean 5 GHz, low utilization
   - Customer WiFi: 2.4 GHz + 5 GHz mixed, 60+ devices
   - Hypothesis: Network congestion trigger

   Next: Need to simulate customer WiFi conditions
   ```

4. **Instrumentation Data Collected** (QA Lead)
   ```
   Data Available:
   - 12 ROSBAGs from affected robots (15 GB total)
   - Debug logs with DDS tracing enabled
   - Network packet captures during failures
   - Timeline correlation with shift changes

   Initial Analysis:
   - Failures correlate with 3:00 PM shift change (WiFi spike)
   - DDS multicast packets showing 15% loss during failures
   - Timeline matches hypothesis: network congestion
   ```

5. **Hot Patch Candidates** (SW Engineering)
   ```
   Option A: Increase DDS timeout (implemented as workaround)
   Option B: Retry logic with exponential backoff
   Option C: Fallback to unicast if multicast fails
   Option D: DDS QoS tuning (reliability, deadline)

   Recommendation: Option C (most robust)
   ETA: 2 days for development + testing
   ```

---

### **Day 2+ Plan:**

**Day 2:**
- SW implements hot patch (Option C)
- QA validates in lab with simulated network congestion
- Customer Service schedules deployment window

**Day 3:**
- Deploy hot patch to Osaka warehouse (canary: 2 robots first)
- Monitor for 4 hours
- If stable, roll out to remaining 10 robots

**Day 4:**
- Full validation (24 hour burn-in)
- FMEA update (was DDS timeout covered? Update RPN)
- Add ROSBAG to regression suite
- Post-mortem meeting (what did we learn?)

---

## 💬 INTERVIEW TALKING POINTS

### **When asked: "How do you do root cause analysis?"**

**Your answer (60 seconds):**
> "I use multiple methods depending on complexity. For simple failures, **5 Whys** - ask why 5 times to get root cause, then verify by fixing it.
>
> For complex failures, **fishbone diagram** to organize hypotheses across Man, Machine, Method, Material, Measurement, Environment.
>
> For robotics specifically, **ROSBAG analysis** - capture sensor data during field failure, replay deterministically in lab. At Facebook AR, this became our regression test suite - field intelligence loop in action.
>
> For distributed systems, **log correlation** with correlation IDs. At Facebook AR with 20+ ROS nodes, I built AI-powered log analysis - reduced debug time from hours to minutes.
>
> And proactively, **FMEA** for risk-based test prioritization. When defects escape, I ask: was it in our FMEA? Was RPN accurate? That's continuous improvement."

---

### **When asked: "Walk me through how you'd handle a production incident"**

**Your answer (90 seconds):**
> "At ESI, we had field failures that took months to find - intermittent issues are hardest. Here's my Day 1 playbook:
>
> **Hour 1:** Form tiger team - customer service, SW lead, QA lead. Kickoff meeting: problem statement, assign roles, end-of-day goals.
>
> **Parallel workstreams:**
> - Customer service implements workaround - get robots operational TODAY
> - QA enables instrumentation - debug logging, ROSBAG collection, telemetry
> - SW attempts lab reproduction - replay ROSBAGs, simulate customer environment
> - Code analysis - review recent changes, check FMEA, identify hot patch candidates
>
> **End of Day 1 deliverables:**
> - Problem statement with probable causes
> - Customer workaround implemented (80%+ operational)
> - Data collected for root cause (ROSBAGs, logs, timeline)
> - Lab reproduction attempt OR cannot-reproduce analysis
>
> **Day 2+:** Implement fix, canary deploy, full validation, FMEA update, post-mortem.
>
> At Facebook AR, this approach worked for DDS timeout issues - timeline analysis showed correlation with shift change WiFi spike. Root cause in 48 hours."

---

### **When asked: "How do you prevent defects from recurring?"**

**Your answer (45 seconds):**
> "Three layers of prevention:
>
> **One:** Immediate - production defect becomes regression test. At Facebook AR, field failures became ROSBAGs in CI. Permanent.
>
> **Two:** Strategic - post-mortem asks 'why did testing miss it?' Coverage gap? Simulation fidelity? FMEA blind spot? Fix the process.
>
> **Three:** Cultural - share learnings across teams. At ESI, we built a knowledge base of failure modes - 'if you see X symptom, check Y first.' Tribal knowledge → documented process.
>
> Key metric: defect recurrence rate. If same bug appears twice, that's a process failure."

---

## 📋 QUICK REFERENCE CARD - Memorize These

**8 RCA Methods:**
1. **5 Whys** - Fast, simple, single-cause
2. **Fishbone** - Complex, multi-factor, team brainstorming
3. **FMEA/RPN** - Proactive, quantitative prioritization
4. **Pareto** - 80/20 rule, resource allocation
5. **Fault Tree** - Safety-critical, redundancy design
6. **ROSBAG Analysis** - Robotics deterministic replay
7. **Log Correlation** - Distributed systems debugging
8. **Timeline Analysis** - Intermittent, environmental triggers

**Day 1 Tiger Team Response:**
1. Form team (customer service, SW, QA)
2. Kickoff meeting (30 min - problem, roles, goals)
3. Parallel workstreams (workaround, instrumentation, reproduction, code analysis)
4. EOD deliverables (problem statement, workaround, data, reproduction attempt)

**Your ESI Story:**
> "At ESI, intermittent galvo motor error took months. Cell phone interference causing encoder jumps. Lesson learned: timeline analysis + controlled experiments validate environmental hypotheses. Now I enable instrumentation Day 1, use ROSBAGs for deterministic replay."

**Your Facebook AR Story:**
> "At Facebook AR, DDS timeout in production. Day 1: instrumentation logging, ROSBAG capture, timeline analysis. Found correlation with WiFi spike during shift change. 48 hours to root cause. That ROSBAG became permanent regression test - field intelligence loop."

---

## ✅ YOU'RE READY

**You've demonstrated:**
- ✅ Day 1 tiger team response (in mock interview)
- ✅ Multiple RCA methods (5 Whys, Fishbone, FMEA, ROSBAG)
- ✅ Real experience (ESI intermittent issues, Facebook AR distributed debugging)
- ✅ Systematic thinking (not guessing)

**Now PRACTICE saying these OUT LOUD!**

---

**Status:** ✅ COMPLETE - Root cause analysis methods captured

**Last Updated:** November 3, 2025 (Interview Day - 1 hour to go!)

**Next Step:** Generate PDF and STOP STUDYING - GO PRACTICE VERBALLY
