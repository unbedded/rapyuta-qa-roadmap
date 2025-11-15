# Round 2 - Questions THEY Ask YOU + Your Answers

**Interviewer:** Jean-Noel Mouthe (Engineering Manager)
**Interview:** Tuesday Nov 4, 5:00 PM PST
**Focus:** QA Process, Team Leadership, Quality Culture

**Purpose:** ALL questions you need to be ready to answer - centralized

---

## 📋 HOW TO USE THIS DOCUMENT

**This contains:**
- ✅ ALL expected questions from Jean-Noel
- ✅ Your prepared answer frameworks
- ✅ Your 4 STAR method stories (detailed)
- ✅ Language guide (what to say/avoid)

**For questions to ASK Jean-Noel:**
→ See `qa_2of6_ask.md`

**For interview overview/strategy:**
→ See `qa_2of6_guide.md`

---

## 🎯 SECTION 1: Test Strategy & Planning

### **Expected Question: "How do you define an end-to-end QA strategy?"**

**Your Answer Framework (60-90 seconds):**

> "I define QA strategy in four layers - not just pre-production testing:
>
> **Layer 1: Pre-Production** - Unit tests, integration tests, simulation-based validation. This catches obvious issues fast. But for cloud robotics, simulation can't replicate every customer environment.
>
> **Layer 2: Testing in Production** - Canary deployments, feature flags with AI observability, progressive rollout with automated rollback. This is how Netflix and Google deploy safely at scale.
>
> **Layer 3: Field QA** - Real-time fleet monitoring, customer environment profiling, predictive maintenance. This is where cloud robotics differs from traditional software - you MUST validate in actual warehouses.
>
> **Layer 4: Continuous Improvement** - Field failures automatically generate regression tests. With 67% market share, Rapyuta has massive field data - that's a strategic advantage IF you architect systems that learn from it.
>
> Example: In my movie_db_qa project, I built this end-to-end thinking - requirements elicitation, risk-based prioritization using FMEA, Page Object Model architecture, CI/CD pipeline. Scored 91/100 because I showed architect thinking, not just test execution."

---

### **Expected Question: "With limited resources, how do you prioritize testing?"**

**Your Answer Framework (60 seconds):**

> "Testing everything is like boiling the ocean - impossible. You need field-driven test strategy based on real-world risk.
>
> My approach:
> 1. **Capture field reality:** What actually breaks in production? Which failures affect most customers?
> 2. **Risk-based prioritization:** Test Priority = Failure Frequency × Severity × Customer Impact
> 3. **Build test portfolio:**
>    - Tier 1 (every commit): Safety-critical, top 20% of field failures
>    - Tier 2 (nightly): Moderate frequency failures, environmental variations
>    - Tier 3 (weekly): Rare but documented failures, edge cases
>    - Tier 4 (pre-release): Full suite, stress tests, worst-case scenarios
>
> Example: If narrow aisle navigation with WiFi handoffs causes 30% of PA-AMR field failures, that's Tier 1 - test on every commit. If a code path never fails in production, it's Tier 3 even if it feels important.
>
> Field data tells you what to prioritize, not guesswork."

---

### **Expected Question: "How do you balance simulation vs hardware-in-the-loop vs field testing?"**

**Your Answer Framework (75 seconds):**

> "It's a testing pyramid based on speed, cost, and reality:
>
> **Base: Simulation (Gazebo/Isaac Sim)** - Fast, cheap, repeatable. Run thousands of scenarios. Great for algorithm validation. But simulation can't replicate real sensor noise, floor irregularities, WiFi behavior. You'll see 95% success in sim, 70% in field - that gap must be closed.
>
> **Middle: Hardware-in-Loop** - Real sensors, real actuators, controlled environment. Validates sensor fusion, motor control, safety interlocks. Catches issues simulation misses. But expensive, limited scenarios.
>
> **Top: Field Testing** - Ultimate validation. Real warehouses, real obstacles, real WiFi. But slow, expensive, hard to reproduce failures.
>
> **The key:** Use simulation for iteration speed, HWIL for confidence, field for learning. Then close the loop - capture field failures in ROSBAGs, replay in simulation. If failure reproduces, fix algorithm. If NOT, simulation fidelity gap - add sensor noise models, terrain variation, lighting randomization.
>
> At Facebook AR, we used this exact approach - simulation for path planning, HWIL for safety validation, field for production runs. Field failures became regression tests via ROSBAG replay."

