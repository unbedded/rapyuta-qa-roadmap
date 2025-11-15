# Japanese Warehouse AMR Safety Standards - Pick Assist Robotics

**Date:** November 4, 2025
**Purpose:** QA Engineer interview prep - PA-AMR safety/compliance for Japan warehouse market
**Your Background:** EN61010, TÜV certification experience
**Target:** Rapyuta Robotics PA-AMR (Pick Assist Autonomous Mobile Robot)

---

## 🎯 EXECUTIVE SUMMARY: PA-AMR Safety in Japan

**Primary Standard:** ISO 3691-4:2023 / JIS D 6802:2022 (Driverless Industrial Trucks)
**Electrical Safety:** PSE Mark Category A (mandatory for Japan market)
**Mobile Manipulator Consideration:** ISO 10218 (for manipulation, if applicable) + ISO 3691-4 (for mobility)
**Market Context:** Japan's warehouse automation market (67% AMR market share domestically)

---

## 📋 JAPAN WAREHOUSE AMR MARKET CONTEXT

### **Why Warehouse Automation Safety Matters in Japan**

**Labor Shortage Crisis:**
- Aging population (29% over 65 years old)
- Declining working-age population
- Warehouse/logistics labor shortage driving automation adoption
- **67% of Japan's warehouse AMR market** served by advanced solutions

**Pick Assist AMR Use Case:**
- Robot follows human picker through warehouse aisles
- Human picks items from shelves → places in robot cart
- Reduces walking distance for human pickers (ergonomic benefit)
- Increases picking efficiency (2-3x typical improvement)
- **Safety critical:** Humans and robots work in close proximity continuously

**Rapyuta PA-AMR Specifics:**
- Autonomous mobile base (LiDAR, 3D cameras)
- Optional manipulator arm (for goods-to-person picking)
- Fleet coordination (10-100+ robots in single facility)
- Cloud-connected (rapyuta.io platform)
- Operates in narrow aisles with human pickers

---

## 📊 REGULATORY FRAMEWORK FOR PA-AMR IN JAPAN

### **1. PRIMARY STANDARD: ISO 3691-4 / JIS D 6802**

#### **ISO 3691-4:2023** (International Standard)
**Japanese Implementation:** JIS D 6802:2022

**Full Title:**
"Industrial trucks - Safety requirements and verification - Part 4: Driverless industrial trucks and their systems"

**Scope - What It Covers:**
- AGVs (Automated Guided Vehicles) - follow fixed paths
- AMRs (Autonomous Mobile Robots) - dynamic path planning
- AGCs (Automated Guided Carts) - simple load carriers
- **PA-AMRs (Pick Assist AMRs)** - human-following robots ✅ RAPYUTA
- Driverless industrial trucks with loads up to 10,000 kg

**Published:** 2023 (very recent - bleeding edge compliance)

**Key Change from Previous Versions:**
- Stronger emphasis on human-robot collaboration zones
- Dynamic risk assessment for changing environments
- Multi-robot fleet coordination requirements
- Cybersecurity considerations for cloud-connected systems

---

#### **ISO 3691-4: Core Safety Requirements**

**1. Safety Zones (Mandatory)**

**Protective Field:**
- Robot must detect obstacles and stop BEFORE contact
- Stopping distance calculation: robot speed + reaction time + brake distance
- Typical requirement: Stop within 0.3m - 1.0m of obstacle (depends on speed)

**Warning Field:**
- Robot reduces speed when obstacle enters warning zone
- Allows smoother human-robot interaction (not abrupt stops)
- Typical: 1.5m - 3.0m from robot

**PA-AMR Specific Challenge:**
- Human picker intentionally walks close to robot (loading items)
- Safety system must distinguish: "human loading" vs "human obstacle"
- Solution: Context-aware zones (e.g., reduced safety field when stationary)

---

**2. Emergency Stop Requirements**

**Hardware E-Stop:**
- Physical button accessible from all sides of robot
- IEC 60204-1 Category 0 or Category 1 stop
- Red mushroom button (ISO 13850 standard)

