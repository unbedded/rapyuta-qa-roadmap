# Document Structure Analysis & Naming Convention Proposal

**Date:** November 3, 2025
**Purpose:** Audit current documents, identify inconsistencies, propose standardized naming convention

---

## 📊 Current Document Inventory

### **Round 2 (Jean-Noel - QA Process) - 6 Documents**

| File | Size | Purpose | Contains |
|------|------|---------|----------|
| qa_2of6_interview_guide.md | 7.6K | Overview + Mixed | ❌ **MIXED**: Who/Topics + Questions to Ask + Expected Questions |
| qa_2of6_questions.md | 4.5K | Questions to ASK | ✅ Questions YOU ask Jean-Noel |
| qa_2of6_star_stories.md | 7.9K | Questions to ANSWER | ✅ STAR method answers (behavioral) |
| qa_2of6_top1percent_insights.md | 14K | Reference Material | ✅ Article insights (flaky tests, architecture) |
| qa_2of6_cicd.md | 22K | Reference Material | ✅ CI/CD deep dive (GitHub Actions vs Jenkins) |
| qa_2of6_rootcause.md | 24K | Reference Material | ✅ RCA methods (5 Whys, Fishbone, FMEA) |

**Total:** 6 files, 80.0K content

---

### **Round 3 (Abhishek - Architecture) - 6 Documents**

| File | Size | Purpose | Contains |
|------|------|---------|----------|
| qa_3of6_interview_guide.md | 19K | Overview + Mixed | ❌ **MIXED**: Who/Topics + Scenarios + Questions to Ask |
| qa_3of6_questions.md | 15K | Questions to ASK | ✅ Questions YOU ask Abhishek |
| qa_3of6_talkpoints.md | 31K | Questions to ANSWER | ✅ Prepared answers to expected questions |
| qa_3of6_technical_scenarios.md | 25K | Questions to ANSWER | ✅ Scenario-based practice (8 scenarios) |
| qa_3of6_background_reading.md | 16K | Reference Material | ✅ Reading list (digital twins, sim-to-real) |
| qa_3of6_ref_amr.md | 23K | Reference Material | ✅ 40+ curated links (AMR, simulation) |

**Total:** 6 files, 129K content

---

## 🚨 **INCONSISTENCIES IDENTIFIED**

### **Problem 1: Mixed Purpose Documents**
- **qa_2of6_interview_guide.md** contains:
  - ✅ Overview (who is Jean-Noel, topics, strategy)
  - ❌ Questions to ASK Jean-Noel (duplicates qa_2of6_questions.md)
  - ❌ Expected questions I need to answer (should be in separate file)

- **qa_3of6_interview_guide.md** contains:
  - ✅ Overview (who is Abhishek, topics, strategy)
  - ❌ Questions to ASK Abhishek (duplicates qa_3of6_questions.md)
  - ❌ Practice scenarios with answers (duplicates qa_3of6_technical_scenarios.md)

**IMPACT:** Duplication, confusion about which file to reference

---

### **Problem 2: Questions to ANSWER Scattered Across Multiple Files**

**Round 2:** Questions I need to answer are in:
- qa_2of6_interview_guide.md (some expected questions)
- qa_2of6_star_stories.md (STAR method answers)

**Round 3:** Questions I need to answer are in:
- qa_3of6_interview_guide.md (some scenario questions)
- qa_3of6_talkpoints.md (prepared answers)
- qa_3of6_technical_scenarios.md (8 practice scenarios)

**IMPACT:** Hard to find "what questions do I need to be ready to answer?" - it's scattered!

---

### **Problem 3: Inconsistent Naming Convention**

**Round 2:**
- interview_guide (mixed purpose)
- questions (to ask)
- star_stories (to answer - behavioral)
- top1percent_insights (reference)
- cicd (reference)
- rootcause (reference)

**Round 3:**
- interview_guide (mixed purpose)
- questions (to ask)
- talkpoints (to answer - general)
- technical_scenarios (to answer - technical)
- background_reading (reference)
- ref_amr (reference)

**IMPACT:** Inconsistent naming makes it hard to know what's in each file

---

## ✅ **PROPOSED STANDARDIZED NAMING CONVENTION**

### **Core Principle:**
**Separate by PURPOSE, not by content type**

### **Standard Structure for Each Interview Round:**

```
qa_Xof6_guide.md          - Interview overview (WHO, WHAT, WHEN, STRATEGY)
qa_Xof6_ask.md            - Questions YOU ask THEM (centralized)
qa_Xof6_answer.md         - Questions THEY ask YOU + your answers (centralized)
qa_Xof6_ref.md            - Reference materials, background reading, links
```

