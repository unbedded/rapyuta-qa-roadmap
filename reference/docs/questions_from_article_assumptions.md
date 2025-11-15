# Questions to Ask in Rounds 2 & 3 - Validate Article Assumptions

**Purpose:** The article makes assumptions about PA-AMR architecture and QA challenges. Before sharing it, ASK QUESTIONS to understand their reality.

**Strategy:** These questions validate assumptions AND demonstrate QA mindset (curious, humble, learning).

---

## 🎯 CRITICAL QUESTION #1: Simulation vs Real-World Testing

**THE core QA challenge - they WILL test you on this.**

### The Problem
> "How do you system test a ROS2 robot when you can only simulate? Lab is controlled, production is chaos. Simulation catches algorithm bugs, but not WiFi handoffs, sunlight blinding LiDAR, or battery behavior at -20°C."

### Questions to Ask

**Q1: Testing Pyramid for PA-AMR**
> "I'm curious about your testing strategy for PA-AMR. What does your testing pyramid look like? Unit tests for ROS2 nodes, integration tests for multi-robot coordination, system tests... where's the line between simulation and physical testing?"

**Why ask:** Understand their ACTUAL approach before proposing yours

---

**Q2: Simulation Fidelity**
> "How do you handle the simulation-to-reality gap? I've seen projects where robots work perfectly in Gazebo but fail in the warehouse. What's been your experience with sim-to-real transfer?"

**Why ask:** Shows you understand the core challenge without being prescriptive

---

**Q3: Customer Environment Diversity**
> "With 100+ customer warehouses, each has unique WiFi topology, lighting, obstacles. How do you validate PA-AMR works across that diversity? Do you profile customer environments before deployment, or discover issues reactively?"

**Why ask:** Validates article assumption about "100 unique warehouses"

---

**Q4: Field Failure Feedback Loop**
> "When a robot fails at a customer site - say Robot 7 at Warehouse #47 gets stuck near the loading dock at 3 PM every day - what's the process? How does that failure feed back into regression testing?"

**Why ask:** Validates "Field Intelligence Loop" concept - do they already have this?

---

**Q5: Hardware-in-the-Loop Testing**
> "For a cloud robotics platform, you have the robot, the cloud, and the communication layer. How do you test the integration? Do you have HWIL setups, or mostly simulation with mocked cloud services?"

**Why ask:** Understand their ACTUAL testing infrastructure

---

## 📊 Category 2: Observability & Monitoring

**Article assumes they need AI-powered observability. But do they already have it?**

### Questions to Ask

**Q6: Current Observability Stack**
> "What does your observability stack look like for PA-AMR fleets? With 20 ROS2 nodes per robot, how do you correlate logs when something goes wrong? Are you using ELK, Datadog, something custom?"

**Why ask:** They might already have sophisticated observability!

---

**Q7: Distributed Debugging**
> "When you have a multi-robot coordination issue - say 3 robots deadlock near the elevator - how do you debug that? Do you have distributed tracing, or is it manual log correlation?"

**Why ask:** Validates "140,000 data points" problem - is this real for them?

---

**Q8: Field Telemetry Access**
> "For robots deployed at customer sites - how transparent are customers with telemetry data? Can you access real-time logs remotely, or do you rely on customers reporting issues first?"

**Why ask:** CRITICAL - if customers block telemetry, the whole "field intelligence" thesis breaks

---

**Q9: Proactive vs Reactive Monitoring**
> "Do you have proactive monitoring that catches issues before customers see them? Or is most debugging reactive - customer reports issue, engineering investigates?"

**Why ask:** Validates RPN Detection score assumption (are they at 9 or already at 2?)

---

## 🏗️ Category 3: Architecture & Scale

**Article makes assumptions about PA-AMR architecture. Validate before lecturing Abhishek!**

### Questions to Ask

**Q10: ROS2 Communication Architecture**
> "I'm curious about the cloud-robot communication. PA-AMR runs ROS2 locally, rapyuta.io uses ROS1, and I saw WebSocket on port 9010. Are you sending serialized ROS messages over WebSocket, or is it an application-level API? How do you handle the ROS1↔ROS2 bridge?"