**Software E-Stop (Safety Functions):**
- Protective stop when obstacle detected
- Speed reduction in warning zones
- Collision avoidance (pre-emptive stop)

**Testing Requirements:**
- E-stop response time: <200ms typical
- Stop distance validation at max speed
- Degraded mode testing (one sensor fails, E-stop still works)

---

**3. Navigation Safety**

**Path Planning:**
- Dynamic obstacle avoidance
- Safe distances from walls, shelves, humans
- No sudden direction changes near humans

**Collision Avoidance:**
- Multi-sensor fusion (LiDAR + 3D camera + ultrasonics)
- Predict human trajectories (not just static detection)
- Slow down when human detected in path

**PA-AMR Specific:**
- **Human-following behavior:** Robot maintains 1-2m behind picker
- **Shelf clearance:** Robot must not collide with protruding items
- **Aisle width:** Ensure safe passing when two robots/humans meet

---

**4. Load Safety (Critical for PA-AMR)**

**Load Handling Requirements:**
- Maximum load capacity clearly marked (e.g., 200 kg)
- Load stability monitoring (prevent tip-over)
- Unbalanced load detection (weight distribution sensors)
- Warning if load exceeds limits

**PA-AMR Specific Hazards:**
- Human places heavy/awkward items in robot cart
- Uneven loading (all weight on one side)
- Protruding items interfere with sensors or clearance

**Testing:**
- Tip-over testing with unbalanced loads
- Maximum load capacity validation
- Dynamic stability (turning with heavy load)
- Emergency stop with full load (stopping distance increases)

---

**5. Human-Robot Interaction Safety**

**Collaborative Operation:**
- Robot operates in shared human workspace (aisles)
- Human intentionally interacts with robot (loading items)
- Safety system must allow interaction while preventing accidents

**Speed Limits:**
- ISO 3691-4 typical limit: 1.6 m/s (5.8 km/h) in human zones
- Reduced speed when human detected: 0.5 m/s typical
- Stationary when human loading items (best practice)

**Visibility/Awareness:**
- Visual indicators (LED strips showing robot state: moving, stopped, error)
- Audible warnings (backup beeper, warning chirps)
- Clear "front" and "back" of robot (directional clarity)

---

**6. Fleet Management Safety**

**Multi-Robot Coordination:**
- Prevent robot-robot collisions
- Traffic management in narrow aisles
- Priority rules (e.g., loaded robot has priority)
- Deadlock prevention (two robots face-to-face in narrow aisle)

**Testing at Scale:**
- 2-robot collision avoidance (baseline)
- 10-robot fleet coordination (typical deployment)
- 50-100+ robot stress testing (large facilities)

**PA-AMR Specific:**
- Cloud-connected fleet (rapyuta.io) - what if cloud connection lost?
- Fail-safe: Each robot must avoid collisions independently (not rely on cloud)

---

### **2. MOBILE MANIPULATOR CONSIDERATIONS**

**PA-AMR with Manipulator Arm:**
If Rapyuta PA-AMR includes robotic manipulator arm (goods-to-person picking):

**ISO 10218-1:2025 / JIS B 8433-1** (Industrial Robots - Part 1: Robots)
**ISO 10218-2:2025 / JIS B 8433-2** (Industrial Robots - Part 2: Robot Systems)

**Key Requirement:**
- As of 2025, **ISO 10218 explicitly defers to ISO 3691-4 for mobility behaviors**
- Mobile manipulator = ISO 3691-4 (mobile base) + ISO 10218 (arm)

**Safety Considerations:**
- Arm workspace vs safety zones (arm extends beyond robot footprint)
- Collaborative operation (arm operates near humans)
- Power and force limiting (ISO/TS 15066 - collaborative robots)
- Pinch points when arm moves near shelves/cart

**Testing:**
- Arm collision forces (must be below ISO/TS 15066 limits)
- Emergency stop affects both base and arm
- Coordinated motion (base stops → arm stops)

---

### **3. ELECTRICAL SAFETY - PSE MARK (MANDATORY)**

#### **PSE = Product Safety Electrical Appliance & Materials Law**

