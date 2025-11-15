# Quick Reference - Round 4 (Peer: Surya Elavazhagan)

**Interview:** 5:30 PM Today
**Interviewer:** Surya Elavazhagan (QA Engineer II)
**Focus:** QA Mindset, Team Fit, Collaboration

**📋 SINGLE SOURCE:** Full text in qa_peer_intro.md & qa_peer_guide.md → This doc = quick bullets only

---

## 🎯 OPENING (45 sec) - BULLET REMINDERS

**See qa_peer_intro.md for full text - practice until natural!**

**Flow:**
1. **Begin with end in mind** → Phase gates 1-2-3-4 (customer→buyoff→system→unit)
2. **Take-home project** → Thinking like QA (intent, happy path, corners, adversarial)
3. **EMPATHY core value** → Customer advocate on team
4. **Hardware experience** → Amazon van, HW-in-loop, actual AMR
5. **Team sport, not gatekeeping** → Learn from you

---

## 🔑 KEY MESSAGES (Quick Bullets)

**1. QA = Empathy for Customer**
- EMPATHY core value = customer advocate
- Warehouse worker relying on robot
- Customer-first mindset drives decisions

**2. Quality as Team Sport**
- Enabler, not gatekeeper
- Make quality easy → developers WANT to test
- TÜV SÜD: frameworks that scale

**3. Complete QA Thinking**
- Requirements/INTENT → Happy path → Corners → THEN adversarial
- Found 3 NEW bugs using this approach

**4. Learn Fast**
- pytest/Playwright: 4 hours → production framework: 16 hours
- Tools change, learning mindset constant

**5. Recent QA Work (Not Theory)**
- movie_db_qa: production-ready, POM, CI/CD
- Doing QA right now

---

## 📚 QUICK STORIES

### Movie_db_qa (production-ready) - LEAD STORY
- 16 hours, pytest + Playwright (never used before)
- Found 5 bugs (3 NEW beyond known 2)
- production-ready framework, production-ready
- **Mindset:** "Thinking adversarially - what breaks unexpectedly?"

### PREACT Waterproof Seal Bug
- Intermittent false positives only in rain
- Field testing found camera housing leak
- **Mindset:** "Field testing finds what simulation misses"

---

## 🎤 QUICK Q&A

**"What does quality mean to you?"**
Safety first → Reliability → Observability → Graceful degradation. Not perfection, honest about what works + continuous improvement.

**"How do you approach testing new features?"**
1. Understand requirements (20%)
2. Risk assessment (10%)
3. Test design - BVA, EP, error cases (30%)
4. Mix automated + exploratory (30%)
5. Document & learn (10%)

**"How do you work with developers?"**
Build relationship → Clear bug reports → Collaborate on fixes → Celebrate wins → Make testing easier. Enabler, not police.

**"Disagreement about quality?"**
PREACT waterproof seal story - team wanted SW fix, I investigated, found HW issue. Data-driven, root cause, offered to help not just block.

**"Find bugs automated tests miss?"**
Exploratory testing: Think adversarially, boundary cases, timing, state combos. Found 3 NEW bugs in movie_db_qa this way.

**"Prioritize when time limited?"**
Risk-based: Priority = Frequency × Severity × Customer Impact. Tier 1 (safety, high-frequency) → Tier 4 (rare edge cases).

**"Learn new tools?"**
4-hour ramp: Hour 1 philosophy, Hour 2 run examples, Hour 3 build simple, Hour 4 apply real. Then 12 hours production-quality.

**"Why transition to QA?"**
Fell in love with customer advocacy. Finding bugs before customers do - different impact. Being the voice for quality.

**"You don't have QA experience!" (IF CHALLENGED - BE READY!):**
**LEAD:** "ESI, SigmaDesign, others - NO formal QA team. **I WAS the quality function.** Owned: FMEA, requirements clarity, unit testing, system-level tests, release phase gates, customer buyoff."
**Examples:** ESI/TÜV SÜD (25-person multi-year factory automation workcell, EN 61010 & NFPA-79), PREACT (field validation), Facebook AR (log analysis w/ AI), take-home (production framework).
**Close:** "For 30 years at ESI, SigmaDesign+, I OWNED quality end-to-end."
**See qa_peer_DEFENSE_systems_to_qa.md for full 90-sec answer**

