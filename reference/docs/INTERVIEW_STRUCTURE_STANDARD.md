# Interview Document Structure Standard

**Purpose:** Standardized documentation for each interview round  
**Created:** November 5, 2025  
**Status:** Template ready for Rounds 4, 5, 6

---

## 📋 Standard Structure Per Round

Each interview round should have these **5 core documents:**

### 1. **qa_[N]of6_intro.md** - Tailored Introduction
**Purpose:** Customized opening and framing for this specific interviewer

**Contents:**
- Who is the interviewer? (role, focus, what they care about)
- Tailored introduction (60-second opening)
- Framing adjustments for this audience
- Language adjustments (what to emphasize/de-emphasize)
- Key messages to deliver
- Potential concerns to address
- Stories to have ready (specific to this interviewer)

**Size:** ~10-15K

---

### 2. **qa_[N]of6_guide.md** - Complete Interview Guide
**Purpose:** Comprehensive Q&A preparation and strategy

**Contents:**
- How to use this guide
- Expected question types
- Prepared answers (60-90 seconds each)
- Your differentiators for this audience
- Role-specific questions and answers
- Closing strategy
- References to other documents

**Size:** ~10-15K

---

### 3. **qa_[N]of6_ask.md** - Questions to Ask Interviewer
**Purpose:** Smart, insightful questions for this specific person

**Contents:**
- Question selection strategy (by interviewer type)
- Strategic questions
- Technical questions (if appropriate)
- Culture/team questions
- Role expectation questions
- Questions to AVOID
- Recommended question set (3-4 picks)
- Closing question (always ask)

**Size:** ~8-10K

---

### 4. **qa_[N]of6_ref.md** - Quick Reference
**Purpose:** Fast-access cheat sheet for final prep

**Contents:**
- Key messages (30-second versions)
- Experience highlights (bullet points)
- Language to USE / AVOID
- Quick facts (about you, about company, your match)
- Questions to ask (summary)
- Potential concerns - quick responses
- Answer structure reminder
- Opening & closing (quick versions)

**Size:** ~5-8K

---

### 5. **qa_[N]of6_retrospect.md** - Post-Interview Debrief (AFTER interview)
**Purpose:** Capture what happened, lessons learned, improvements

**Contents:**
- Interview summary (date, interviewer, outcome)
- What went well
- What didn't go well
- Key learnings
- Self-assessment against job description
- Tactical improvements for future rounds
- Strategy adjustments
- Perspective check

**Size:** ~15-20K
**Created:** AFTER the interview, not before

---

## 📂 Example: Round 2 Structure

**Round 2:** Jean-Noel CHAPELLE (Engineering Manager)

```
docs/
  qa_2of6_intro.md       (12K) - Manager-focused introduction
  qa_2of6_guide.md       (12K) - Leadership Q&A, strategy, collaboration
  qa_2of6_ask.md         (9K)  - Questions for manager
  qa_2of6_ref.md         (6K)  - Quick reference, manager language
  
artifacts/
  qa_2of6_intro.pdf      (53K)
  qa_2of6_guide.pdf      (52K)
  qa_2of6_ask.pdf        (49K)
  qa_2of6_ref.pdf        (47K)
```

**After interview:**
```
docs/
  qa_2of6_retrospect.md  (Created post-interview)
```

---

## 📂 Example: Round 3 Structure

**Round 3:** Abhishek Sharma (Staff Engineer, PA-AMR Architect)

```
docs/
  qa_3of6_intro.md       (Embedded in guide) - Technical architect focus
  qa_3of6_guide.md       (54K) - Combined Q&A + talking points
  qa_3of6_questions_all.md (12K) - All questions (consolidated from 3 docs)
  qa_3of6_ref.md         (38K) - Quick reference facts
  qa_3of6_retrospect.md  (20K) - Post-interview debrief

Plus deep-dive references:
  qa_3of6_scenarios.md   (25K) - Practice scenarios
  qa_3of6_sim-real.md    (51K) - Simulation testing deep-dive
  qa_3of6_network.md     (15K) - Network testing deep-dive
  qa_3of6_api-web.md     (26K) - API/Web testing deep-dive
  qa_3of6_logistics.md   (16K) - Fleet logistics deep-dive
```