**Regulatory Authority:** METI (Ministry of Economy, Trade, and Industry)
**Governing Law:** Electrical Appliance and Material Safety Law (DENAN Law)

---

#### **PSE Category A - Diamond Mark (Likely for PA-AMR)**

**Specified Electrical Appliances (Higher Risk):**
- Products with motors >200W
- Products with lithium-ion batteries >400Wh
- Products operating >50V AC or >120V DC

**PA-AMR likely Category A because:**
- Drive motors: 500W+ each (2 motors typical)
- Lithium-ion battery: 10-20 kWh typical (warehouse robot endurance)
- Safety sensors/computers: 24V-48V DC systems

**Requirements:**
1. **Third-Party Testing** (Cannot self-certify)
   - Accredited lab testing (TÜV SÜD, TÜV Rheinland, JET, JQA)
   - Test to Japanese standards or IEC standards with Japanese deviations
   - Electrical safety: insulation, grounding, short circuit protection
   - EMC: Emissions and immunity testing

2. **Factory Inspection**
   - Initial factory audit before certification
   - Annual surveillance audits
   - Manufacturing process verification
   - Quality control system audit

3. **Certification Mark**
   - Diamond PSE mark on product label
   - Validity: 3, 5, or 7 years (depending on product classification)
   - Re-certification required before expiry

**Timeline:**
- Testing: 4-8 weeks
- Factory audit: 1-2 weeks
- Certification issuance: 2-4 weeks
- **Total: 3-4 months typical**

---

#### **PSE Testing Standards for AMR**

**Electrical Safety:**
- IEC 60950-1 or IEC 62368-1 (electrical equipment safety)
- Japanese deviations apply (voltage, plug types, insulation)

**Battery Safety:**
- IEC 62133 (lithium-ion battery safety)
- IEC 62619 (industrial lithium-ion batteries)
- UN38.3 (lithium battery transport safety)

**EMC (Electromagnetic Compatibility):**
- VCCI Class A or Class B (Japanese EMC standard)
- IEC 61000-6-2 (immunity - industrial)
- IEC 61000-6-4 (emissions - industrial)

**PA-AMR Specific Concerns:**
- **LiDAR/sensors:** EMI sensitivity (motors/drives interfere with sensors?)
- **Wireless communication:** Wi-Fi, UWB (Ultra-Wideband) for localization
- **Fleet environment:** 50 robots = 50× EMI sources (mutual interference?)

---

### **4. FUNCTIONAL SAFETY (Recommended, Not Mandatory)**

#### **ISO 13849-1** (Safety of Machinery - Safety-related Control Systems)

**Why It Matters:**
- Defines safety integrity levels (Performance Levels: PLa to PLe)
- Structured approach to safety-critical systems
- Common in European CE marking - transferable to Japan

**Typical Performance Level for AMR:**
- **PLd (Performance Level d):** Suitable for warehouse AMR
  - Probability of dangerous failure: 10^-6 to 10^-7 per hour
  - Example: Emergency stop system, protective stop

**Your EN61010 Background Advantage:**
- EN61010 requires functional safety analysis
- ISO 13849-1 methodology similar (fault tree analysis, risk reduction)
- Shows you think beyond compliance to safety architecture

---

### **5. RISK ASSESSMENT (Foundation for All Standards)**

#### **ISO 12100:2010** (Safety of Machinery - Risk Assessment)

**Required by:** ISO 3691-4, ISO 10218, PSE certification

**Process:**
1. **Hazard Identification**
   - List all potential hazards (collision, tip-over, pinch points, electrical shock, battery fire)

2. **Risk Estimation**
   - Severity (S): Minor injury, serious injury, death
   - Probability (P): Rare, occasional, frequent
   - Exposure (E): Rare, frequent, continuous
   - **Risk = S × P × E**

3. **Risk Reduction**
   - **Inherent safety:** Design out hazard (e.g., rounded corners, no pinch points)
   - **Safeguarding:** Add safety devices (LiDAR, E-stop, speed limits)
   - **Information:** Warnings, training, labels

4. **Residual Risk Documentation**
   - What risks cannot be eliminated?
   - Disclosed in user manual: "Do not walk in front of moving robot"