**Why ask:** Shows technical depth, validates architecture assumptions

---

**Q11: Fleet Scale Reality**
> "What's the largest PA-AMR fleet currently deployed? Have you hit any scalability bottlenecks - like too many WebSocket connections, or DDS discovery issues at scale?"

**Why ask:** Validates "100 robots" assumption - is this real or future?

---

**Q12: Deployment Strategy**
> "How do you deploy updates to a fleet of 50 robots at a customer site? Blue/green deployments? Canary rollouts? Feature flags? Or big-bang deployments with maintenance windows?"

**Why ask:** Validates "Testing in Production" assumption

---

**Q13: MTBF Reality Check**
> "I read industry research suggesting AMR field MTBF is 6-20 hours, far lower than lab predictions. What's your experience? Is field reliability close to lab predictions, or have you seen that gap?"

**Why ask:** Validates core thesis - is this their reality or not?

---

## 🔧 Category 4: QA Process & Organization

**Understand their QA maturity before proposing solutions**

### Questions to Ask

**Q14: QA Team Structure**
> "How is the QA function organized? Are QA engineers embedded with product teams, or is there a central QA team? How does QA collaborate across Tokyo and India?"

**Why ask:** Understand organizational reality

---

**Q15: Test Automation Coverage**
> "What percentage of your testing is automated vs manual? For PA-AMR specifically, where do you lean more manual - like physical robot validation?"

**Why ask:** Understand current state before proposing AI-powered automation

---

**Q16: Regression Test Evolution**
> "How do regression tests evolve? Is it manual - engineer writes test case after each bug? Or is there automation around test generation?"

**Why ask:** Validates "Field Intelligence Loop" concept - do they need it?

---

**Q17: Risk-Based Testing**
> "With finite QA resources, how do you prioritize what to test? Is there a formal risk assessment process, or more ad-hoc prioritization?"

**Why ask:** Validates RPN/FMEA methodology - do they use this?

---

## 🧪 Category 5: The Core Testing Challenge (THEY WILL ASK YOU)

**These aren't questions for THEM - these are questions THEY'LL ask YOU to test QA mindset**

### Expected Questions from Them

**Q: "How would you test PA-AMR fleet coordination?"**

**Your answer framework (demonstrate QA thinking):**

1. **Understand requirements first:**
   - "What's the critical functionality? Task assignment, collision avoidance, load balancing?"
   - "What's the failure criteria? Deadlock? Task timeout? Coordination latency?"

2. **Testing pyramid approach:**
   - **Unit tests:** Individual ROS2 nodes (path planner, coordinator, task manager)
   - **Integration tests:** 2-robot coordination in simulation (Gazebo/custom sim)
   - **System tests:** 5-robot fleet in staging warehouse (physical testbed)
   - **Acceptance tests:** Pilot deployment at friendly customer site

3. **Address the simulation gap:**
   - "Simulation validates algorithms, but not field conditions"
   - "Physical testbed validates hardware, but can't replicate 100 warehouses"
   - **Solution:** "Testing in Production with safety rails"
     - Canary deployment (1 robot first)
     - Feature flags (enable coordination gradually)
     - Observability to detect issues early
     - Automated rollback if coordination degrades

4. **Chaos engineering for coordination:**
   - Inject failures: "What if Robot 3 loses WiFi during coordination?"
   - Test edge cases: "What if 5 robots converge on same goal?"
   - Validate timeout handling, retry logic, degraded operation

5. **Field validation:**
   - "Ultimately, you can't test 100 customer environments in lab"
   - "Need observability to detect coordination issues in production"
   - "Field failures feed back to regression tests"

**Key mindset:** Don't claim you can test everything in lab. Show you understand the tradeoffs.

---

**Q: "We found a bug in production that wasn't caught in testing. How do you prevent that?"**

**Your answer framework:**

1. **Accept reality:**
   - "You can't catch every bug pre-production. That's why observability and field intelligence matter."

2. **Post-mortem process:**
   - "First, understand why testing missed it. Was it lack of coverage? Simulation fidelity gap? Customer-specific environment?"

