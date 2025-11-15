# QA ENGINEER II - ONE PAGE CHEAT SHEET

**TONIGHT: 7:30 PM PDT (Oct 31 @ 11:30 AM JST) - Ayush Gaud + Revathi Prabhakara - 1 hour**

---

## ⏱️ INTERVIEW AGENDA (60 min total)

1. **Introduction/Context** (5-10 min) - Your opening, "tell us about yourself"
2. **Background/Experience** (10-15 min) - "Tell me about your QA experience", STAR stories
3. **Technical Deep Dive** (20-25 min) - Frameworks, methodologies, Agile, ROS, APIs
4. **Scenario Questions** (10-15 min) - Test robot picking, debug failures, prioritize coverage
5. **Analytical Thinking** (5-10 min) - Problem-solving approach, quality vs speed
6. **Logistics/Q&A** (5 min) - Start date, time zones, motivation, YOUR questions

---

## 🎯 OPENING (30-45 sec) - **LEAD WITH THREE MILE ISLAND!**

- **DIRTY-DANGEROUS:** I started my career at Carnegie Mellon building robots for Three Mile Island cleanup - dirty and dangerous radioactive containment chamber work.
- **CAREER:** That mission has driven my career for 20+ years: designing automation and using robotics to do demanding, dull, and dangerous work.
- **EMPATHY:** When I see my systems in factories - often overseas - and talk with operators, I get to see the full impact. That's empathy in action. Quality engineering IS empathy - understanding user needs, anticipating failures, advocating for reliability.
- **TDD:** I love TDD, use GTest for all C++ projects. I'm excited about quality engineering at Rapyuta where my mission and skills align with your values.

**Why this works:** THREE MILE ISLAND (instantly memorable!) → mission driven career (20+ years) → factory visits = see the impact → empathy in action → skills → alignment.

---

## 📊 CRITICAL NUMBERS TO MEMORIZE

- **238/238** - Test coverage achieved (100%)
- **26+ years** - Japanese collaboration
- **20+ years** - Robotics experience
- **$30M+** - Sales generated at ESI
- **9 patents** - Filed (6 issued)
- **28 years** - ESI career progression (entry → Technical Lead)
- **25 engineers** - Team size managed for TÜV
- **87.5%** - DeepX performance improvement (8→15fps)
- **8-meter** - VRU detection range
- **95%+** - PreAct detection accuracy
- **$50k+** - Vendor contracts negotiated

---

## ⭐ 7 STAR STORIES (Title Only - Details in qa_1of2_2.background.html)

1. **Movie_db_qa** (LEAD!) - pytest+Playwright+POM, BVA/EP/Decision Tables, built CI/CD (exceeded requirements!)
2. **TDD with GTest** - "I LOVE TDD!" - GTest w/ XML reporting, 238/238 coverage, pioneered AI-assisted TDD before ClaudeCode
3. **ESI V-model Career** - 28yrs entry→Technical Lead, $30M+ sales, 9 patents, TÜV cert, Masters while working
4. **HWIL Testing** - 20×20m ROS workcell, 6-DOF/OTTO-100/LQR/OptiTrack, SLAM regression
5. **PreAct Program** - POC→6-vehicle fleet, 8m VRU/95%+ accuracy, TRB 2024 published, $50k+ contracts
6. **Factory Visits & Empathy** (PROOF!) - Traveled overseas, talked with operators - "Highlight of my career"
7. **Japanese Collab** - 26+ years, learning language, Tokyo/India team fit

---

## 🔧 CORE COMPETENCIES (Buzzwords)

**Frameworks:** GTest (C++), pytest (Python), CTest, Playwright, rostest
**Methodologies:** TDD, BVA, EP, Decision Tables, BDD, V-model, FMEA
**Agile:** Bi-weekly sprints, Confluence, Definition of Done
**Robotics:** ROS/ROS2, HWIL, Gazebo, rosbag, SLAM
**Tools:** GitHub Actions, CMake, Page Object Model, pytest-cov

---

## 📖 QUICK GLOSSARY (Testing Methodologies)

- **BVA** = Boundary Value Analysis (test edges: min, max, min-1, max+1)
- **EP** = Equivalence Partitioning (group inputs, test one from each group)
- **Decision Tables** = Test combinations of conditions
- **TDD** = Test-Driven Development (write tests FIRST, then code)
- **BDD** = Behavior-Driven Development (Given/When/Then format, Gherkin)
- **FMEA** = Failure Mode Effects Analysis (systematic risk analysis)
- **HWIL** = Hardware-In-the-Loop (testing with real hardware)
- **POM** = Page Object Model (design pattern for test automation)

