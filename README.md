# Rapyuta Robotics - QA Architecture Presentation

**Presentation for CEO + Leadership Panel Interview**

---

## Project Overview

**Target Date:** Thursday, Japan time (Nov 14/15, 2025)
**Duration:** 90 minutes (60 min presentation + 30 min Q&A)
**Topic:** "AI-Engineered QA Architecture" - Digital Twin, Stochastic Testing, AI Transformation
**Status:** See [TODO.md](TODO.md) for current phase and tasks

**Purpose:** Present vision for AI-powered QA architecture for Rapyuta's PA-AMR (Picking Assistant - Autonomous Mobile Robot) platform.

---

## Quick Start

```bash
# Edit slide outline
vim source/PRESENTATION_OUTLINE.md

# Build presentation (HTML + PDF)
make marp

# Present
firefox artifacts/presentation.html  # Press F11 for fullscreen
```

---

## Directory Structure

```
.
├── source/                           # PRESENTATION CONTENT
│   ├── PRESENTATION_OUTLINE.md       # 30-slide detailed blueprint (EDIT THIS FIRST)
│   ├── presentation.md               # MARP slides (generated from outline)
│   ├── images/                       # SVG diagrams for slides
│   └── image_md/                     # SVG source descriptions (.md → .svg via /svg-gen)
│
├── artifacts/                        # GENERATED OUTPUT (don't edit directly)
│   ├── presentation.html             # HTML slides (regenerate with 'make marp')
│   ├── presentation.pdf              # PDF export
│   └── *.pdf                         # Other generated PDFs (docs, references)
│
├── reference/                        # SOURCE MATERIALS (gitignored, 100MB)
│   ├── articles/                     # AI QA transformation articles
│   │   └── aiqa/                     # - AI_QA_Imperative_ARTICLE.md
│   │                                 # - AI_Digital_Twin_Vision_Stochastic_Learning.md
│   │                                 # - Google_To_Rapyuta_AI_QA_Transformation.md
│   │                                 # - Beyond_the_Lab (PA-AMR field testing article)
│   │
│   ├── docs/                         # QA methodology and interview prep
│   │   ├── qa_ai_architecture_maturity.md         # 4-Phase AI QA roadmap (CORE)
│   │   ├── qa_gap-analysis.md                     # Skills gaps + bridge strategies
│   │   ├── qa_methods.md                          # QA testing methodologies
│   │   ├── qa_*_ref.md                            # Interview quick references
│   │   ├── closed-loop-qa-system.png              # Digital Twin system diagram
│   │   └── INTERVIEW_STRUCTURE_STANDARD.md        # Interview prep template
│   │
│   ├── rapyuta-reference/            # Company research, job descriptions
│   │   ├── QaArchRobo.md             # Full job description
│   │   ├── Overview.md               # Company background
│   │   └── articles/                 # Rapyuta news, AMR safety standards
│   │
│   └── src/                          # Code examples (moved from obsidian_sbb)
│
├── scripts/                          # Build utilities (matplotlib charts, etc.)
├── _obsolete/                        # Archived files (don't use)
├── src/                              # Code artifacts (diff-drive simulation)
│
├── TODO.md                           # PROJECT STATUS (single source of truth)
├── CLAUDE.md                         # AI assistant workflow rules
├── README_WORKFLOW.md                # MARP framework workflow guide
├── Makefile                          # Build automation (make marp, make clean, make help)
└── .gitignore                        # Ignores reference/ (100MB), artifacts/
```

---

## Key Files to Know

### Working Files (Edit These)

1. **`source/PRESENTATION_OUTLINE.md`** - 30-slide detailed blueprint with speaker notes, timing, visuals
   - Start here before building MARP slides
   - Contains all narrative, talking points, transitions

2. **`TODO.md`** - Single source of truth for project status
   - Current phase, completed tasks, blockers
   - **ALWAYS read this first** when starting work

3. **`source/presentation.md`** - MARP slides (Markdown → HTML)
   - Generated from outline
   - Run `make marp` after editing

