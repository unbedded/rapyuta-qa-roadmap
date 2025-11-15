# AMR Functional Safety Architecture - Software in the Safety Loop

**Date:** November 4, 2025
**Purpose:** Understanding functional safety for warehouse AMR protective stop
**Your Background:** EN61010 hardware safety, TÜV certification
**Key Insight:** AMR protective stop requires safety-rated software - this is next-level beyond hardware interlocks

**Companion Document:** See `amr_safe-std-japan.md` for standards/certification (ISO 3691-4, PSE, JIS D 6802)

---

## 🎯 THE FUNDAMENTAL DIFFERENCE

### **EN61010/TÜV Experience (Hardware Safety)**
**Test Equipment Safety:**
- Door switch physically cuts power (hardware interlock)
- Thermal cutoff opens circuit (hardware sensor → hardware action)
- Over-current breaker trips (hardware protection)
- Safety ground (passive protection)

**Key Characteristic:** Hardware → Hardware
- Sensor failure modes predictable (open circuit, short circuit)
- No software in critical path
- Component fails → safe state (power off)

---

### **AMR Protective Stop (Software Safety)**
**Obstacle Detection Safety Function:**
1. LiDAR detects obstacle at 3m
2. **Software processes point cloud** (identify object, calculate distance)
3. **Software calculates stopping distance** (speed + reaction time + brake distance)
4. **Software commands motor controllers** to brake
5. Motor controllers apply brakes

**Key Characteristic:** Sensor → **Software** → Actuator
- **Software is the safety function**
- If software fails (bug, crash, timing) → robot doesn't stop → collision
- Multiple failure modes: sensor error, processing error, communication failure, actuator failure

**This is fundamentally different - and this is next-level safety certification.**

---

## 📊 FUNCTIONAL SAFETY STANDARDS

### **ISO 13849-1:2023 - Safety of Machinery**
**Full Title:** Safety of machinery - Safety-related parts of control systems - Part 1: General principles for design

**What It Covers:**
- Performance Levels (PLa to PLe) - probability of dangerous failure
- Architecture categories (B, 1, 2, 3, 4) - redundancy and monitoring
- Diagnostic coverage (DC) - how well faults are detected
- Mean Time To dangerous Failure (MTTFd)
- Common Cause Failures (CCF) - correlated failures

**Used For:**
- Machinery safety (presses, robots, conveyors, AMRs)
- Safety functions with reaction time <1 second
- Electro-mechanical systems with software

---

### **IEC 61508 - Functional Safety of E/E/PE Systems**
**Full Title:** Functional Safety of Electrical/Electronic/Programmable Electronic Safety-related Systems

**What It Covers:**
- Safety Integrity Levels (SIL 1 to SIL 4) - similar to Performance Levels
- Software development lifecycle (V-model)
- Systematic capability (SC) - software development rigor
- Hardware fault tolerance
- Proof testing and diagnostics

**Used For:**
- Process control (chemical plants, refineries)
- Automotive safety (ISO 26262 - derived from IEC 61508)
- Railway signaling
- **AMRs often reference IEC 61508 for software development**

**Relationship:** ISO 13849-1 is simpler, machinery-focused. IEC 61508 is more comprehensive, covers entire lifecycle.

---

## 🔧 PERFORMANCE LEVELS (ISO 13849-1)

### **Performance Level (PL) = Probability of Dangerous Failure per Hour**

| **Level** | **Failure Rate (per hour)** | **Application** | **Architecture** |
|-----------|----------------------------|----------------|-----------------|
| PLa | 10^-4 to 10^-5 | Low risk (reversible injury) | Single channel, no diagnostics |
| PLb | 3×10^-6 to 10^-5 | Moderate risk | Single channel, some diagnostics |
| PLc | 10^-6 to 3×10^-6 | Moderate-high risk | Single channel, high diagnostics |
| **PLd** | **10^-7 to 10^-6** | **AMR typical** ⭐ | Two channels, diagnostics |
| PLe | 10^-8 to 10^-7 | Very high risk (irreversible/death) | Two channels, high diagnostics |

---

### **Why PA-AMR Protective Stop Requires PLd**