3. **Systematic response:**
   - **Immediate:** Add regression test for this specific failure
   - **Strategic:** Identify pattern - is this a class of failures we're missing?
   - **Architectural:** Do we need better observability to catch this class earlier?

4. **Example:**
   - "If Robot 7 fails at 3 PM due to sunlight blinding LiDAR at west-facing dock..."
   - "Immediate: Add test for high ambient light interference"
   - "Pattern: Do we test time-of-day lighting variations?"
   - "Architecture: Should we monitor LiDAR confidence scores in production?"

**Key mindset:** You're not defensive. You learn from production failures.

---

**Q: "How do you balance speed vs quality? Engineering wants to ship fast."**

**Your answer framework:**

1. **False dichotomy:**
   - "It's not speed OR quality. Good architecture enables speed AND quality."

2. **Risk-based prioritization:**
   - "Not all features have same risk. Safety-critical path requires more testing."
   - "Use FMEA/RPN to quantify risk and prioritize testing effort."

3. **Shift left + shift right:**
   - **Shift left:** Fast feedback (unit tests in CI, <5 minutes)
   - **Shift right:** Production validation (feature flags, observability)

4. **Example:**
   - "New task scheduling algorithm? High unit test coverage, simulation validation, then canary deployment to 5% of fleet. If coordination metrics remain stable, gradually roll out."
   - "UI color change? Lower risk, less testing needed."

**Key mindset:** You're an enabler, not a blocker. Risk-based thinking.

---

**Q: "Simulation shows 95% success rate, but field is 70%. What do you do?"**

**Your answer framework:**

1. **This is expected:**
   - "Simulation has perfect WiFi, perfect lighting, perfect battery. Reality doesn't."

2. **Diagnose the gap:**
   - "Instrument the field: What's causing the 25% failure gap?"
   - "Correlate failures: Is it WiFi? Battery? Perception? Coordination?"

3. **Categorize failures:**
   - **Field-fixable:** Software update, parameter tuning, operational process
   - **Simulation-fixable:** Improve sim fidelity (add WiFi model, lighting variation)
   - **Architectural:** Needs hardware change or system redesign

4. **Example from experience:**
   - "At TFS, we had this exact scenario. Added field instrumentation, discovered WiFi signal strength correlation. Updated robots to monitor signal and retry on degraded connection. Field success improved to 85%."

**Key mindset:** You expect sim-to-real gap. You have process to close it.

---

## 📋 Strategy for Using These Questions

### In Round 2 (Jean-Noel, Engineering Manager):
**Focus on:** Process, collaboration, field feedback loops
- Ask: Q4 (field failure feedback), Q14 (team structure), Q15 (automation coverage), Q17 (risk-based testing)

### In Round 3 (Abhishek, PA-AMR Architect):
**Focus on:** Technical depth, architecture, simulation vs real-world
- Ask: Q1 (testing pyramid), Q2 (sim fidelity), Q10 (ROS architecture), Q11 (scale), Q13 (MTBF reality)

### Meta-Strategy:
**For every question you ask, LISTEN.** Their answers will tell you:
- What problems are real vs theoretical
- What solutions they already have
- Where the gaps are (where you can add value)
- How to rewrite the article to be relevant

**After Rounds 2 & 3:**
- Rewrite article based on what you learned
- NOW it's informed by their reality
- NOW it's humble ("I learned X from our conversation...")
- NOW it demonstrates you LISTEN

---

## ✅ Key Takeaways

1. **Don't send article before Rounds 2 & 3** - use it as YOUR prep material
2. **Ask these questions to understand THEIR reality**
3. **They WILL test your QA mindset on sim-vs-real challenge** - framework provided above
4. **After Rounds 2 & 3, rewrite article** - informed, humble, relevant
5. **Send revised article for Rounds 4-5** - shows you learn and adapt

**This is the QA mindset:** Curious, humble, learning, adapting. Not prescriptive.

---

**Last Updated:** November 2, 2025
**Purpose:** Question framework for Rounds 2 & 3
**Status:** Ready for interview prep