### Reference Files (Read These)

4. **`CLAUDE.md`** - AI assistant workflow rules
   - Task-driven development, phase gates, TODO.md discipline
   - Read before every AI session

5. **`README_WORKFLOW.md`** - MARP framework usage guide
   - How to build slides, create diagrams, use Makefile
   - Generic template instructions

6. **`reference/docs/qa_ai_architecture_maturity.md`** - Core technical content
   - 4-Phase AI QA transformation roadmap
   - Foundation for presentation strategy

7. **`reference/docs/qa_gap-analysis.md`** - Skills assessment
   - Strengths (80-85% match), partial matches, real gaps
   - Bridge strategies for addressing concerns

### Generated Files (Don't Edit Directly)

8. **`artifacts/presentation.html`** - HTML slides (regenerate with `make marp`)
9. **`artifacts/presentation.pdf`** - PDF export

---

## Workflow

### 1. Check Status
```bash
cat TODO.md  # What phase? What's next?
```

### 2. Edit Content
```bash
# Option A: Edit outline (recommended first step)
vim source/PRESENTATION_OUTLINE.md

# Option B: Edit slides directly
vim source/presentation.md
```

### 3. Build & Verify
```bash
make marp                           # Generate HTML + PDF
firefox artifacts/presentation.html # View in browser (F11 = fullscreen)
```

### 4. Create Diagrams (if needed)
```bash
# Generate SVG from text description
/svg-gen "Stochastic testing comparison table. 3 columns: Traditional, Random, Stochastic.
Rows: Scenarios, Coverage, Bugs Found. Blue headers, alternating row colors."

# Output: source/images/stochastic-comparison.svg
```

### 5. Practice & Iterate
```bash
# Practice with timer (60 min target)
# Note: Each slide ~2 minutes average
# Refine based on timing
```

---

## Presentation Structure (30 Slides)

**Opening Context (7 slides, 10 min):**
1. Thank You
2. Title Slide
3. Who I Am & What This Is About (cultural navigation)
4. Agenda
5. Thank You for Your Approach (acknowledge flexibility)
6. Who I Am - Multidisciplinary Background (transparency)
7. Systems Engineering → QA Foundation (5 advantages)

**Part 1: The Learning Journey (5 slides, 15 min):**
8. Learning 1 - Systems Fail at Interfaces (PREACT waterproof seal)
9. Learning 2 - Production is Real Test (Facebook AR)
10. Learning 3 - Distributed Systems Need Different QA (multi-robot)
11. Learning 4 - Quality Scales Through Architecture (TÜV SÜD)
12. Learning 5 - AI Changes Everything (95% fail statistic)

**Part 2: Why Bugs Escape (9 slides, 25 min):**
13. Section Break - The Problem
14. Root Cause (probabilistic vs deterministic)
15. Obvious Solution Doesn't Work (random guessing)
16. Solution - Stochastic Digital Twin
17. How Twin Learns (Kalman filtering)
18. Monte Carlo Validation (comparison table)
19. Implementation Roadmap (timeline)
20. Closed-Loop Architecture (diagram)
21. Take-Home Demo Proof (movie_db_qa)

**Part 3: AI Transformation (5 slides, 15 min):**
22. Section Break - Transformation Challenge
23. Electricity Analogy (point vs system solutions)
24. AI Parallel Today (95% vs 5%)
25. COTS Tool Challenge (which to choose?)
26. What I Bring & Need to Learn

**Part 4: Why Rapyuta (4 slides, 5 min):**
27. Why Rapyuta (mission, culture, commitment)
28. Success Metrics (6-12 month timeline)
29. Final Thought (internet → AI transformation)
30. Questions & Q&A

**Backup Slides (not presented unless asked):**
- Detailed Kalman filtering example
- Alternative approaches considered
- Cultural transformation strategy
- Competitive landscape
- ROS2 technical stack integration

---

## Development Status

See [TODO.md](TODO.md) for complete status.