**Risk Assessment (ISO 12100):**
- **Severity (S):** S2 (serious injury) - human collision with 200 kg robot at 1.6 m/s
- **Exposure (E):** E2 (frequent/continuous) - pick assist = humans always near robot
- **Avoidability (A):** A1 (scarcely possible) - human may not see robot approaching from behind

**Required Performance Level: PLd**
- 1 dangerous failure per 1-10 million operating hours
- Typical AMR operates 3000 hrs/year
- PLd = 1 failure per 300-3000 robot-years of fleet operation

**What This Means:**
- Redundancy required (two independent channels)
- Diagnostic coverage >90% (detect most faults before they cause accidents)
- Systematic capability SC2 (rigorous software development)
- Proven components (certified sensors, safety PLCs)

---

## 🏗️ AMR SAFETY ARCHITECTURE OPTIONS

### **Option 1: Safety PLC Architecture** ⭐ Most Common

```
┌─────────────────────────────────────────────────────────┐
│                    NON-SAFETY DOMAIN                     │
│                                                          │
│  ┌──────────┐                                           │
│  │  LiDAR   │─────┐                                     │
│  │  Camera  │     │                                     │
│  │ (standard)│    ▼                                     │
│  └──────────┘  ┌─────────────────────┐                 │
│                │  Main Computer      │                 │
│                │  (ROS2 Navigation)  │                 │
│                │  - SLAM             │                 │
│                │  - Path Planning    │                 │
│                │  - Obstacle Avoid.  │                 │
│                └──────────┬──────────┘                 │
│                           │                             │
│                           ▼                             │
│                  ┌─────────────────┐                    │
│                  │ Motion Commands │                    │
│                  │ (speed, direction)                   │
│                  └────────┬────────┘                    │
└──────────────────────────┼─────────────────────────────┘
                           │
              ┌────────────▼────────────┐
              │    SAFETY DOMAIN        │
              │                         │
┌─────────────┼─────────────────────────┼─────────────┐
│             ▼                         │             │
│  ┌─────────────────────┐              │             │
│  │   SAFETY PLC        │              │             │
│  │ (ISO 13849-1 PLd)   │              │             │
│  │                     │              │             │
│  │ Functions:          │              │             │
│  │ - Monitor zones     │◀─────────────┘             │
│  │ - Check speed       │   Safety-rated LiDAR       │
│  │ - Validate commands │   (certified, dual-channel)│
│  │ - Override if unsafe│                            │
│  │ - E-stop handling   │◀─── Hardware E-stop        │
│  │ - Diagnostics       │     (redundant circuit)    │
│  └──────────┬──────────┘                            │
│             │                                        │
│             ▼                                        │
│    ┌─────────────────┐                              │
│    │  Safe Outputs   │                              │
│    │  - STO (Safe    │                              │
│    │    Torque Off)  │                              │
│    │  - SS1 (Safe    │                              │
│    │    Stop 1)      │                              │
│    └────────┬────────┘                              │
└─────────────┼───────────────────────────────────────┘
              │
              ▼
     ┌─────────────────┐
     │  Motor Drivers  │
     │  (with STO      │
     │   input)        │
     └────────┬────────┘
              │
              ▼
        ┌──────────┐
        │  Motors  │
        │ + Brakes │
        └──────────┘
```

---

#### **How It Works:**

**Normal Operation:**
1. Main computer (ROS2) calculates motion commands
2. Commands pass through Safety PLC
3. Safety PLC validates:
   - Speed within limits for detected human proximity?
   - Protective field violated?
   - E-stop active?
4. If OK → commands forwarded to motor drivers
5. If NOT OK → Safety PLC sends Safe Torque Off (STO) to motors

**When Main Computer Crashes:**
1. Safety PLC detects: no heartbeat from main computer
2. Safety PLC independently monitors safety-rated LiDAR
3. If human in protective field → Safety PLC triggers STO
4. Robot stops safely even though main computer crashed

**Key Components:**