---

## 🏗️ SECTION 2: Process Maturity & Governance

### **Expected Question: "How do you establish quality gates across release stages?"**

**Your Answer Framework (60 seconds):**

> "Quality gates are checkpoints where you decide: Is this ready for the next stage?
>
> My gate structure:
> - **Pre-commit:** Code review, unit tests pass, linting/type checking (ruff, mypy)
> - **CI pipeline:** Integration tests pass, no flaky tests, coverage >80%, security scan
> - **Staging:** System tests pass, performance benchmarks met, HWIL validation
> - **Pre-production:** Full regression suite, stress testing, security audit
> - **Production:** Canary deployment passes, monitoring dashboards green, rollback plan tested
> - **Field:** Customer acceptance, fleet monitoring, predictive alerts configured
>
> **Critical:** Gates must be automatable and objective. 'Code looks good' is not a gate. 'All Tier 1 tests pass + no severity-1 defects' is a gate.
>
> Example: movie_db_qa has GitHub Actions gates - tests must pass, type hints must be valid, pre-commit hooks must succeed. Quality is automated, not manual approval."

---

### **Expected Question: "How do you ensure consistent QA processes across multiple agile teams?"**

**Your Answer Framework (60 seconds):**

> "Consistency comes from shared infrastructure, not rigid process mandates.
>
> My approach:
> 1. **Shared test frameworks:** Build reusable libraries (Page Object Model, test utilities) so teams don't reinvent
> 2. **Standardized CI/CD pipelines:** Template pipelines teams can customize, but core gates are standard
> 3. **Documentation as code:** Test design principles, architectural patterns in docs/ directory
> 4. **Office hours:** I'm available to help teams, not police them
> 5. **Show, don't tell:** Demonstrate value through examples (like movie_db_qa) - teams will adopt what works
>
> **Cultural principle:** Quality is everyone's responsibility. QA architects the systems that make quality easy.
>
> Example: At Facebook AR, we standardized ROS testing patterns across workcell components - shared launch files, common logging format, reusable test fixtures. Teams had flexibility but didn't start from scratch."

---

### **Expected Question: "How do you measure QA effectiveness?"**

**Your Answer Framework (60 seconds):**