---

## 🎯 How to Prep for New Round

### When Rounds 4-6 Get Scheduled:

**1. Create the 4 core documents** (use Round 2 as template):

```bash
# Copy template structure
cp docs/qa_2of6_intro.md docs/qa_4of6_intro.md
cp docs/qa_2of6_guide.md docs/qa_4of6_guide.md
cp docs/qa_2of6_ask.md docs/qa_4of6_ask.md
cp docs/qa_2of6_ref.md docs/qa_4of6_ref.md

# Customize for new interviewer
# Update: interviewer name, role, focus areas
# Adjust: language for their level (engineer vs manager vs director)
# Tailor: introduction for what they care about
```

**2. Adjust content based on interviewer type:**

**If Engineer/IC:**
- Technical depth (tools, debugging, implementation)
- Hands-on experience stories
- Specific technologies (ROS2, network tools, etc.)
- Less strategy, more tactical

**If Manager:**
- Leadership and mentoring
- Strategy and process
- Collaboration and culture
- Less technical, more organizational

**If Director/VP:**
- Vision and roadmap
- Business strategy
- Organizational impact
- Strategic value of quality

**If Product Manager:**
- Requirements and acceptance criteria
- Customer impact
- Feature prioritization
- Agile collaboration

---

## 📊 Document Relationships

```
BEFORE INTERVIEW:
  intro.md ──┐
             ├──> guide.md (references both)
  ref.md ────┘
             
  ask.md (independent - questions to ask)

DURING INTERVIEW:
  ref.md (quick glance for reminders)
  ask.md (select 3-4 questions)

AFTER INTERVIEW:
  retrospect.md (debrief, lessons, improvements)
```

---

## ✅ Checklist: Prepping New Round

**Step 1: Research Interviewer (30 min)**
- [ ] LinkedIn profile - role, background, expertise
- [ ] Internal context - what do they work on?
- [ ] Interview focus - technical? strategy? culture?
- [ ] What they care about - pain points, priorities

**Step 2: Create Documents (2 hours)**
- [ ] Copy template from Round 2 or Round 3
- [ ] Customize intro.md - tailored opening
- [ ] Customize guide.md - Q&A for their focus
- [ ] Customize ask.md - questions for their role
- [ ] Customize ref.md - quick reference

**Step 3: Generate PDFs (5 min)**
```bash
make artifacts/qa_4of6_intro.pdf
make artifacts/qa_4of6_guide.pdf
make artifacts/qa_4of6_ask.pdf
make artifacts/qa_4of6_ref.pdf
```

**Step 4: Practice (1 hour)**
- [ ] Read intro out loud (memorize opening)
- [ ] Practice Q&A answers (60-90 seconds each)
- [ ] Select questions to ask (3-4 from ask.md)
- [ ] Review ref.md (quick reminders)

**Step 5: Day Before Interview**
- [ ] Final PDF review (30 min)
- [ ] Print ref.md (physical backup)
- [ ] Select final 3-4 questions
- [ ] Practice opening one more time

**Step 6: After Interview**
- [ ] Create retrospect.md (within 24 hours)
- [ ] Document what went well / didn't
- [ ] Extract lessons for next rounds
- [ ] Update framing based on learnings

---

## 🎯 Key Principles

### 1. **One Interviewer = One Custom Intro**
Don't use generic introduction. Tailor for what THEY care about:
- Manager: Leadership, strategy, collaboration
- Engineer: Technical depth, hands-on experience
- Director: Vision, business impact, strategic value

### 2. **Language Matches Audience**
- **Manager:** "I led team...", "I designed strategy...", "I enabled engineers..."
- **Engineer:** "I debugged using...", "I optimized...", "I implemented..."
- **Director:** "Strategic advantage", "business impact", "organizational scale"