### When to Use Each Methodology:

| **Method** | **When to Use** | **Pros** | **Best For** |
|------------|----------------|----------|--------------|
| **BVA** | Numeric ranges, limits, thresholds | Catches off-by-one errors, most bugs at boundaries | Pagination, date ranges, capacity limits |
| **EP** | Large input domains, categorical data | Reduces test cases while maintaining coverage | Dropdown menus, status values, user roles |
| **Decision Tables** | Multiple conditions interact | Ensures all combinations tested systematically | Complex business rules, filter combinations |
| **TDD** | New feature development | Better design, confidence to refactor, living docs | All new code! Forces you to think about interface first |
| **BDD** | User-facing features, stakeholder communication | Non-technical people can read tests | User stories, acceptance criteria, end-to-end flows |
| **FMEA** | Safety-critical systems, high-risk features | Systematic risk identification, prioritization | Robotics, automotive, medical devices, functional safety |
| **HWIL** | Robotics, embedded systems, real-world integration | Tests real hardware interactions, not just simulation | Robot control systems, sensor integration, physical testing |

### Example: Movie_db_qa Project

- Used **BVA** for pagination (test page 0, 1, last, beyond last)
- Used **EP** for genres (test one from each category vs testing all genres)
- Used **Decision Tables** for filter combinations (genre + year + rating together)
- Would use **BDD** if collaborating with non-technical product manager
- Would use **HWIL** if testing actual robot interacting with warehouse items

---

## 💬 KEY TALKING POINTS

**"Why QA now?"**
→ NOT transitioning TO QA - been doing it all along. Changing my FOCUS from multi-hat systems engineer to dedicated QA.

**"Why Rapyuta?"**
→ (1) Mission: automate demanding/dirty/dangerous work
→ (2) Tech: rapyuta.io cloud robotics
→ (3) Values: **EMPATHY** genuinely inspires me - reminds me of Google's "user-first" philosophy (How Google Works). It's not just "happy customers" - it's **HOW** we make customers happy. QA IS empathy!

**"Why Japan?"**
→ 26+ years Japanese collaboration, learning language, respect engineering culture

**"When start?"**
→ Available October 2025

---

## 🎭 4 SCENARIO FRAMEWORKS (Details in qa_1of2_4.scenarios.html)

1. **Test robot picking system** → Clarify requirements → Unit/Integration/System/Acceptance → Functional/Performance/Safety/Reliability → Automate regression, manual exploratory
2. **Intermittent failures** → Reproduce (rosbag) → Isolate variables → Systematic debug → Root cause → Prevention (regression test)
3. **Prioritize test coverage** → Risk-based (safety FIRST) → Testing pyramid (many unit, few system) → Happy path + critical errors first
4. **Manual vs automated** → Automate: regression, unit, simulation → Manual: exploratory, usability, final validation → Hybrid: sim bulk + hardware critical

---

## ❓ MY QUESTIONS FOR THEM (Pick 3-5)

1. What does rapyuta.io testing infrastructure look like? Mix of simulation vs physical?
2. How does QA team collaborate across Tokyo and India? Handoffs? On-call?
3. Biggest QA challenges for cloud robotics? Testing distributed coordination?
4. Success in first 6 months? What skills/contributions make biggest impact?

---

## 🚨🚨🚨 DON'T FORGET - OTHER JOB OFFER! 🚨🚨🚨

**SAY THIS AT VERY END (after your questions):**

"I want to be transparent - **I have another job offer I need to respond to soon**. However, **Rapyuta is my strong preference** because of your empathy value and cloud robotics challenges. **Could you share your timeline?** Ideally **I'd like to conclude by next week if possible**."

**TIMING:** After YOUR questions, before they wrap up
**TONE:** Transparent, professional, shows genuine interest in Rapyuta

---

## 🎯 THEMES TO HAMMER

✅ **TDD practitioner** - "I love TDD!"
✅ **Movie_db_qa** - 91/100 concrete proof
✅ **QA throughout career** - Not transitioning
✅ **Systems thinking** - Understand what breaks
✅ **Hardware experience** - Real robots, not just software
✅ **Japanese collaboration** - 26+ years
✅ **Empathy** - Core value alignment

---

## 🚨 AVOID

❌ Defensive about "not being QA Engineer"
❌ Overcomplicating answers
❌ Forgetting Japanese experience
❌ Arrogance about systems knowledge
❌ Skipping clarifying questions in scenarios

---

**YOU'VE GOT THIS!** 🚀
