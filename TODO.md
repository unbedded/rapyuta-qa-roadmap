# Project TODO - Rapyuta QA Architecture Presentation

**Target Date:** Thursday (Japan Friday) - 90 minutes total
**Current Status:** 🔵 Phase 1 In Progress
**Presenter:** Spencer Barrett
**Audience:** Rapyuta CEO + Leadership Panel

---

## Phase 1: Setup & Research

### <span style="color:blue">v0.1.0: Initial Setup & Outline (current)</span>

- [x] Create reference/ directory for source materials
- [x] Copy articles/, docs/, reference/ from obsidian_sbb
- [x] Move src/ to reference/
- [x] Add reference/ to .gitignore
- [x] Create comprehensive PRESENTATION_OUTLINE.md
- [ ] Review PRESENTATION_OUTLINE.md with Spencer (WAITING)
- [ ] Get feedback from Revathi on panel composition (WAITING)
- [ ] Verify `make marp` works with test slide
- [ ] Update README.md with Rapyuta project info

---

## Phase 2: Content Development

### <span style="color:red">v1.0.0: Build Core Slides (planned)</span>

**Part 1: The Learning Journey (15 min - Slides 1-7)**
- [ ] Slide 1: Title slide
- [ ] Slide 2: Agenda
- [ ] Slide 3: Learning 1 - Systems Fail at Interfaces (PREACT story)
- [ ] Slide 4: Learning 2 - Production is Real Test (Facebook AR story)
- [ ] Slide 5: Learning 3 - Distributed Systems (Multi-robot debugging)
- [ ] Slide 6: Learning 4 - Quality Scales Through Architecture (TÜV SÜD story)
- [ ] Slide 7: Learning 5 - AI Changes Everything (95% fail statistic)

**Part 2: Why Bugs Escape (25 min - Slides 8-16)**
- [ ] Slide 8: Section break - The Problem
- [ ] Slide 9: Root cause (probabilistic vs deterministic)
- [ ] Slide 10: Obvious solution doesn't work (random guessing)
- [ ] Slide 11: Solution - Stochastic Digital Twin
- [ ] Slide 12: How Twin learns (Kalman filtering)
- [ ] Slide 13: Monte Carlo validation (comparison table)
- [ ] Slide 14: Implementation roadmap (timeline table)
- [ ] Slide 15: Closed-loop architecture (diagram)
- [ ] Slide 16: Take-home demo proof (movie_db_qa)

**Part 3: AI Transformation (15 min - Slides 17-21)**
- [ ] Slide 17: Section break - Transformation challenge
- [ ] Slide 18: Electricity analogy (point vs system)
- [ ] Slide 19: AI parallel today (95% vs 5%)
- [ ] Slide 20: COTS tool challenge (which to choose?)
- [ ] Slide 21: What I bring & need to learn

**Part 4: Why Rapyuta (5 min - Slides 22-25)**
- [ ] Slide 22: Why Rapyuta (mission, culture, commitment)
- [ ] Slide 23: Success metrics (6-12 month timeline)
- [ ] Slide 24: Final thought (internet → AI transformation)
- [ ] Slide 25: Questions slide (transition to Q&A)

### <span style="color:red">v1.1.0: Create Backup Slides (planned)</span>

- [ ] Backup 1: Detailed Kalman filtering example
- [ ] Backup 2: Alternative approaches considered
- [ ] Backup 3: Cultural transformation strategy
- [ ] Backup 4: Competitive landscape
- [ ] Backup 5: ROS2 technical stack integration

---

## Phase 3: Visual Assets

### <span style="color:red">v2.0.0: Create Diagrams & Images (planned)</span>

- [ ] Stochastic testing comparison table (Slide 13)
- [ ] Implementation roadmap timeline (Slide 14)
- [ ] Closed-loop system diagram (Slide 15) - copy from docs/closed-loop-qa-system.png
- [ ] Point vs System comparison table (Slide 19)
- [ ] Electricity analogy visual (Slide 18)
- [ ] Success metrics timeline (Slide 23)
- [ ] Section break placeholder images
- [ ] Rapyuta logo (if available)