**Safety-Rated LiDAR:**
- Sick S3000, Pilz PSENscan, Omron OS32C (examples)
- Certified to IEC 61496-1 (electro-sensitive protective equipment)
- Dual-channel internal architecture (two independent measurement channels)
- Self-diagnostics detect sensor faults (dirty lens, misalignment, electronics failure)
- Diagnostic coverage >99% (detect 99% of dangerous faults)

**Safety PLC:**
- Siemens Simatic Safety, Pilz PNOZmulti, Beckhoff TwinSAFE (examples)
- Certified to ISO 13849-1 PLe or IEC 61508 SIL 3
- Dual-processor architecture (two CPUs compare results)
- If processors disagree → safe state (outputs off)
- Program validated by TÜV/certification body

**Safe Outputs:**
- **STO (Safe Torque Off):** Removes power to motor (Category 0 stop per IEC 60204-1)
- **SS1 (Safe Stop 1):** Controlled deceleration, then STO (Category 1 stop)
- **SS2 (Safe Stop 2):** Controlled stop, maintains torque (e.g., hold position on slope)
- **SLS (Safely Limited Speed):** Monitors speed, stops if exceeded

---

#### **Advantages of Safety PLC Architecture:**

✅ **Main computer can be non-safety-rated** (standard Linux, ROS2)
- Freedom to update software without breaking safety certification
- Can use cutting-edge algorithms (SLAM, ML) without safety constraints

✅ **Safety PLC uses proven, certified components**
- Safety PLC: Certified by TÜV to PLe
- Safety LiDAR: Certified to IEC 61496-1
- Reduce certification effort (components already certified)

✅ **Clear separation of concerns**
- Main computer: Performance (navigation, efficiency)
- Safety PLC: Safety (never allow dangerous motion)

✅ **Easier to maintain certification**
- Update path planning algorithm → doesn't affect safety certification
- Only changes to Safety PLC logic require re-certification

---

#### **Disadvantages:**

❌ **Cost:** Safety PLC + safety-rated sensors expensive (~$5K-10K per robot)

❌ **Complexity:** Two systems to integrate, debug, maintain