**PA-AMR Specific Hazards:**

| **Hazard** | **Severity** | **Risk Reduction** |
|-----------|-------------|-------------------|
| Collision with human | Serious injury | Protective stop, speed limits, warning zones |
| Robot tips over (unbalanced load) | Moderate injury | Load sensors, tip-over prevention, max load limit |
| Pinch point (manipulator arm) | Serious injury | Force limiting, soft padding, emergency stop |
| Battery fire | Serious injury/death | Battery management system, thermal monitoring, fire suppression |
| Fleet collision (robot-robot) | Equipment damage | Fleet coordination, anti-collision sensors |
| Cyber attack (cloud control) | Varies | Encryption, authentication, fail-safe defaults |

---

## 🔍 PA-AMR SPECIFIC SAFETY TESTING SCENARIOS

### **Scenario 1: Human Picker Loading Items**

**Situation:**
- Robot following human picker
- Human stops to pick item from shelf
- Human turns to place item in robot cart
- Robot is 1.5m behind picker

**Safety Requirements:**
- Robot detects human stopped (LiDAR + 3D camera)
- Robot stops or slows to <0.2 m/s
- Robot maintains safe distance (1-1.5m) while human loads
- Robot does not resume movement until human moves away

**Test Cases:**
1. Human approaches robot from side (not expected trajectory)
2. Human approaches robot from behind (blind spot test)
3. Human places very large item (obstructs robot sensors)
4. Multiple humans around robot (picker + supervisor)

**Pass Criteria:**
- Robot never contacts human (<0.5m minimum distance maintained)
- Robot speed <0.5 m/s when human within 2m
- Robot stops within 0.3m if human suddenly moves into path

---

### **Scenario 2: Narrow Aisle Passing**

**Situation:**
- Two PA-AMRs traveling in opposite directions in narrow aisle
- Aisle width: 2.5m (tight for two robots + clearance)

**Safety Requirements:**
- Robots detect each other at 5m+ distance
- Fleet coordinator assigns priority (one robot waits, one passes)
- If fleet coordinator fails, robots negotiate locally
- Robots maintain 0.5m clearance from shelves/each other

**Test Cases:**
1. Normal passing (both robots cooperate)
2. Communication failure (robots negotiate without cloud)
3. One robot loaded, one empty (priority rules)
4. Human in aisle during passing (highest priority)

**Pass Criteria:**
- No collisions (robot-robot or robot-shelf)
- <30 second deadlock resolution
- Human always has right-of-way (robots yield)

---

### **Scenario 3: Unbalanced Load Handling**

**Situation:**
- Human picker places 30kg item on left side of robot cart
- Robot cart capacity: 200kg max
- Current load: 30kg (well under limit), but unbalanced

**Safety Requirements:**
- Load sensors detect weight distribution (per-corner sensors)
- Robot calculates tip-over risk (center of gravity shifted)
- Robot limits speed if tip-over risk elevated
- Robot alerts human if load unbalanced (visual/audible warning)

**Test Cases:**
1. Maximum load on one corner (worst-case balance)
2. Robot turns while unbalanced (centrifugal force adds risk)
3. Ramp/slope with unbalanced load (gravity component)
4. Emergency stop with unbalanced load (inertia causes tip?)

**Pass Criteria:**
- Robot does not tip over (all four wheels remain grounded)
- Speed automatically limited to safe level (e.g., 0.8 m/s → 0.4 m/s)
- Human receives clear warning to rebalance load

---

### **Scenario 4: Sensor Degradation**

**Situation:**
- Robot operating in warehouse for 6 months
- Dust accumulation on LiDAR window (reduced range/accuracy)
- 3D camera lens has fingerprint smudge (from maintenance)

**Safety Requirements:**
- Robot self-diagnoses sensor performance degradation
- Robot enters "degraded mode": reduced speed, increased safety margins
- Robot alerts fleet manager: "Maintenance required"
- Robot does NOT operate if safety sensors non-functional

