## 3. Technical Skills Deep Dive (20-25 min)

### **Testing Frameworks**

**Expected: "Tell me about your testing framework experience"**

"I have extensive experience with multiple testing frameworks:

**GTest (C++):** My primary C++ testing framework. I use it for all C++ projects with TDD approach. Features I use regularly: test fixtures, EXPECT vs ASSERT assertions, parameterized tests, test suites, XML reporting for CI integration, and CMake/CTest integration.

**pytest (Python):** Recent but comprehensive experience through the take-home project. I used fixtures for setup/teardown, parametrized testing, markers (xfail for known bugs, skip for deferred tests), pytest-html for reporting, pytest-cov for coverage. I also implemented Page Object Model pattern for maintainability.

### **Testing Methodologies**

**Expected: "What testing methodologies are you familiar with?"**

"I'm experienced with multiple testing methodologies:

**Black-box testing:** Input/output validation without code knowledge. I use equivalence partitioning and boundary value analysis for test case design.

**White-box testing:** CODE COVERAGE - Code structure and path testing. I focus on code coverage (line, branch, path) and ensure edge cases are tested.

**Regression testing:** Critical for robotics! Every change requires validation that existing functionality still works.

**Test-Driven Development (TDD):** This is my preferred approach - write tests first, then implementation. It forces better API design and gives immediate feedback.

In the take-home project, I applied formal test design techniques: Boundary Value Analysis for pagination limits, Equivalence Partitioning for filter categories, and Decision Tables for combined filter scenarios. I also did risk-based prioritization - focusing on Critical/High priority features only."

### **Agile/SCRUM**

**Expected: "Describe your Agile experience"**

"I've worked in Agile/SCRUM environments with bi-weekly sprint cycles. I'm familiar with the full sprint structure: sprint planning where we break down epics into stories, daily standups for coordination, sprint reviews to demo completed work, and retrospectives to improve process.

For planning, I've used Confluence to create stories, track tasks, and manage the sprint backlog. Test automation was always part of our Definition of Done - we didn't consider a story complete unless tests were written and passing.

I understand how QA needs to work in Agile: early involvement in sprint planning to understand test scope, continuous testing throughout the sprint rather than at the end, and quick feedback loops to catch issues early."

### **ROS Testing**

**Expected: "How would you test ROS-based systems?"**

"I have hands-on ROS testing experience from building robotics systems:

**Unit testing:** Test individual ROS nodes in isolation using rostest framework. Mock subscribers/publishers to test node behavior.

**Integration testing:** Test multi-node interactions. Validate message passing, service calls, action servers.

**Bag file testing:** Record rosbag files of known scenarios, play them back for reproducible tests. Critical for debugging intermittent issues.

**Simulation testing:** Use Gazebo for initial testing before physical hardware. Faster iteration, safer for edge cases.

**Hardware-in-the-Loop:** My Facebook AR workcell is an example - automated regression testing for SLAM devices in a controlled physical environment.

For Rapyuta's cloud robotics platform, I'd also focus on cloud-robot communication testing: latency, packet loss, reconnection handling, and distributed coordination."

### **API Testing**

**Expected: "Tell me about API testing experience"**

"I have experience testing APIs at multiple levels:

In the take-home project, I used Playwright's network interception to validate browser API calls - ensuring correct endpoints were called with proper parameters.

In past work, I've developed custom IDLs that auto-generated APIs, then tested them systematically. I've also integrated gRPC with bidirectional streaming and tested those communication patterns.

For API testing, I focus on:
- Request/response validation (correct data formats, status codes)
- Error handling (invalid inputs, timeouts, auth failures)
- Performance (response times under load)
- Contract testing (ensure API matches specification)

For Rapyuta's rapyuta.io platform, I'd be interested in how you test cloud-robot API interactions, especially handling network variability and partial failures."

---
