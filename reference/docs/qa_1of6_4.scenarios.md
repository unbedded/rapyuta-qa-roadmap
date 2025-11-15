## 4. Scenario-Based QA Questions (10-15 min)

### **Scenario 1: "How would you test a robot picking system?"**

**Your Framework (2-3 min):**

"Great question! Let me think through this systematically.

**First, I'd clarify requirements:** What objects are we picking? What's the environment? What are the success criteria for pick accuracy, cycle time, and safety?

**Then I'd break down testing phases:**

**Unit testing:** Individual components in isolation - gripper functionality, vision system object detection, motion planning path generation.

**Integration testing:** Component interactions - does the vision system correctly trigger the gripper? Does motion planning account for gripper constraints?

**System testing:** End-to-end pick operations in controlled environment with known objects and positions.

**Acceptance testing:** Real-world scenarios with variability - different object orientations, lighting conditions, partially occluded objects.

**I'd test multiple dimensions:**
- Functional: Does it pick correctly?
- Performance: What's the cycle time? Can we meet throughput requirements?
- Safety: Emergency stop behavior, collision avoidance, force limits
- Reliability: Long-term operation without degradation
- Edge cases: Unusual objects, failures modes (gripper jam, vision occlusion)

**For automation strategy:**
- Automate regression tests in simulation - fast feedback
- Automate unit and integration tests - run continuously in CI
- Manual exploratory testing for new scenarios
- HWIL testing before deploying to physical robots

From my experience building the Facebook AR workcell, repeatability is crucial for hardware testing - you need controlled environments and precise positioning to get reliable results."

### **Scenario 2: "Robot fails intermittently - how do you debug?"**

**Your Framework (2-3 min):**

"Intermittent failures are challenging but I have a systematic approach:

**1. Reproduce the issue:**
- Identify patterns: Does it fail at specific times? Under certain conditions?
- Collect data: Logs, sensor data, system state
- Use ROS bag files to record failure scenarios for playback

**2. Isolate variables:**
- Is it hardware or software? (Swap components if possible)
- Environmental factors? (Temperature, lighting, obstacles)
- Communication issues? (Network latency, packet loss, CAN bus errors)
- Timing/race conditions? (Multi-threaded interactions)

**3. Systematic debugging:**
- Add instrumentation and detailed logging
- Test individual components in isolation
- Use monitoring tools (top, htop, rqt_graph for ROS systems)
- Review recent changes in version control

**4. Root cause analysis:**
- Form hypothesis, test it, iterate
- Document findings as you go
- Once identified, implement fix and validation test

**5. Prevention:**
- Add regression test to prevent recurrence
- Improve monitoring/alerting
- Update documentation for future reference

I have a real example: DeepX fleet degraded to 8fps intermittently. Through systematic ROS2 profiling, I identified a bottleneck in the node graph. After optimization and thorough testing, we achieved 87.5% improvement and deployed to 6 vehicles."

### **Scenario 3: "How do you prioritize test coverage for a new feature?"**

**Your Framework (2 min):**

"Test prioritization is critical when time is limited. I use risk-based approach:

**1. Risk assessment:**
- Safety-critical functionality tests FIRST - no compromise
- User-facing features next - high visibility
- Complex logic that's prone to bugs
- Frequently used code paths

**2. Testing pyramid:**
- Many unit tests (fast, isolated, cheap to run)
- Fewer integration tests (slower, more setup)
- Few system tests (expensive, slow, but high value)

**3. Coverage strategy:**
- Start with happy path and critical error cases
- Add edge cases based on risk
- Balance coverage vs time constraints

**4. Practical constraints:**
- Timeline pressure
- Resource availability (test hardware, people)
- Technical debt (is code testable?)

Real example: At PreAct, we were testing autonomous emergency braking. Safety testing got 100% priority - we validated every scenario extensively before even considering performance optimization tests."

### **Scenario 4: "Balance manual vs automated testing for robotics?"**

**Your Framework (2 min):**

"Robotics requires a hybrid approach because physics matters:

**Automate:**
- Regression tests (run with every code change)
- Unit tests (fast feedback, run continuously)
- API tests (stable interfaces)
- Simulation tests (safe, repeatable, fast iteration)

**Keep manual:**
- Exploratory testing (learning system behavior)
- Usability testing (human factors, operator experience)
- Initial feature testing (understanding requirements)
- Final physical robot validation (the real world is messy!)

**Hybrid approach:**
- Use simulation for bulk testing (thousands of scenarios)
- Validate critical scenarios on real hardware
- Automate what's repeatable, manually test what's novel

**ROI consideration:**
- Automate tests that run more than 5 times
- Don't automate one-off tests
- Consider maintenance cost of automation

My Facebook AR workcell demonstrates this: automated regression tests in controlled environment, but we still did manual exploratory testing when adding new SLAM devices. PreAct did simulation testing at scale, but final validation was manual at Mcity test track."

---