### <span style="color:red">v2.1.0: Add Speaker Notes (planned)</span>

- [ ] Add speaker notes to all 25 main slides
- [ ] Verify TAKEAWAY on each slide ≤80 characters
- [ ] Add timing guidance to speaker notes
- [ ] Add transition notes between sections
- [ ] Review tone (humble, collaborative, not prescriptive)

---

## Phase 4: Practice & Refinement

### <span style="color:red">v3.0.0: Dry Runs & Polish (planned)</span>

- [ ] Practice run #1: Full 60-minute delivery with timer
- [ ] Identify slides running over time
- [ ] Refine verbose slides
- [ ] Practice run #2: Focus on transitions and flow
- [ ] Adjust pacing based on feedback
- [ ] Practice run #3: Final polish with Q&A prep
- [ ] Test HTML presentation in browser
- [ ] Generate final PDF with `make marp`

### <span style="color:red">v3.1.0: Q&A Preparation (planned)</span>

- [ ] Anticipate 10 likely questions
- [ ] Prepare answers referencing backup slides
- [ ] Practice transition from Slide 25 to Q&A
- [ ] Review backup slides for quick access
- [ ] Prepare "I don't know but..." responses

---

## Phase 5: Final Delivery

### <span style="color:red">v4.0.0: Presentation Day (planned)</span>

- [ ] Test screen sharing 30 minutes before
- [ ] Water nearby, applications closed
- [ ] Timer ready
- [ ] Backup PDF available if HTML fails
- [ ] Deep breath, deliver with confidence
- [ ] Record feedback during Q&A
- [ ] Post-presentation debrief notes

---

## BACKLOG

**Deferred or nice-to-have tasks:**

- [ ] Create animated GIF of Monte Carlo simulation (if time permits)
- [ ] Build interactive demo of stochastic sampling (stretch goal)
- [ ] Add Japanese translation for key terms (future iteration)
- [ ] Record presentation for practice review (if requested)

---

## BLOCKERS & WAITING

**Current blockers:**
- ⏳ Waiting for Revathi's feedback on panel composition (sent Nov 12 10:41 PM)
- ⏳ Waiting for Spencer review of PRESENTATION_OUTLINE.md
- ⏳ Jean Noel interview today (Nov 12 6:30 PM) - focus there first

**Once unblocked:**
- Start v1.0.0 slide building immediately
- 10 hours available to build 60-minute presentation
- Timeline is TIGHT - prioritize core content over polish

---

## Notes

**Phase Status Colors:**
- 🔴 Red = Planned (not started)
- 🔵 Blue = In Progress (current phase - ONLY ONE at a time)
- 🟢 Green = Complete (all tasks [x])

**Critical Rules (from CLAUDE.md):**
- Mark tasks `[x]` when complete (NO emojis in checkboxes!)
- Only ONE phase "in progress" at a time
- Never delete completed phases (keep history)
- Update TODO.md as you work (don't batch updates)
- Every slide TAKEAWAY must be ≤80 characters
- NO emojis in source/presentation.md slide content
- ALWAYS run `make marp` after editing slides

**Timing Discipline:**
- 60 minutes presentation (strict)
- ~2.4 minutes per slide average (25 slides)
- Some slides faster (section breaks), some slower (technical deep-dives)
- Practice with timer to verify

**Key Source Materials (in reference/):**
- reference/docs/qa_ai_architecture_maturity.md - Core technical content
- reference/articles/aiqa/ - AI QA transformation articles
- reference/docs/closed-loop-qa-system.png - System diagram
- source/PRESENTATION_OUTLINE.md - Detailed slide-by-slide outline

---

**Last Updated:** November 12, 2025, 7:00 AM
**Next Action:** Wait for Spencer review of PRESENTATION_OUTLINE.md, then start v1.0.0
**Estimated Total Time:** 10 hours remaining to build 60-minute presentation