**"Why should we hire you?"**
Fell in love with detective work. Finding first unexpected bug in movie_db_qa - 'aha!' moment. Intentional choice, not fallback.

---

## ❓ QUESTIONS TO ASK (Pick 3-4)

**MUST ASK (2):**
1. "What does a typical day/week look like for you?"
2. "What's the most challenging bug you've debugged here?"

**SHOULD ASK (2):**
3. "How does QA collaborate with the dev team?"
4. "How do you test PA-AMR fleet behavior?"

**NICE TO ASK (1):**
5. "What QA skills are you currently learning?"

---

## 🎯 TONE & APPROACH

**DO:**
- ✅ Peer-to-peer tone (collaborative, humble)
- ✅ Show respect for his experience
- ✅ Ask about HIS work (learn from him)
- ✅ Share recent QA work (movie_db_qa)
- ✅ Emphasize teammate mindset
- ✅ Show genuine curiosity

**DON'T:**
- ❌ Emphasize "30 years" (sounds condescending)
- ❌ Talk about leading teams (too senior)
- ❌ Lecture or talk down
- ❌ Act like expert (you're new to QA here)
- ❌ Be adversarial or challenging

---

## 🔧 KEY DIFFERENTIATORS

1. **Recent QA Work:** production-ready take-home last week (not theoretical)
2. **QA Mindset:** Found 3 NEW bugs (adversarial thinking)
3. **Learning Agility:** Learned pytest/Playwright in 4 hours
4. **Robotics Domain:** 30 years multi-robot systems
5. **Collaborative:** Paired debugging, enabler mindset

---

## 📊 KEY NUMBERS

### YOUR NUMBERS
- **16 hours** - take-home completion time
- **5 bugs** - found (3 NEW + 2 known)
- **4 hours** - learned pytest + Playwright
- **30 years** - robotics systems experience
- **20×20m** - Facebook AR workcell testing platform

### RAPYUTA NUMBERS:
- **67%** - market share PA-AMR
- **160** - employees
- **$51M** - Series C funding
- **3 locations** - Tokyo, Germany, India

---

## 👤 ABOUT SURYA

**Role:** QA Engineer II at Rapyuta Robotics
**Background:**
- Web Developer Intern at Zoho (2018)
- Anna University graduate
- Self-taught programmer
- Smart India Hackathon 2nd runner-up
- Active in tech community

**What he cares about:**
- QA mindset (not just skills)
- Team fit (good colleague?)
- Collaboration style
- Continuous learning
- Quality advocacy

---

## ⏰ INTERVIEW STRUCTURE

**Expected:**
1. Introductions (5 min) → Use opening
2. QA Philosophy (15 min) → Mindset answers
3. Collaboration (10 min) → Teammate stories
4. Technical QA (15 min) → Test design, debugging
5. Learning & Growth (5 min) → Quick learner
6. Your questions (5-10 min) → Ask 3-4 questions
7. Closing (5 min) → Thank him

---

## 🎬 CLOSING (30 sec)

**See qa_peer_intro.md for full text - practice 3x!**

**Bullets:**
- Thanks Surya
- Excited: QA at Rapyuta, mission, empathy drives quality
- I bring: robotics domain + hardware debugging → complements SW QA
- Looking forward to working together
- Then ask YOUR questions
- Final thanks

---

## ⚠️ REMEMBER

**This is peer evaluation:**
- Will you be a good teammate?
- Do you have QA mindset?
- Can you collaborate without ego?
- Will you fit team culture?

**Keep it:**
- Collaborative (not competitive)
- Humble (learning from him)
- Curious (genuinely interested)
- Professional (peer-to-peer)

---

**GOOD LUCK! YOU'VE GOT THIS!** 🚀

**Last Updated:** November 11, 2025
**Interview:** 5:30 PM (4 hours to prep)