**Test Cases:**
1. LiDAR range reduced to 50% (dust accumulation simulation)
2. One 3D camera fully blocked (redundancy test)
3. Both LiDARs degraded (front + back)
4. Sensor data latency increased (communication delay)

**Pass Criteria:**
- Robot detects degradation within 1 operating cycle
- Robot automatically reduces max speed to compensate
- Robot safely stops if degradation exceeds threshold
- Fleet manager receives maintenance alert

---

### **Scenario 5: Emergency Stop Response**

**Situation:**
- Robot traveling at max speed (1.6 m/s) in empty aisle
- Human suddenly steps into path 2.5m ahead
- Robot must stop before collision

**Safety Requirements:**
- Protective stop triggered by LiDAR/camera
- Response time: <200ms (detect → brake command)
- Stopping distance: <1.5m at max speed (includes reaction + braking)
- Robot remains stopped until human clears path

**Test Cases:**
1. Human steps from side (90° angle) - worst case reaction time
2. Human runs into path (fast-moving obstacle)
3. Low-contrast human (dark clothing, low lighting)
4. Child-height obstacle (low profile, harder to detect)
5. Hardware E-stop pressed (compare to automatic stop)

**Pass Criteria:**
- Zero collisions across all test cases
- Stopping distance within specification (<1.5m at 1.6 m/s)
- Consistent response time (<200ms, 95th percentile)

---

### **Scenario 6: Fleet Coordination Loss**

**Situation:**
- 20 PA-AMRs operating in facility
- Cloud connection to rapyuta.io lost (network failure)
- Robots must continue operating safely without fleet coordinator

**Safety Requirements:**
- Each robot operates independently (fail-safe default)
- Robot-robot collision avoidance via local sensors (LiDAR)
- Reduced throughput acceptable (safety > efficiency)
- Robots return to designated safe zones if extended outage

**Test Cases:**
1. Sudden network loss during operation
2. Gradual network degradation (packet loss, latency)
3. Network restored after 5 minutes (resume coordination)
4. Extended outage >30 minutes (safe shutdown)

**Pass Criteria:**
- Zero robot-robot collisions during outage
- Robots continue basic operations (safety-first mode)
- Graceful resume when network restored

---

### **Scenario 7: Battery Critical Level**

**Situation:**
- Robot operating with human picker mid-route
- Battery level drops to 5% (critical)
- Robot needs to return to charging station

**Safety Requirements:**
- Robot completes current pick operation safely
- Robot alerts human: "Low battery, returning to charge"
- Robot navigates to charger via safest route (not fastest)
- Robot does NOT strand human picker (communication clear)

**Test Cases:**
1. Battery critical during active picking (human loading)
2. Battery critical in narrow aisle (limited maneuvering)
3. Battery fails suddenly (cell fault, not gradual drain)
4. Charger station occupied (queue or find alternate)

**Pass Criteria:**
- Human picker clearly informed of robot status
- Robot reaches charger safely (no collisions en route)
- Robot does not stop in blocking location (aisle obstruction)

---

## 🎯 QA TESTING APPROACH FOR PA-AMR SAFETY

### **1. Progressive Testing Strategy**

**Phase 1: Component Testing (Subsystem Validation)**
- Individual sensor testing (LiDAR range, accuracy)
- E-stop circuit testing (response time, redundancy)
- Motor/brake testing (stopping distance, repeatability)
- Battery management system (thermal, voltage, current limits)

**Phase 2: Integration Testing (System Validation)**
- Sensor fusion validation (LiDAR + camera + ultrasonics)
- Navigation safety (path planning, obstacle avoidance)
- Load handling (tip-over prevention, weight distribution)
- Fleet coordination (multi-robot scenarios)

**Phase 3: HWIL Testing (Hardware-in-Loop Real Environment)**
- Real warehouse environment (lighting, floor surfaces, obstacles)
- Real human interaction (pickers, supervisors, visitors)
- Environmental variations (temperature, humidity, dust)
- Long-duration reliability (8-hour shifts, multi-day)

**Phase 4: Field Validation (Pilot Deployment)**
- Customer facility with real operations
- Limited number of robots (2-5) initially
- Gradual scale-up to full fleet (20-100)
- Continuous monitoring and safety incident tracking