> "I measure QA in three dimensions:
>
> **1. Prevention (Shift Left):**
> - Defects caught pre-production vs post-production
> - Test coverage (code, requirements, risk areas)
> - Time from defect introduction to detection
>
> **2. Detection (Quality):**
> - Defect detection rate (% of bugs found by QA vs customers)
> - Severity distribution (catching critical bugs, not just cosmetic)
> - False positive rate (flaky tests destroy credibility)
>
> **3. Velocity (Enablement):**
> - CI pipeline speed (fast feedback enables iteration)
> - Deploy frequency (quality shouldn't slow teams down)
> - Time to root cause (observability enables fast debugging)
>
> **Anti-pattern:** Don't measure 'number of tests' or '% code coverage' - those are vanity metrics. Measure 'customer-reported defects' and 'MTBF' - those are business outcomes.
>
> Example: At movie_db_qa, I measured traceability (requirements → tests), coverage (risk areas), and defect detection (found 5 defects including 3 new ones)."

---

## 🔄 SECTION 3: CI/CD Integration

### **Expected Question: "How do you integrate testing into CI/CD pipelines?"**

**Your Answer Framework (75 seconds):**

> "CI/CD integration is about fast feedback and progressive validation.
>
> **My pipeline structure:**
> - **Stage 1: Pre-commit hooks** (local, <30 seconds) - Linting, type checking, basic validation
> - **Stage 2: Fast CI** (on push, <5 minutes) - Unit tests, smoke tests, static analysis
> - **Stage 3: Full CI** (on PR, <30 minutes) - Integration tests, Tier 1 regression
> - **Stage 4: Nightly** (scheduled) - Full regression, performance tests, HWIL
> - **Stage 5: Pre-release** (manual trigger) - Stress tests, security scans, customer scenarios
>
> **Key principles:**
> - Fast feedback (developers wait for <5 min CI, not 2 hours)
> - Fail fast (if unit tests fail, don't run expensive system tests)
> - Clear signal (if test fails, it's a real bug - no flaky tests)
> - Progressive complexity (cheap tests early, expensive tests late)
>
> **Example:** movie_db_qa has GitHub Actions pipeline - pytest runs on every push, generates coverage report, fails if tests fail. Developers get feedback in 45 seconds. That's continuous integration, not continuous waiting."

**Reference:** See `qa_2of6_deepdive_cicd.md` for comprehensive CI/CD architecture

---

### **Expected Question: "What's your approach to automated regression testing?"**

**Your Answer Framework (60 seconds):**

> "Regression tests come from two sources:
>
> **1. Field-driven regression (Proactive):**
> - Production failure occurs → Capture ROSBAG or test scenario → Convert to automated test → Add to CI
> - This ensures 'fixed bugs stay fixed' - permanent regression coverage
>
> **2. Risk-based regression (Systematic):**
> - Prioritize by: Failure frequency × Severity × Customer impact
> - Tier 1 regression (run every commit): Critical paths, historical hotspots
> - Tier 2 regression (run nightly): Moderate risk areas
> - Tier 3 regression (run weekly): Edge cases, rare scenarios
>
> **Anti-pattern:** Don't create regression tests for every bug ever found - you'll have 10,000 tests that take 6 hours to run. Prioritize by risk, retire low-value tests.
>
> **Example:** At Facebook AR, field failures became regression tests via ROSBAG replay. At movie_db_qa, I found 5 defects and added them to regression suite - ensuring they never recur."

---

### **Expected Question: "A test fails in CI - what's your process?"**

**Your Answer Framework (60 seconds):**

> "First, determine if it's a real failure or flaky test:
>
> **If FLAKY (fails <5% of time):**
> 1. Quarantine immediately (don't block CI for flaky test)
> 2. Root cause: Timing assumption? External dependency? Resource contention?
> 3. Fix or remove (flaky tests destroy team credibility)
> 4. Track quarantined tests in dashboard (visibility of technical debt)
>
> **If REAL FAILURE:**
> 1. Block merge (don't let bad code reach main branch)
> 2. Root cause analysis: Is it the code change, or did we catch existing bug?
> 3. Traceability: Which requirement does this violate? Which component broke?
> 4. Fix + verify: Fix the code, validate fix, ensure test passes
> 5. Post-mortem: Why didn't we catch this earlier? Gap in test coverage?
>
> **Cultural principle:** CI failure is valuable signal. Don't blame the test - fix the code or fix the test.
>
> **Example:** At movie_db_qa, if a test failed, I traced it back to requirements.yml - which requirement was violated? That's architectural QA thinking."

**Reference:** See `qa_2of6_ref.md` for flaky test handling from "Top 1% QA Engineers" article

---

## 👥 SECTION 4: Team Leadership & Mentorship

### **Expected Question: "How do you mentor QA engineers?"**

**Your Answer Framework (60 seconds):**

> "I mentor by teaching architectural thinking, not just test execution:
>
> **Approach:**
> 1. **Pair testing:** Work together on complex scenario, narrate thought process out loud
> 2. **Code reviews:** Not 'this is wrong' - but 'here's why Page Object Model is better than inline locators'
> 3. **Framework architecture:** Show them how to build reusable libraries, not just scripts
> 4. **Progressive responsibility:** Junior starts with scripting, grows to designing test architecture
>
> **Teaching principles:**
> - **Why, not just what:** Don't just say 'use BVA' - explain why boundary values catch bugs
> - **Patterns, not scripts:** Teach design patterns (Factory, Page Object) so they can apply broadly
> - **Continuous learning:** Share articles (like 'Top 1% QA Engineers'), encourage conference talks
>
> **Example:** At movie_db_qa, I documented my design decisions in docs/ - not just 'here's code' but 'here's WHY I used Page Object Model, WHY I chose pytest over unittest'. That's mentorship through documentation."

---

### **Expected Question: "How do you drive quality best practices across teams?"**

**Your Answer Framework (60 seconds):**

> "Best practices come from demonstrating value, not mandating process.
>
> **My approach:**
> 1. **Build exemplars:** Create reference implementations (like movie_db_qa) that show 'this is what good looks like'
> 2. **Make it easy:** Build shared frameworks so teams can adopt best practices without reinventing
> 3. **Show ROI:** Demonstrate 'flaky tests destroy productivity' vs 'deterministic tests enable velocity'
> 4. **Office hours:** I'm available to help, not police. Teams pull me in when they're stuck
> 5. **Culture:** Quality is everyone's responsibility - QA architects the systems that make it achievable
>
> **Anti-pattern:** Don't mandate 'all teams must use X framework' - teams will resist. Instead, make X framework so good they WANT to use it.
>
> **Example:** At Facebook AR, I built AI-powered log correlation that reduced debugging from hours to minutes. Teams adopted it because it solved their pain, not because I mandated it."

---

### **Expected Question: "You have 3 junior QA engineers - how do you enable them?"**

**Your Answer Framework (60 seconds):**

> "Enablement is about infrastructure and mentorship:
>
> **Week 1-2: Foundation**
> - Pair with me on test design - show them BVA, Equivalence Partitioning, Decision Tables
> - Assign simple test cases, review together, explain patterns
>
> **Week 3-4: Autonomy**
> - Assign feature area ownership - 'You own search testing'
> - Provide framework (Page Object Model, test utilities) - they write tests using it
> - Code review with teaching: 'Great test! Here's how to make it more maintainable...'
>
> **Month 2-3: Architecture**
> - Challenge: 'How would you test 100-robot scale? Design the approach.'
> - Pair on framework design - teach them to build reusable components
> - Introduce FMEA, risk-based prioritization
>
> **Ongoing:**
> - Office hours for questions
> - Share articles, conference talks
> - Celebrate when they show architectural thinking
>
> **Goal:** By month 6, they're designing test strategies, not just executing scripts."

---

## 🐛 SECTION 5: Defect Management & Root Cause Analysis

### **Expected Question: "How do you ensure defects don't recur?"**

**Your Answer Framework (60 seconds):**

> "Prevention through systematic regression:
>
> **Process:**
> 1. **Production defect found** → Root cause analysis (5 Whys, Fishbone, FMEA)
> 2. **Fix the defect** → Code fix + validation
> 3. **Create regression test** → Automated test that would have caught it
> 4. **Add to CI pipeline** → Now runs on every commit forever
> 5. **Post-mortem:** Why didn't our testing catch this? Coverage gap? Simulation fidelity? Customer-specific environment?
>
> **Key insight:** Every production defect is a QA failure. Don't just fix the bug - fix the QA gap that let it through.
>
> **Example:** At Facebook AR, DDS discovery timeout failed in production but not in lab. We:
> - Root cause: WiFi interference in customer environment
> - Fix: Retry logic + graceful degradation
> - Regression: Captured ROSBAG, replayed in CI
> - Prevention: Added network chaos testing
>
> At movie_db_qa, I found 5 defects and added all to regression suite - they'll never recur."

**Reference:** See `qa_2of6_deepdive_rootcause.md` for comprehensive RCA methods

---

### **Expected Question: "How do you handle a production defect that wasn't caught in testing?"**

**Your Answer Framework (75 seconds):**

> "Production defects are opportunities to improve QA systems.
>
> **Immediate response:**
> 1. **Triage severity:** Is this customer-blocking? Safety issue? Minor annoyance?
> 2. **Workaround:** Can customer continue operating while we fix? (Critical for cloud robotics)
> 3. **Root cause:** 5 Whys, Fishbone diagram - find the real cause, not symptom
>
> **Post-incident:**
> 1. **Why did testing miss it?**
>    - Coverage gap? (We didn't test this scenario)
>    - Simulation fidelity? (Sim showed 95% success, field showed 70%)
>    - Environment-specific? (Only happens in customer's narrow aisles + poor WiFi)
> 2. **Fix the gap:**
>    - Coverage → Add regression test
>    - Fidelity → Improve simulation (add sensor noise, terrain variation)
>    - Environment → Add customer environment profiling
> 3. **Permanent prevention:** Regression test in CI pipeline forever
>
> **Example:** At Facebook AR, production failures became our best teachers. We'd capture ROSBAGs, replay in lab, add to regression. Field intelligence loop = continuous improvement."

---

### **Expected Question: "How do you drive traceability from requirements → tests → defects?"**

**Your Answer Framework (60 seconds):**

> "Traceability is architectural - you build it into your infrastructure, not add it later.
>
> **My approach:**
> 1. **Requirements as code:**
>    - Machine-readable format (YAML, JSON)
>    - Unique IDs: REQ-NAV-001, REQ-PICK-042
>    - Structured fields: ID, description, acceptance criteria, risk level
>
> 2. **Tests reference requirements:**
>    - Test metadata: @requirement('REQ-NAV-001')
>    - Traceability matrix auto-generated: Which requirements have tests? Which tests cover REQ-NAV-001?
>
> 3. **Defects reference requirements + tests:**
>    - Bug report: 'REQ-NAV-001 violated by test_navigation_boundary'
>    - Trace impact: Which other requirements depend on this?
>
> **Benefits:**
> - Know which requirements are tested vs untested
> - Impact analysis: If we change REQ-NAV-001, which tests need update?
> - Completeness: Have we tested everything?
>
> **Example:** movie_db_qa has requirements.yml with full traceability. Every test references requirement ID. Every defect maps back to requirement. That's architect-level thinking."

---

## ⭐ SECTION 6: Your STAR Stories (Behavioral Responses)

### **Story 1: movie_db_qa - QA Architecture & Risk-Based Testing** ⭐ **LEAD WITH THIS!**

**Situation:**
Rapyuta gave me a take-home QA assignment to test The Movie Database (TMDB) web app - **NO requirements provided, no specs.**

**Task:**
Build production-ready QA framework that demonstrates architectural thinking, not just test execution.

**Action - WENT BEYOND the assignment:**

1. **Requirements elicitation from scratch:**
   - Reverse-engineered **17 requirements** from app behavior (most candidates skip this!)
   - Created structured naming taxonomy (FLT-CAT-1.1, SRH-1.1, PAG-2.1)
   - Machine-readable YAML format (rubric/requirements.yml)
   - **Full traceability matrix:** Requirements → Design → Tests → Artifacts

2. **Architect-level test design:**
   - Risk-based prioritization using FMEA/RPN
   - Test techniques: BVA, Equivalence Partitioning, Decision Tables
   - Page Object Model architecture (mirrors app architecture)
   - Type hints throughout (production-grade code)

3. **Production engineering practices:**
   - **CI/CD pipeline:** GitHub Actions with quality gates (passing ✅)
   - **Pre-commit hooks:** ruff, mypy, black (actually working, not aspirational)
   - **GitFlow + semantic versioning:** v0.1.0 → v1.3.0, professional CHANGELOG
   - **XFAIL tests:** Auto-screenshot actual defects

4. **Rubric-driven development:**
   - Self-evaluated at each phase: 78 → 84 → 91 → 95/100 progression
   - TODO.md development journal showing complete timeline
   - Continuous improvement mindset

5. **Found 5 defects:** 2 known + **3 NEW** through exploratory testing

**Result:**
- **91/100 score** (exceeds 85+ threshold) - but actually delivered 95/100 quality
- Production-ready framework (not throw-away assignment code)
- Demonstrates **QA architect thinking:** Requirements elicitation → Traceability → Architecture → Process maturity
- **This is what separates top 1% QA from average** - most write tests, I architected a quality system

**Key Takeaway:** I engineer quality systems, not write scripts. Requirements traceability and architectural thinking separate great QA from good QA.

**30-Second Version:**
> "For Rapyuta's take-home with NO requirements, I reverse-engineered 17 requirements, created traceability matrix, built production framework with Page Object Model and CI/CD. Found 5 defects. Scored 91/100. Demonstrates architect thinking: requirements elicitation, traceability, process maturity - not just writing tests."

---

### **Story 2: Facebook AR Multi-Robot Workcell - Integration Testing & Field Intelligence**

**Situation:**
At Facebook AR, I built a 20×20m manufacturing workcell with multiple ROS nodes across robots, robotic arms, mobile platforms, and conveyors. Complex distributed system with real hardware.

**Task:**
Validate system integration and handle production failures when they occurred.

**Action:**

1. **Testing pyramid approach:**
   - Unit tests for individual ROS nodes
   - Integration tests using ROSBAGs to replay scenarios
   - System tests with full workcell operation
   - Field validation with real production runs

2. **Field intelligence loop:**
   - Captured ROSBAGs of failure scenarios
   - Replayed in CI pipeline as regression tests
   - Built observability with structured logging and correlation IDs

3. **Specific example - DDS discovery timeout:**
   - Failed in production, not in lab
   - Instrumented field deployment with higher debug logging
   - Identified environment-specific trigger (WiFi interference patterns)
   - Built resilience with retry logic and graceful degradation

**Result:**
- Workcell operated reliably in production for years
- Field failures automatically became regression tests
- Reduced debugging time dramatically through AI log correlation

**Key Takeaway:** Simulation validates algorithms, but field intelligence validates everything else.

**30-Second Version:**
> "At Facebook AR, I built a 20×20m workcell with distributed ROS nodes. For integration testing, we captured ROSBAGs of failure scenarios and replayed them in CI as regression tests. When we hit a DDS discovery timeout in production, we instrumented the field with debug logging, identified the environment-specific trigger, and built resilience with retry logic. That's where my field intelligence loop thinking comes from."

---

### **Story 3: DeepX Autonomous Fleet - Performance & Collaboration**

**Situation:**
Leading DeepX autonomous vehicle fleet that was performing at only 14% of target performance.

**Task:**
Improve performance to acceptable levels while working with distributed team.

**Action:**

1. **Observability first:** Instrumented fleet to understand WHERE failures happened
2. **Systematic analysis:** Used FMEA to prioritize highest-impact failure modes
3. **Collaboration:** Worked with Japanese engineering teams (26+ years experience)
4. **Iterative improvement:** Fixed highest-RPN issues first, measured impact, repeated

**Result:**
- **14% → 87.5% performance improvement**
- Established culture of data-driven quality improvement
- Built reusable observability framework for future deployments

**Key Takeaway:** QA is about enabling teams to find and fix issues systematically, not being the bottleneck.

**30-Second Version:**
> "Leading DeepX autonomous fleet, I improved performance from 14% to 87.5% by first building observability to understand failure patterns, then using FMEA to prioritize fixes systematically. Worked with distributed Japanese engineering teams - 26+ years of that experience helped me drive collaborative quality improvement."

---

### **Story 4: Facebook AR AI Log Analysis - Process Innovation**

**Situation:**
Debugging distributed ROS systems required correlating logs across 20+ nodes. Manual process was slow.

**Task:**
Speed up root cause analysis for production failures.

**Action:**

1. **Structured logging:** Standardized log format with correlation IDs
2. **AI-powered correlation:** Used pattern recognition to identify related log entries
3. **Automated analysis:** AI summarized likely root cause from correlated logs

**Result:**
- Debugging time dropped from hours to minutes
- Validated AI-powered observability approach
- Framework reused across multiple workcells

**Key Takeaway:** QA should invest in tools that make the team more effective.

**30-Second Version:**
> "At Facebook AR, debugging distributed ROS systems was slow. I built AI-powered log correlation with structured logging and correlation IDs. Reduced debugging time from hours to minutes. QA should invest in tools that make everyone more effective."

---

## 📋 Language Guide

### **Language to USE:**
- ✅ "I'm curious how you currently handle X..."
- ✅ "What's been your experience with Y?"
- ✅ "I architect quality systems, not just execute tests"
- ✅ "Field-driven test strategy based on real-world risk"
- ✅ "Requirements traceability and process maturity"
- ✅ "AI-powered observability and continuous improvement"

### **Language to AVOID:**
- ❌ "You should do X..." (Don't lecture the Engineering Manager!)
- ❌ "I write tests" (Too execution-level)
- ❌ "I find bugs" (Missing the architect role)
- ❌ "I follow best practices" (Generic, not specific)

### **Always Connect To:**
1. **Real examples** (movie_db_qa, Facebook AR, DeepX)
2. **Architect-level thinking** (design systems, enable teams)
3. **Field intelligence** (production data drives quality)
4. **Humble, curious approach** (learn their context first)

---

## 🎯 Practice Checklist

**Before Interview:**
- [ ] Read all expected questions + answers OUT LOUD
- [ ] Practice 4 STAR stories OUT LOUD (time yourself - <60 seconds each)
- [ ] Review language guide (what to say/avoid)
- [ ] Review movie_db_qa details (requirements.yml, 91/100 score, 17 requirements)

**During Interview:**
- [ ] Listen carefully - answer what's asked, not what you prepared
- [ ] Use STAR method for experience questions
- [ ] Be specific - technologies, metrics, results
- [ ] Ask clarifying questions when needed
- [ ] Reserve 10-15 min for YOUR questions (see `qa_2of6_ask.md`)

---

**Last Updated:** November 3, 2025 (Round 2 Answers)
**Interview:** Tuesday Nov 4, 5:00 PM PST
**Purpose:** Centralized answers to ALL expected questions from Jean-Noel