**Current Phase:** v0.1.0 - Initial Setup & Outline (in progress)

**Completed:**
- ✅ Created reference/ directory with 100MB source materials
- ✅ Copied articles/, docs/, rapyuta-reference/ from obsidian_sbb
- ✅ Added reference/ to .gitignore
- ✅ Created comprehensive 30-slide PRESENTATION_OUTLINE.md
- ✅ Enhanced Slide 7 with "I WAS the quality function" + 5 SE advantages
- ✅ Deleted redundant defense document

**Waiting:**
- ⏳ Revathi's feedback on panel composition (sent Nov 12 10:41 PM)
- ⏳ User review of PRESENTATION_OUTLINE.md

**Next:**
- Build MARP slides from outline (v1.0.0)
- Create visual assets (diagrams, tables, timelines)
- Practice runs (3x) with timing

---

## Key Themes

### 1. Digital Twin & Stochastic Testing
- Traditional QA: 1 scenario × 1000 times (deterministic)
- Stochastic QA: 1000 different scenarios × 1 time each (probabilistic)
- Digital Twin learns from field data using Kalman filtering
- Closed-loop: Field → Twin → Tests → Requirements → Dev → Field

### 2. AI Transformation Stages
- **Phase 1:** Manual testing + basic automation (most companies here)
- **Phase 2:** AI-assisted testing (dynamic logging, log correlation)
- **Phase 3:** AI-automated testing (field-driven test generation)
- **Phase 4:** AI-architected systems (self-healing, predictive)

### 3. Systems Engineering → QA Advantage
- 30 years owning quality end-to-end at companies without formal QA teams
- 5 advantages: Systems Thinking, Consensus Building, Real-World Constraints, Root Cause Analysis, V-Model Certification
- For PA-AMR (HW + ROS2 + cloud + warehouse) - need BOTH software QA AND systems validation

### 4. Cultural Positioning
- Humble, collaborative, suggestive (not prescriptive)
- 26 years Japanese team experience - cultural awareness
- Transparency about gaps (ROS2, modern C++, traditional QA path)
- "Huge decision for both of us" - mutual honesty needed

---

## Makefile Commands

```bash
make marp        # Build presentation (HTML + PDF) - PRIMARY COMMAND
make all         # Build presentation + all reference PDFs
make clean       # Remove generated files
make rebuild     # Clean + build
make help        # Show all commands (including image generation)
```

---

## References

**External Tools:**
- Marp: https://marp.app/
- MARP Template: https://github.com/unbedded/marp-presentation-framework
- Claude Code: https://claude.ai/claude-code

**Internal Documentation:**
- `CLAUDE.md` - AI workflow rules
- `README_WORKFLOW.md` - MARP framework guide
- `TODO.md` - Project status
- `source/PRESENTATION_OUTLINE.md` - Complete presentation blueprint

**Source Materials (in reference/):**
- `docs/qa_ai_architecture_maturity.md` - 4-Phase AI roadmap
- `docs/qa_gap-analysis.md` - Skills assessment + bridges
- `articles/aiqa/` - AI QA transformation articles
- `docs/closed-loop-qa-system.png` - System architecture diagram

---

## Contact & Context

**Candidate:** Spencer Barrett
**Position:** Quality Assurance Architect - Robotics & Automation
**Company:** Rapyuta Robotics (Tokyo, Japan)
**Interview Stage:** Round 4 - CEO + Leadership Panel
**Previous Rounds:** Screening (Ayush), Manager (Jean-Noel), Architect (Abhishek), Peer (Surya)

**Take-Home Project:** movie_db_qa (91/100 score, production-ready pytest+Playwright framework)
**Related Experience:** PREACT (delivery van robotics), Facebook AR (20×20m workcell), TÜV SÜD (ISO 26262 certification), DeepX (multi-robot coordination)

---

**Last Updated:** November 12, 2025
**Status:** Presentation outline complete, awaiting feedback before slide building
**Time Remaining:** 10 hours to build 60-minute presentation