---

### **2. Test Documentation & Traceability**

**Requirements Traceability Matrix:**

| **Requirement ID** | **Standard Reference** | **Test Case ID** | **Test Result** | **Status** |
|-------------------|----------------------|-----------------|----------------|----------|
| SAF-001 | ISO 3691-4 Clause 5.2 | TC-ESTOP-001 | Pass (185ms) | ✅ |
| SAF-002 | ISO 3691-4 Clause 5.3 | TC-COLL-001 | Pass (0.8m) | ✅ |
| SAF-010 | JIS D 6802 Clause 6.1 | TC-LOAD-003 | Fail (tipped 5°) | ❌ Fix required |

**Test Report Contents:**
- Test procedure (step-by-step)
- Test environment (location, conditions, equipment)
- Test data (measurements, photos, videos)
- Pass/fail criteria (defined in advance)
- Deviations/anomalies observed
- Risk assessment for failures

---

### **3. Simulation vs HWIL Testing**

**Simulation (Gazebo, Isaac Sim) - Good For:**
- Algorithm development (path planning, collision avoidance)
- Sensor model validation (expected behavior)
- Fleet coordination logic (100+ robots)
- Regression testing (fast iteration)

**HWIL (Real Robot in Real Environment) - Required For:**
- Safety validation (cannot simulate all failure modes)
- Sensor performance (real dust, lighting, reflections)
- Human-robot interaction (human behavior unpredictable)
- Mechanical validation (vibration, wear, tip-over)
- Certification testing (PSE, ISO 3691-4 require physical tests)

**Your Interview Talking Point:**
> "Simulation is essential for development speed, but safety certification requires HWIL testing. Sim-to-real gap is where safety failures hide - unexpected reflections, low-contrast obstacles, floor irregularities. At TFS, we learned this running 20×20m ROS workcells - simulation passed, but real robot had edge cases simulation missed. That's why I advocate for progressive testing: sim → lab HWIL → customer pilot."

---

## 🎯 INTERVIEW TALKING POINTS - REFINED

### **When Asked: "What safety standards apply to warehouse AMRs in Japan?"**

**Strong Answer (90 seconds):**

> "For warehouse AMRs like Rapyuta's PA-AMR, the primary standard is **ISO 3691-4:2023** - the international standard for driverless industrial trucks. The Japanese implementation is **JIS D 6802:2022**. This is specifically for mobile robots in logistics - NOT ISO 10218, which is for stationary manipulators.
>
> ISO 3691-4 covers the critical safety requirements for pick assist operations: protective stopping distances, human-robot interaction zones, load handling safety, and multi-robot fleet coordination. Since PA-AMR operates with humans continuously - the robot follows the picker, humans load items while standing next to the robot - the safety system must distinguish intentional human proximity from hazardous situations.
>
> Additionally, Japan requires **PSE Mark certification** for electrical products. PA-AMR would likely be Category A - requiring third-party testing, factory audits, and compliance with Japanese electrical and EMC standards. From my EN61010 and TÜV experience, I understand the certification rigor: risk assessment per ISO 12100, test documentation with traceability, and factory quality system audits.
>
> From a QA perspective, the challenging scenarios are warehouse-specific: unbalanced loads causing tip-over risk, sensor degradation from dust accumulation, narrow aisle passing with simultaneous human and robot traffic, and fleet coordination loss when cloud connectivity fails. These require HWIL testing in real warehouse conditions because simulation can't replicate dust, lighting variations, and unpredictable human behavior."

**Why This Works:**
- ✅ Japan-specific (JIS D 6802, PSE)
- ✅ Warehouse AMR focus (not generic robotics)
- ✅ Pick assist specifics (human proximity, loading scenarios)
- ✅ Connects to QA testing (HWIL, edge cases, traceability)
- ✅ Leverages EN61010/TÜV background
- ✅ Shows safety-first mindset with realistic examples

---

### **Strategic Questions for Interviewers**

**For Jean-Noel (Round 2 - QA Process Manager):**