❌ **Conservative:** Safety PLC typically more restrictive (may stop robot when main computer thinks it's safe)

---

### **Option 2: Certified Software Architecture** (Less Common)

Certify the main control software itself to ISO 13849-1 PLd:

```
┌───────────────────────────────────────────┐
│    SAFETY-CERTIFIED MAIN COMPUTER         │
│                                            │
│  ┌─────────────────────────────────────┐  │
│  │  Safety-Certified OS                │  │
│  │  (Real-Time Linux, QNX, VxWorks)    │  │
│  │                                      │  │
│  │  ┌───────────────────────────────┐  │  │
│  │  │ Safety-Certified Functions    │  │  │
│  │  │ - Obstacle detection          │  │  │
│  │  │ - Stopping distance calc      │  │  │
│  │  │ - Safe motion control         │  │  │
│  │  │ - Diagnostics                 │  │  │
│  │  └───────────────────────────────┘  │  │
│  │                                      │  │
│  │  ┌───────────────────────────────┐  │  │
│  │  │ Non-Safety Functions          │  │  │
│  │  │ - SLAM, path planning         │  │  │
│  │  │ - Fleet coordination          │  │  │
│  │  └───────────────────────────────┘  │  │
│  └─────────────────────────────────────┘  │
│                                            │
└─────────────┬──────────────────────────────┘
              │
              ▼
     ┌─────────────────┐
     │  Motor Drivers  │
     └─────────────────┘
```

---

#### **Requirements for Certified Software:**

**1. Systematic Capability SC2 (IEC 61508-3)**
- Formal software development process (V-model)
- Requirements traceability (each requirement → test case)
- Modular design with interfaces defined
- Static code analysis (no buffer overflows, null pointers, undefined behavior)
- Code reviews (minimum 2 reviewers for safety functions)
- Version control with audit trail

**2. Software Architecture**
- Safety functions isolated from non-safety functions
- Partitioning (safety code cannot be corrupted by non-safety code)
- Watchdog timers (detect software hangs)
- Memory protection (MMU prevents buffer overruns affecting safety)
- Diverse redundancy (two algorithms for critical calculations)

**3. Testing**
- Unit tests: >90% code coverage for safety functions
- Integration tests: Interface validation
- System tests: All safety requirements validated
- Fault injection: Software crash, memory corruption, timing delays
- Environmental stress: Temperature, vibration, EMI

**4. Static Analysis**
- MISRA C compliance (if C/C++)
- Formal verification (mathematical proof of correctness - rare)
- Worst-case execution time (WCET) analysis

**5. Documentation**
- Software Safety Plan
- Software Requirements Specification (SRS)
- Software Design Description (SDD)
- Verification & Validation Report
- Configuration management records

---

#### **Challenges:**

❌ **ROS2 is NOT safety-certified**
- ROS2 DDS middleware not certified
- C++ standard library not safety-certified
- Must either:
  - Certify ROS2 stack (huge effort, unlikely)
  - Bypass ROS2 for safety functions (complex)
  - Use safety-certified RTOS underneath (partitioning)

❌ **Updates break certification**
- Bug fix in obstacle detection → re-certification required
- Path planning update → must prove safety functions not affected
- Security patch → re-test and re-certify

❌ **Long certification cycle**
- Initial certification: 12-18 months typical
- Re-certification after changes: 3-6 months

❌ **High cost**
- Certification body fees: $50K-200K
- Development overhead: 2-3× longer than non-safety software

---

#### **When This Approach Makes Sense:**

✅ Cost-sensitive (avoid expensive safety PLC hardware)
✅ Very high production volume (amortize certification cost)
✅ Tight integration needed (safety PLC latency unacceptable)
✅ Company has existing functional safety expertise

**Reality:** Most AMR companies use Safety PLC architecture (Option 1).

---

## 🧪 QA TESTING FOR FUNCTIONAL SAFETY

### **1. Response Time Testing**

**Requirement:** Protective stop <200ms from obstacle detection to brake engagement

**Test Setup:**
- Robot moving at max speed (1.6 m/s)
- High-speed camera (1000 fps) records test
- Instrumented obstacle (knows exact moment it enters protective field)
- Accelerometer on robot (detects when braking starts)

**Test Cases:**
1. **Baseline:** Obstacle suddenly enters field, CPU load 10%
2. **High CPU Load:** Same, but CPU load 90% (stress test)
3. **Network Latency:** Add 50ms DDS latency (simulate network congestion)
4. **Worst-Case Trajectory:** Obstacle from side (90° angle, least reaction time)
5. **Multiple Obstacles:** 10 obstacles detected simultaneously (processing load)

**Pass Criteria:**
- 95th percentile: <200ms
- 99th percentile: <250ms
- 100th percentile (max): <300ms

**Why 95th percentile?**
- Occasional outliers acceptable if robot still stops safely
- 100% compliance impossible (cosmic rays can cause single-event upsets!)
- Safety analysis accounts for statistical variation

---

### **2. Fault Injection Testing**

**Purpose:** Verify Safety PLC stops robot even when main computer fails

#### **Test 2.1: Main Computer Crash**
**Procedure:**
1. Robot operating normally, human in protective field
2. Kill main computer process (simulate crash)
3. Verify: Safety PLC detects loss of heartbeat within 100ms
4. Verify: Safety PLC triggers STO (Safe Torque Off)
5. Verify: Robot stops within safe distance

**Pass Criteria:**
- Heartbeat timeout <100ms
- STO triggered immediately after timeout
- Robot stops (motors de-energized)

---

#### **Test 2.2: Sensor Failure**
**Procedure:**
1. Robot operating, obstacle at 2m
2. Inject fault: Disconnect one LiDAR channel (dual-channel sensor)
3. Verify: Safety LiDAR detects discrepancy between channels
4. Verify: Safety LiDAR signals fault to Safety PLC
5. Verify: Safety PLC triggers STO (fail-safe)

**Pass Criteria:**
- Sensor diagnostics detect fault <1 second
- Safety PLC receives fault signal
- Robot stops (STO triggered)
- Fault logged for maintenance

---

#### **Test 2.3: Communication Failure**
**Procedure:**
1. Robot operating, Safety PLC monitoring
2. Inject fault: Disconnect Ethernet between main computer and Safety PLC
3. Verify: Safety PLC detects communication loss <200ms
4. Verify: Safety PLC continues monitoring safety sensors independently
5. Verify: If obstacle enters field, Safety PLC stops robot (without main computer)

**Pass Criteria:**
- Communication timeout detected <200ms
- Safety PLC operates independently (doesn't need main computer)
- Protective stop still functional

---

#### **Test 2.4: Motor Driver Failure**
**Procedure:**
1. Safety PLC commands motor to stop (STO signal)
2. Inject fault: Motor driver ignores STO (stuck-on failure)
3. Verify: Safety PLC detects motor still has torque (feedback monitoring)
4. Verify: Safety PLC activates secondary safety contactor (hardware cutoff)

**Pass Criteria:**
- Feedback monitoring detects failure <100ms
- Secondary safety mechanism activates
- Power physically disconnected from motor

---

### **3. Systematic Capability Testing (Software Quality)**

**Code Coverage Testing:**
- **Unit Tests:** >90% line coverage for safety functions
- **Branch Coverage:** >85% for safety functions
- **MC/DC Coverage:** Modified Condition/Decision Coverage (for PLd/SIL 2)

**Tools:**
- gcov, lcov (C/C++)
- pytest-cov (Python, if used for safety functions)

**Example:**
```c
// Safety function: Check if obstacle in protective field
bool isObstacleInProtectiveField(float distance) {
    if (distance < PROTECTIVE_FIELD_DISTANCE) {  // Branch 1
        return true;
    } else {                                      // Branch 2
        return false;
    }
}

// Tests must cover:
// 1. distance = 0.5m (< 1.0m threshold) → Branch 1
// 2. distance = 1.5m (> 1.0m threshold) → Branch 2
// 3. distance = 1.0m (exactly at threshold) → Boundary test
```

---

**Static Analysis:**
- **MISRA C Compliance** (if C/C++ safety code)
- **Lint tools:** cppcheck, clang-tidy
- **Formal verification tools:** Polyspace, SPARK (Ada)

**Check for:**
- Buffer overflows
- Null pointer dereferences
- Uninitialized variables
- Dead code (unreachable)
- Divide by zero
- Integer overflow
- Use-after-free

---

**Cyclomatic Complexity:**
- Safety functions: Complexity <10 (simple, testable)
- Complex functions split into smaller units

**Why?**
- High complexity = more branches = more test cases = higher bug risk
- ISO 13849-1 encourages low complexity for testability

---

### **4. Diagnostic Coverage Validation**

**Diagnostic Coverage (DC) = % of dangerous faults detected by diagnostics**

**ISO 13849-1 Requirements:**
- **PLd:** DC >90% (high diagnostic coverage)

**Example Diagnostics:**

**Sensor Diagnostics:**
- Dual-channel comparison (channel A vs channel B)
- Range check (distance value in valid range?)
- Plausibility check (distance change <max robot speed?)
- Signal quality (noise level, beam intensity)

**Processor Diagnostics:**
- Watchdog timer (software executing?)
- RAM test (memory corruption?)
- Cross-comparison (processor A vs processor B)
- Input/output test (read back written values)

**Test:**
- Inject 100 different faults (sensor, processor, communication, actuator)
- Count: How many detected by diagnostics?
- DC = (detected faults / total dangerous faults) × 100%
- Must achieve >90% for PLd

---

### **5. Integration Testing with Safety PLC**

**Test Environment:**
- Real Safety PLC (not simulation!)
- Real safety-rated sensors
- Real motor drivers with STO inputs
- Hardware-in-Loop (HWIL) test bench

**Test Scenarios:**

**Scenario A: Main Computer Commands Unsafe Motion**
1. Safety PLC configured: Max speed 1.6 m/s
2. Main computer commands: 2.5 m/s (unsafe!)
3. Verify: Safety PLC detects speed violation
4. Verify: Safety PLC limits speed to 1.6 m/s (or triggers STO)

**Scenario B: Protective Field Violation**
1. Human enters protective field (1.0m from robot)
2. Main computer may or may not detect (doesn't matter)
3. Verify: Safety PLC independently detects via safety LiDAR
4. Verify: Safety PLC triggers SS1 (safe stop with ramp)
5. Verify: Robot stops within 0.3m

**Scenario C: E-Stop Pressed During Motion**
1. Robot moving at 1.6 m/s
2. Hardware E-stop pressed
3. Verify: Safety PLC detects E-stop within 10ms
4. Verify: Safety PLC triggers STO immediately
5. Verify: Motors de-energized (no controlled ramp, immediate cutoff)

---

### **6. Environmental Stress Testing**

**Temperature:**
- Operating range: -10°C to +50°C (warehouse extremes)
- Test safety functions at temperature extremes
- Verify: Response time <200ms at both extremes

**Electromagnetic Interference (EMI):**
- Test near large motors, welders, RF transmitters
- Verify: Safety sensors not affected (immunity testing per IEC 61000-6-2)
- Verify: False positives acceptable (robot stops unnecessarily = safe)
- Verify: NO false negatives (robot ignores obstacle = dangerous)

**Vibration:**
- Warehouse floor irregularities, pallet drops
- Verify: Safety sensors maintain accuracy
- Verify: Connector vibration doesn't cause intermittent faults

**Dust/Dirt:**
- Simulate 6 months of warehouse dust accumulation on LiDAR window
- Verify: Sensor diagnostics detect degradation
- Verify: Robot enters degraded mode (reduced speed, maintenance alert)
- Verify: Robot does NOT operate if sensors fail diagnostics

---

## 🎯 INTERVIEW TALKING POINTS - FUNCTIONAL SAFETY

### **Opening Statement (If Safety Architecture Comes Up):**

> "I recognize that AMR safety is fundamentally different from my EN61010 experience. With test equipment, safety is mostly hardware interlocks - a door switch physically cuts power. But with AMR protective stop, **software is in the safety loop** - the LiDAR detects an obstacle, software processes the point cloud, and software commands the brakes. That's ISO 13849-1 functional safety territory.
>
> The typical architecture I've seen is a **two-channel system**: the main computer running ROS2 does navigation, but a safety-rated PLC independently monitors certified sensors and can override unsafe commands. The Safety PLC achieves Performance Level d - one dangerous failure per 1-10 million hours - through redundancy and diagnostic coverage over 90%.
>
> From a QA perspective, this changes everything. We need **fault injection testing** to verify the Safety PLC stops the robot when the main computer crashes, sensors fail, or communication is lost. We need **response time testing** with 95th percentile <200ms even under high CPU load. And we need **diagnostic coverage validation** to prove the system detects over 90% of dangerous faults.
>
> I haven't certified safety software before, but I understand the architecture: dual-channel sensors, safety PLC monitoring independently, Safe Torque Off to motor drivers, and systematic capability for software development. This is an area I'm eager to learn - I have the safety mindset from EN61010, but AMR functional safety is the next level."

---

### **Strategic Questions:**

**For Jean-Noel (QA Process Manager):**

**Q1:** "I'm curious about the safety architecture for PA-AMR's protective stop function. Does Rapyuta use a safety-rated PLC that independently monitors certified sensors, or is the main ROS2 computer certified to ISO 13849-1? I'm asking because this affects the QA test strategy - if there's a Safety PLC, we'd focus on fault injection testing to validate the override behavior."

**Q2:** "For ISO 13849-1 PLd compliance, how does QA validate diagnostic coverage - do you inject faults systematically and measure detection rates, or is there a certified analysis from the Safety PLC vendor?"

**Q3:** "When you do response time testing for the protective stop function, what's the test setup - are you using high-speed cameras and instrumented obstacles, or a different approach?"

---

**For Abhishek (Architecture Staff Engineer):**

**Q1:** "For the protective stop safety function, I assume there's a safety-rated PLC or FPGA that monitors safety-certified LiDAR independently of the main ROS2 navigation computer. I'm curious about the diagnostic coverage - how does the Safety PLC detect sensor failures in real-time, and what's the fail-safe behavior if diagnostics detect a fault?"

**Q2:** "When the main computer commands a motion that the Safety PLC determines is unsafe - say, speed too high for detected human proximity - does the Safety PLC limit the speed (SLS function) or trigger a complete stop (STO)? I'm curious about the trade-off between safety and operational availability."

**Q3:** "For dual-channel safety architecture, how do you handle common-cause failures - things that could affect both the main computer and Safety PLC simultaneously, like power glitches or EMI? Is there physical separation or diverse hardware?"

---

## 📚 QUICK REFERENCE CARD - FUNCTIONAL SAFETY

### **Key Terms:**

| **Term** | **Definition** | **Example** |
|---------|---------------|-------------|
| **PLd** | Performance Level d (ISO 13849-1) | 10^-7 to 10^-6 failures/hour |
| **SIL** | Safety Integrity Level (IEC 61508) | SIL 2 ≈ PLd |
| **STO** | Safe Torque Off | Removes power to motor (emergency) |
| **SS1** | Safe Stop 1 | Controlled deceleration, then STO |
| **SLS** | Safely Limited Speed | Monitors speed, stops if exceeded |
| **DC** | Diagnostic Coverage | % of dangerous faults detected |
| **SC** | Systematic Capability (IEC 61508) | Software development rigor |
| **MTTFd** | Mean Time To dangerous Failure | Average time until dangerous failure |
| **CCF** | Common Cause Failure | Single event affects multiple channels |

---

### **Safety Architecture Comparison:**

| **Aspect** | **Safety PLC (Option 1)** | **Certified Software (Option 2)** |
|-----------|--------------------------|----------------------------------|
| Main computer | Non-safety (ROS2, Linux) | Safety-certified OS + software |
| Sensors | Safety-rated (certified) | Can use standard sensors |
| Cost | Safety PLC + sensors: $5K-10K | Software certification: $50K-200K |
| Flexibility | Easy to update non-safety code | Updates require re-certification |
| Time to market | Faster (use certified components) | Slower (12-18 month certification) |
| **Industry preference** | **Most common** ⭐ | Rare for AMRs |

---

### **QA Test Categories:**

1. **Response Time** - <200ms (95th percentile)
2. **Fault Injection** - Main computer crash, sensor fail, communication loss
3. **Diagnostic Coverage** - >90% detection rate (PLd requirement)
4. **Code Coverage** - >90% for safety functions
5. **Environmental Stress** - Temperature, EMI, vibration, dust
6. **Integration** - Safety PLC overrides unsafe commands

---

### **Your Confidence Level:**

**Can Confidently Discuss:**
- ✅ Two-channel architecture concept
- ✅ ISO 13849-1 PLd requirements
- ✅ Fault injection testing approach
- ✅ Response time validation
- ✅ Why AMR safety is different from EN61010

**Frame as Learning Opportunity:**
- ✅ "I haven't programmed safety PLCs, but eager to learn"
- ✅ "This is next-level beyond my hardware safety experience"
- ✅ "I understand the architecture conceptually and the QA implications"

---

## 🔗 RESOURCES

### **Standards (Key Sections to Skim):**
- **ISO 13849-1:2023** - Part 1, Chapters 1-5 (Performance Levels, architecture)
- **IEC 61508-3:2010** - Software requirements (if time permits)
- **IEC 60204-1** - Safety of machinery (electrical equipment)
- **IEC 61496-1** - Electro-sensitive protective equipment (safety sensors)

### **Safety Component Vendors:**
- **Safety PLCs:** Siemens Simatic Safety, Pilz PNOZmulti, Beckhoff TwinSAFE
- **Safety LiDARs:** Sick S3000/microScan3, Pilz PSENscan, Omron OS32C
- **Motor Drives with STO:** SEW Eurodrive, Siemens, Schneider Electric

### **Quick Learning Resources:**
- TÜV SÜD: "Functional Safety for Mobile Robots" white paper
- Pilz: "Safety Compendium" (free download, excellent reference)
- Sick: "Safe Robotics" application guide

---

**Last Updated:** November 4, 2025
**Purpose:** Understanding functional safety architecture for AMR interviews
**Status:** Ready for Rounds 2 & 3 - demonstrates next-level safety thinking