**Optional (based on interview type):**
```
qa_Xof6_scenarios.md      - Scenario practice (technical interviews)
qa_Xof6_stories.md        - STAR method stories (behavioral interviews)
qa_Xof6_deepdive_TOPIC.md - Deep dive reference (e.g., cicd, rootcause)
```

---

## 📋 **WHAT GOES WHERE**

### **qa_Xof6_guide.md** (Interview Overview)
**Purpose:** High-level roadmap and strategy
**Contents:**
- Who is the interviewer (name, role, background, patents)
- Interview logistics (date, time, duration, platform)
- Key topics to cover (5-7 main topics)
- Interview strategy (tone, approach, what they're evaluating)
- Pre-interview checklist
- Post-interview actions

**DOES NOT CONTAIN:**
- ❌ Detailed questions to ask (goes in _ask.md)
- ❌ Detailed answers (goes in _answer.md)
- ❌ Reference materials (goes in _ref.md)

**SIZE:** Target 10-15K (2-3 pages printed)

---

### **qa_Xof6_ask.md** (Questions YOU Ask THEM)
**Purpose:** Centralized list of questions to ask the interviewer
**Contents:**
- Strategic questions organized by category
- Why to ask each question (demonstrates expertise, gathers info, positions you)
- Priority ranking (⭐⭐⭐ = must ask if time limited)
- Time management strategy (how many questions in 10-15 min)
- Questions to AVOID
- Meta-strategy (how to weave questions into conversation)

**DOES NOT CONTAIN:**
- ❌ Questions they'll ask you (goes in _answer.md)
- ❌ Overview/strategy (goes in _guide.md)

**SIZE:** Target 10-20K (3-5 pages printed)

---

### **qa_Xof6_answer.md** (Questions THEY Ask YOU + Your Answers)
**Purpose:** Centralized prep for ALL questions you need to answer
**Contents:**
- Expected questions organized by category:
  - Opening & Introduction
  - Technical Experience
  - QA Strategy & Approach
  - AI & Technology
  - Role & Vision
  - Collaboration & Culture
  - Difficult Questions
- Prepared answers (60-90 seconds each)
- STAR method stories (if applicable, or reference _stories.md)
- Language guide (what to say/avoid)
- Delivery tips

**MAY INCLUDE:**
- ✅ Scenario-based questions (if simple)
- ✅ Reference to _scenarios.md for complex practice scenarios

**DOES NOT CONTAIN:**
- ❌ Questions to ask them (goes in _ask.md)
- ❌ Overview/strategy (goes in _guide.md)
- ❌ Reference materials (goes in _ref.md)

**SIZE:** Target 30-40K (8-10 pages printed)

---

### **qa_Xof6_ref.md** (Reference Materials)
**Purpose:** Background reading, links, research papers
**Contents:**
- Curated links organized by topic
- Why each link is important
- Key takeaways from each resource
- Reading priority (MUST READ, SHOULD READ, OPTIONAL)
- Quick reference for interview day
- How to cite research in answers

**DOES NOT CONTAIN:**
- ❌ Your answers (goes in _answer.md)
- ❌ Deep dive explanations (goes in _deepdive_TOPIC.md)

**SIZE:** Target 15-25K (4-6 pages printed)

---

### **qa_Xof6_scenarios.md** (Scenario Practice - Optional)
**Purpose:** Complex technical scenarios requiring detailed practice
**Contents:**
- 5-10 detailed scenarios with setup context
- Step-by-step answers (90-120 seconds each)
- Practice checklist (practice OUT LOUD)
- Delivery tips for scenario questions

**WHEN TO USE:**
- Technical/architecture interviews (Round 3, 4)
- NOT needed for process/behavioral interviews (Round 2)

**SIZE:** Target 20-30K (6-8 pages printed)

---

### **qa_Xof6_stories.md** (STAR Method Stories - Optional)
**Purpose:** Behavioral interview stories using STAR method
**Contents:**
- 3-5 STAR stories with:
  - Situation (context)
  - Task (goal)
  - Action (what you did)
  - Result (outcome + metrics)
- 30-second and 60-second versions
- Practice checklist (read out loud 5x)

**WHEN TO USE:**
- Behavioral/process interviews (Round 2)
- NOT needed for pure technical interviews

**SIZE:** Target 8-12K (2-3 pages printed)

---

### **qa_Xof6_deepdive_TOPIC.md** (Deep Dive - Optional)
**Purpose:** Detailed technical reference on specific topic
**Contents:**
- Comprehensive explanation of complex topic
- Examples and code snippets
- Common interview questions on topic
- How to explain to different audiences

**EXAMPLES:**
- qa_2of6_deepdive_cicd.md (CI/CD integration)
- qa_2of6_deepdive_rootcause.md (RCA methods)
- qa_3of6_deepdive_simulation.md (Gazebo vs Isaac Sim)

**SIZE:** Target 15-25K (4-6 pages printed)

---

## 🔄 **PROPOSED REFACTORING**

### **Round 2 (Jean-Noel - QA Process)**

**CURRENT:**
```
qa_2of6_interview_guide.md     (7.6K) - Mixed purpose ❌
qa_2of6_questions.md           (4.5K) - Questions to ask ✅
qa_2of6_star_stories.md        (7.9K) - STAR answers ✅
qa_2of6_top1percent_insights.md (14K) - Reference ✅
qa_2of6_cicd.md                (22K) - Reference ✅
qa_2of6_rootcause.md           (24K) - Reference ✅
```

**PROPOSED:**
```
qa_2of6_guide.md              (NEW - 10K) - Overview/strategy only
qa_2of6_ask.md                (RENAME from questions.md - 10K)
qa_2of6_answer.md             (NEW - 25K) - Consolidate: expected questions + star stories
qa_2of6_ref.md                (NEW - 15K) - Consolidate: top1percent insights + links
qa_2of6_deepdive_cicd.md      (RENAME from cicd.md - 22K)
qa_2of6_deepdive_rootcause.md (RENAME from rootcause.md - 24K)
```

**CHANGES:**
1. **Split** interview_guide.md into:
   - qa_2of6_guide.md (overview only)
   - qa_2of6_answer.md (expected questions section)
2. **Rename** questions.md → ask.md (clearer naming)
3. **Merge** star_stories.md INTO answer.md (centralize all answers)
4. **Merge** top1percent_insights.md INTO ref.md (with other references)
5. **Rename** cicd.md → deepdive_cicd.md (clearer purpose)
6. **Rename** rootcause.md → deepdive_rootcause.md (clearer purpose)

---

### **Round 3 (Abhishek - Architecture)**

**CURRENT:**
```
qa_3of6_interview_guide.md      (19K) - Mixed purpose ❌
qa_3of6_questions.md            (15K) - Questions to ask ✅
qa_3of6_talkpoints.md           (31K) - Answers ✅
qa_3of6_technical_scenarios.md  (25K) - Scenario answers ✅
qa_3of6_background_reading.md   (16K) - Reference ✅
qa_3of6_ref_amr.md              (23K) - Reference ✅
```

**PROPOSED:**
```
qa_3of6_guide.md          (NEW - 12K) - Overview/strategy only
qa_3of6_ask.md            (RENAME from questions.md - 15K)
qa_3of6_answer.md         (MERGE talkpoints + reference scenarios - 35K)
qa_3of6_scenarios.md      (KEEP - 25K) - Detailed scenario practice
qa_3of6_ref.md            (MERGE background_reading + ref_amr - 40K)
```

**CHANGES:**
1. **Split** interview_guide.md into:
   - qa_3of6_guide.md (overview only)
   - qa_3of6_answer.md (expected questions section)
2. **Rename** questions.md → ask.md (consistent with Round 2)
3. **Rename** talkpoints.md → answer.md (clearer naming)
   - Include references to scenarios.md for detailed practice
4. **Keep** technical_scenarios.md → scenarios.md (detailed practice)
5. **Merge** background_reading.md + ref_amr.md → ref.md (single reference file)

---

## 🎯 **FINAL STANDARDIZED STRUCTURE**

### **Every Interview Round Should Have:**

**REQUIRED:**
```
qa_Xof6_guide.md    - WHO, WHAT, WHEN, STRATEGY (10-15K)
qa_Xof6_ask.md      - Questions YOU ask THEM (10-20K)
qa_Xof6_answer.md   - Questions THEY ask YOU + answers (30-40K)
qa_Xof6_ref.md      - Reference materials, links (15-40K)
```

**OPTIONAL (based on interview type):**
```
qa_Xof6_scenarios.md         - Detailed scenario practice (technical interviews)
qa_Xof6_deepdive_TOPIC.md    - Deep dive on specific topic
```

---

## 📁 **QUICK REFERENCE - "Where Do I Find...?"**

### **"What questions will they ask me?"**
→ **qa_Xof6_answer.md** (ALL expected questions + your answers)

### **"What questions should I ask them?"**
→ **qa_Xof6_ask.md** (ALL questions to ask + strategy)

### **"What's the interview overview/strategy?"**
→ **qa_Xof6_guide.md** (who, what, when, how to approach)

### **"Where are the background reading materials?"**
→ **qa_Xof6_ref.md** (ALL links, research papers, articles)

### **"Where do I practice technical scenarios?"**
→ **qa_Xof6_scenarios.md** (detailed practice scenarios)
→ **qa_Xof6_answer.md** (references scenarios for relevant questions)

### **"Where's the deep dive on CI/CD?"**
→ **qa_Xof6_deepdive_cicd.md** (comprehensive reference)

---

## ✅ **BENEFITS OF STANDARDIZED STRUCTURE**

1. **Clarity:** Know exactly where to find information
2. **Consistency:** Same structure across all interview rounds
3. **No Duplication:** Each file has single, clear purpose
4. **Easy to Use:** Quick reference during prep
5. **Scalable:** Easy to add Rounds 4, 5, 6 with same structure
6. **Print-Friendly:** Each file ~10-40K (2-10 pages)

---

## 🚀 **IMPLEMENTATION PLAN**

### **Phase 1: Refactor Round 2**
1. Create new qa_2of6_guide.md (extract from interview_guide)
2. Rename qa_2of6_questions.md → qa_2of6_ask.md
3. Create qa_2of6_answer.md (merge interview_guide + star_stories)
4. Create qa_2of6_ref.md (merge top1percent_insights + links)
5. Rename cicd.md → deepdive_cicd.md
6. Rename rootcause.md → deepdive_rootcause.md
7. Update Makefile
8. Generate new PDFs

### **Phase 2: Refactor Round 3**
1. Create new qa_3of6_guide.md (extract from interview_guide)
2. Rename qa_3of6_questions.md → qa_3of6_ask.md
3. Rename qa_3of6_talkpoints.md → qa_3of6_answer.md
4. Keep qa_3of6_scenarios.md (already good)
5. Merge background_reading + ref_amr → qa_3of6_ref.md
6. Update Makefile
7. Generate new PDFs

### **Phase 3: Apply to Future Rounds**
Use standardized structure for Rounds 4, 5, 6 from the start.

---

## 📊 **BEFORE vs AFTER**

### **BEFORE (Confusing):**
```
Round 2:
- interview_guide (mixed)    ← "Where are questions to ask?" Unclear!
- questions (to ask)         ← Duplicates interview_guide
- star_stories (answers)     ← "Where are OTHER answers?" Missing!
- top1percent, cicd, rootcause ← Scattered references

Round 3:
- interview_guide (mixed)    ← "Where are questions to ask?" Unclear!
- questions (to ask)         ← Duplicates interview_guide
- talkpoints (answers)       ← "Are there OTHER answers?" Maybe in scenarios?
- technical_scenarios (answers) ← Wait, more answers here too?
- background_reading, ref_amr ← Two reference files, which to use?
```

### **AFTER (Clear):**
```
Round 2:
✅ guide.md    → Overview/strategy
✅ ask.md      → Questions I ask THEM (centralized)
✅ answer.md   → Questions THEY ask ME (centralized - includes STAR stories)
✅ ref.md      → All references (top1percent + links)
✅ deepdive_cicd.md → Deep dive reference
✅ deepdive_rootcause.md → Deep dive reference

Round 3:
✅ guide.md    → Overview/strategy
✅ ask.md      → Questions I ask THEM (centralized)
✅ answer.md   → Questions THEY ask ME (centralized - references scenarios.md)
✅ scenarios.md → Detailed scenario practice
✅ ref.md      → All references (background reading + AMR links)
```

**RESULT:** Clear, consistent, no duplication!

---

## 🎯 **USER QUESTION ANSWERED:**

### **"Which document holds the questions I need to be able to answer?"**
**ANSWER:** **qa_Xof6_answer.md** (after refactoring)

**CURRENT STATE:**
- Round 2: Scattered across interview_guide + star_stories
- Round 3: Scattered across interview_guide + talkpoints + scenarios

**AFTER REFACTORING:**
- **qa_Xof6_answer.md** = ALL questions you need to answer, centralized
- References qa_Xof6_scenarios.md for detailed practice scenarios

---

## 💡 **RECOMMENDATION:**

**Should we refactor now or after interviews?**

**OPTION A: After Interviews Complete**
- ✅ Don't disrupt current prep (interviews Tuesday)
- ✅ Apply learnings from all interviews
- ❌ Current confusion continues

**OPTION B: Quick Refactor NOW (1 hour)**
- ✅ Clarity for remaining prep
- ✅ Consistent structure going forward
- ❌ Risk of disruption (but small risk)

**MY RECOMMENDATION:** **OPTION B** - Quick refactor NOW
- Round 2 & 3 are Tuesday (tomorrow) - you have time tonight
- Refactoring will HELP prep, not hurt it
- Establishes clean structure for Rounds 4-6

**TIME ESTIMATE:**
- Phase 1 (Round 2 refactor): 30 min
- Phase 2 (Round 3 refactor): 30 min
- Total: 1 hour

---

**Last Updated:** November 3, 2025
**Status:** Analysis complete, awaiting user decision on refactoring