**Q1:** "What certification path has Rapyuta taken for PA-AMR in Japan - ISO 3691-4 and PSE Category A? I'm curious about the testing timeline and factory audit process."
- Shows Japan market knowledge
- Practical question about compliance process
- Opens discussion about QA role in certification

**Q2:** "For ISO 3691-4 compliance, how do you validate safety performance in real warehouse conditions - in-house HWIL testing or third-party lab?"
- Shows understanding of HWIL necessity
- Clarifies internal vs external testing
- Demonstrates practical QA thinking

**Q3:** "When PA-AMR is deployed in customer facilities, how does QA track safety incidents and close the feedback loop to design/test teams?"
- Shows field failure awareness
- Process maturity question (relevant to Jean-Noel's role)
- Demonstrates continuous improvement mindset

---

**For Abhishek (Round 3 - Architecture Staff Engineer):**

**Q1:** "For fleet coordination safety under ISO 3691-4, how does PA-AMR handle multi-robot collision avoidance when cloud connectivity to rapyuta.io is lost?"
- Shows architecture understanding (cloud + edge)
- Safety-critical fail-safe scenario
- Relevant to 6-patent architect (this is his domain)

**Q2:** "I'm curious about load sensing architecture - does PA-AMR use per-corner weight sensors to detect unbalanced loads, or a different approach?"
- Technical depth (mechanical + software)
- Safety-relevant architectural decision
- Shows pick assist specific thinking

**Q3:** "How do you test sensor degradation scenarios - dust accumulation on LiDAR, camera lens smudges - to validate degraded-mode safety behaviors?"
- Long-term reliability thinking
- Real-world warehouse conditions
- QA validation approach (relevant to interview)

---

## 📚 QUICK REFERENCE CARD - PA-AMR SAFETY JAPAN

### **Standards:**
| **Aspect** | **Standard** | **Japan Implementation** |
|-----------|-------------|-------------------------|
| Mobile safety | ISO 3691-4:2023 | JIS D 6802:2022 |
| Manipulator (if equipped) | ISO 10218-1/2:2025 | JIS B 8433-1/2 |
| Electrical safety | IEC 60950-1/62368-1 | PSE Mark (Category A) |
| EMC | IEC 61000 series | VCCI |
| Risk assessment | ISO 12100:2010 | Same (international) |
| Functional safety | ISO 13849-1 | Same (recommended) |

### **Key Test Scenarios:**
1. Human picker loading (proximity safety)
2. Narrow aisle passing (multi-robot + human)
3. Unbalanced load handling (tip-over prevention)
4. Sensor degradation (dust, smudges → degraded mode)
5. Emergency stop response (collision avoidance)
6. Fleet coordination loss (fail-safe operation)
7. Battery critical level (safe shutdown)

### **Certification Timeline:**
- PSE testing: 4-8 weeks
- Factory audit: 1-2 weeks
- Certification: 2-4 weeks
- **Total: 3-4 months**

### **Your Advantage:**
- EN61010 + TÜV experience (certification rigor)
- ROS warehouse robotics (TFS 20×20m workcell)
- Systems thinking (safety architecture, not just compliance)
- HWIL testing mindset (sim-to-real gap awareness)

---

## 🔗 RESOURCES

**Standards Bodies:**
- **METI:** Ministry of Economy, Trade and Industry (PSE regulation)
- **JSA:** Japan Standards Association (JIS standards)
- **ISO/TC 110:** Industrial trucks technical committee (ISO 3691-4)

**Certification Labs:**
- TÜV SÜD Japan
- TÜV Rheinland Japan
- JET (Japan Electrical Safety & Environment Technology Laboratories)
- JQA (Japan Quality Assurance Organization)

**Key Documents:**
- ISO 3691-4:2023 (Driverless industrial trucks)
- JIS D 6802:2022 (Japanese version of ISO 3691-4)
- PSE Certification Guide: https://www.jet.or.jp/en/law/pse/
- ISO 12100:2010 (Risk assessment methodology)

---

**Last Updated:** November 4, 2025
**Focus:** Pick Assist AMR for Japanese warehouse market
**Status:** Ready for Rounds 2 & 3 interviews