### 3. **Questions Match Role**
- **Manager:** Process, team dynamics, collaboration
- **Engineer:** Architecture, tools, technical challenges
- **Director:** Vision, roadmap, business strategy
- **Product:** Requirements, customer impact, prioritization

### 4. **Reference is Cheat Sheet**
ref.md should be:
- Quick glance (30 seconds to scan)
- Bullet points (no paragraphs)
- Key messages (30-second versions)
- Printable (for interview day backup)

### 5. **Retrospective is Critical**
ALWAYS create retrospect.md after interview:
- What worked (do more)
- What didn't (fix for next time)
- Specific learnings (tactical improvements)
- Perspective check (how did you actually do?)

---

## 📁 File Organization

```
QaEngIIRobo/
├── docs/
│   ├── qa_1of6_* (Round 1 - if completed)
│   ├── qa_2of6_{intro,guide,ask,ref,retrospect}.md
│   ├── qa_3of6_{intro,guide,ask,ref,retrospect,scenarios,network,etc}.md
│   ├── qa_4of6_{intro,guide,ask,ref}.md (when scheduled)
│   ├── qa_5of6_{intro,guide,ask,ref}.md (when scheduled)
│   ├── qa_6of6_{intro,guide,ask,ref}.md (when scheduled)
│   └── _obsolete/ (old/consolidated files)
│
├── artifacts/ (PDFs generated from docs/)
│   ├── qa_2of6_*.pdf
│   ├── qa_3of6_*.pdf
│   └── qa_4of6_*.pdf (when scheduled)
│
└── Makefile (auto-converts all docs/*.md → artifacts/*.pdf)
```

---

## 🚀 Quick Start for New Round

**When Round 4 is scheduled:**

```bash
# 1. Copy template
cp docs/qa_2of6_intro.md docs/qa_4of6_intro.md
cp docs/qa_2of6_guide.md docs/qa_4of6_guide.md
cp docs/qa_2of6_ask.md docs/qa_4of6_ask.md
cp docs/qa_2of6_ref.md docs/qa_4of6_ref.md

# 2. Edit files (replace "Jean-Noel" with new interviewer name, etc.)
# Use search-replace or manual editing

# 3. Generate PDFs
make artifacts/qa_4of6_intro.pdf
make artifacts/qa_4of6_guide.pdf
make artifacts/qa_4of6_ask.pdf
make artifacts/qa_4of6_ref.pdf

# Or all at once:
make all
```

**Then:** Customize content for new interviewer's focus.

---

## 📚 Additional Documents (Optional)

Beyond the 5 core documents, you may add:

**Deep-Dive References:**
- `qa_[N]_scenarios.md` - Practice scenarios for this round
- `qa_[N]_[topic].md` - Deep-dive on specific topic (network, API, etc.)

**Supporting Materials:**
- `qa_[N]_answer.md` - Extended answers (if guide gets too long)
- `qa_[N]_stories.md` - STAR method stories prepared

**Only create these if:**
- Core 4 documents are complete
- You have time
- Topic is critical for this specific interviewer

**Don't over-prepare** - focus on the 4 core documents first.

---

## ✅ Success Criteria

**You know prep is complete when:**
- [ ] Can deliver opening from memory (60 seconds)
- [ ] Have 3-4 questions selected for interviewer
- [ ] Can answer common questions smoothly (60-90 seconds)
- [ ] Ref.md fits on 2-3 printed pages
- [ ] All PDFs generated and reviewed

**You're over-preparing if:**
- [ ] Creating documents you won't actually use
- [ ] Memorizing word-for-word (too rigid)
- [ ] Spending more time prepping than interviewing
- [ ] Analysis paralysis (perfectionism)

**Balance:** Prepare frameworks, not scripts. Know your stories, don't memorize monologues.

---

**Last Updated:** November 5, 2025  
**Status:** Template established, ready for Rounds 4-6  
**Next Action:** Wait for scheduling, then replicate structure
