# Round 2 Complete Guide - Jean-Noel CHAPELLE

**Interviewer:** Jean-Noel CHAPELLE (Engineering Manager)  
**Round:** 2 of 6  
**Date:** Monday November 3, 2025, 5:00 PM PST  
**Focus:** Leadership, Strategy, Collaboration, Process

---

## 📖 How to Use This Guide

**Before Interview:**
- Read qa_2of6_intro.md for tailored introduction
- Review this guide for Q&A preparation
- Select questions from qa_2of6_ask.md
- Reference qa_2of6_ref.md for quick facts

**During Interview:**
- Use manager-level language (leadership, strategy, collaboration)
- Emphasize team building, not just technical skills
- Show collaborative mindset (enabler, not gatekeeper)
- Reference cross-cultural experience (26+ years with Japanese teams)

---

## 🎤 Opening & Introduction

### Your Opening (60 seconds) - Manager Version

See: qa_2of6_intro.md for full version

**Key points to hit:**
- 30 years robotics systems architecture
- Leadership: TÜV SÜD 25-engineer team certification
- Strategic: PREACT field validation, DeepX optimization
- Collaborative: 26+ years with Japanese teams
- Proven: movie_db_qa 91/100 score
- Vision: Quality architecture at scale

---

## 🎯 Expected Question Types

### 1. Leadership & Mentoring (40% of interview)
- "Tell me about your leadership experience"
- "How do you mentor junior engineers?"
- "Describe building a QA team culture"
- "How do you handle disagreements with developers?"

### 2. Strategy & Process (30% of interview)
- "How do you approach QA strategy?"
- "How do you balance quality vs velocity?"
- "How do you prioritize testing?"
- "Describe your experience with Agile/DevOps"

### 3. Collaboration & Culture (20% of interview)
- "How do you work with distributed teams?"
- "Experience with cross-functional collaboration?"
- "How do you handle time zones?"

### 4. Role Fit & Expectations (10% of interview)
- "Why this role?"
- "Why Rapyuta?"
- "What would you do in first 90 days?"

---

## 📚 Prepared Answers for Manager Questions

### Q: "Tell me about your leadership experience"

**Answer (90 seconds):**

> "My most significant leadership experience was at ESI TÜV SÜD, where I led a 25-engineer team through ISO 26262 ASIL-B certification for automotive safety systems. This was an 18-month process requiring rigorous V-model validation and cross-functional coordination.
>
> My leadership approach: I don't see QA as gatekeepers - we're enablers. Instead of just enforcing standards, I architected frameworks that made compliance easy. Built self-service testing tools, automated the friction away, made quality the path of least resistance. When developers WANT to write tests because it's easier than not, that's when quality scales.
>
> For mentoring: I led through code reviews, pairing sessions, and teaching testing philosophy - not just 'write tests' but 'think like an adversary trying to break the system.' We achieved certification with zero major non-conformances.
>
> That's the leadership mindset I'd bring to Rapyuta - build the frameworks, enable the teams, architect the observability. Quality as team sport, not solo policing."

**Key elements:**
- Specific example (TÜV SÜD, 25 engineers, 18 months)
- Philosophy (enabler, not gatekeeper)
- Results (zero major non-conformances)
- Transfer to Rapyuta (frameworks, enablement)

---

### Q: "How do you handle disagreements with engineers about quality?"

**Answer (60 seconds):**

> "I don't see it as QA vs Engineering - I see QA enabling engineering to move faster safely.
>
> Approach: First, understand the constraint. If engineer says 'we don't have time to write tests,' they're right - manual test writing doesn't scale. Solution: AI-generated tests, automated regression, not 'write tests anyway.'
>
> Second, shared metrics. Quality isn't 'code coverage' - it's 'field success rate.' When we optimize for the same outcome (customer success), engineering and QA align naturally.
>
> Third, data-driven decisions. 'Should we test this?' becomes 'How often does this break in production?' Field data resolves disagreements.
>
> At TÜV SÜD, this collaborative approach got us through certification with engineering buying in, not fighting process."

**Key elements:**
- Collaborative framing (not adversarial)
- Understand constraints
- Shared metrics
- Data-driven
- Evidence (TÜV SÜD success)

---

### Q: "How do you balance quality vs velocity?"

**Answer (90 seconds):**

> "Testing everything is boiling the ocean - impossible at scale. You need field-driven test strategy based on real-world risk.
>
> The approach:
> 1. Capture field reality: What actually breaks in production? Which failures affect customers?
> 2. Risk-based prioritization: Test Priority = Failure Frequency × Severity × Customer Impact
> 3. Tiered testing:
>    - Tier 1 (every commit): Safety-critical, top 20% field failures
>    - Tier 2 (nightly): Moderate frequency failures
>    - Tier 3 (weekly): Edge cases
>    - Tier 4 (pre-release): Comprehensive coverage
>
> For Rapyuta: If narrow aisle navigation causes 30% of field failures, that's Tier 1. If something never fails in production, it's Tier 3 even if it feels important.
>
> Result: Focus effort where it matters. Test what actually breaks, not what we guess might break. This enables velocity without sacrificing quality where it counts."

**Key elements:**
- Pragmatic (not perfectionist)
- Field-driven (not guess-driven)
- Concrete tiers (actionable)
- Rapyuta example (shows research)
- Business outcome (velocity + quality)

---

### Q: "Describe your experience with Agile/DevOps"

**Answer (60 seconds):**

> "My movie_db_qa take-home demonstrates modern DevOps integration - GitHub Actions CI/CD pipeline, automated testing on every commit, failing tests block merges. That's DevOps in practice, not theory.
>
> At PREACT, I built the field validation pipeline integrated with development workflow - field failures automatically logged, correlated with software versions, fed back to sprint planning. That's continuous improvement loop.
>
> For Agile: QA must be embedded from sprint planning, not bolted on at the end. I work with Product Managers on acceptance criteria upfront - 'definition of done' includes testability from design phase. This prevents rework later.
>
> At Rapyuta, I'd integrate QA the same way - embedded in feature teams, CI/CD gating, field data driving sprint priorities."

**Key elements:**
- Concrete example (movie_db_qa CI/CD)
- Production experience (PREACT)
- Embedded QA (not siloed)
- Transfer to Rapyuta

---

### Q: "How do you work with distributed teams (Tokyo/Germany/India)?"

**Answer (90 seconds):**

> "I've worked with Japanese engineering teams for 26+ years - starting at NAVLAB with industry partners, continuing through PREACT/Toyota JNCAP AEB testing, and multiple Japanese robotics collaborations.
>
> What I've learned:
> 1. Clarity over speed: Japanese engineering culture values precision and thoroughness - rushing creates miscommunication. Take time to ensure shared understanding.
> 2. Documentation culture: Japanese teams excel at documentation. I match that with clear design docs, architecture diagrams, decision records.
> 3. Respect for hierarchy: Understand reporting structures and decision-making processes. Work within the system, don't bypass.
> 4. Time zone strategy: For Tokyo/Germany/India coordination, structure work to maximize async progress. Clear handoffs, documented decisions, minimize required sync meetings.
> 5. Build trust through delivery: Show, don't just tell. Quick wins build credibility faster than PowerPoints.
>
> For Rapyuta: Tokyo headquarters means early morning (my time) overlap, which I'm comfortable with. I'm used to working Japanese business hours from US timezone."

**Key elements:**
- Specific experience (26+ years)
- Cultural understanding (5 concrete lessons)
- Practical approach (time zones, async work)
- Rapyuta-specific (willing to accommodate Tokyo hours)

---

## 🔧 Your Differentiators for Manager Interview

### 1. AI-Powered QA Vision (Most candidates won't have this)

**Talking point:**
> "For Rapyuta's scale - distributed ROS2 systems, 20+ robots per warehouse, diverse customer environments - you need Phase 2 AI-automated QA:
> - Dynamic logging agents: Automatically increase detail when anomalies occur
> - Distributed log correlation: AI merges component logs into application-level narratives
> - Field-driven test generation: Production failures automatically create regression tests
>
> Most QA is still Phase 1 (manual + basic automation). AI transforms QA from reactive to proactive."

---

### 2. Cross-Cultural Leadership (Rare for US candidates)

**Talking point:**
> "26+ years collaborating with Japanese engineering teams. I understand the cultural dynamics - precision, thoroughness, documentation, hierarchy. For Rapyuta's Tokyo HQ + distributed teams, this isn't nice-to-have, it's essential for effective collaboration."

---

### 3. Production Robotics Experience (Not typical for QA)

**Talking point:**
> "I'm not a traditional QA candidate. I've architected autonomous robotics systems for 30 years - CMU NAVLAB, PREACT fleets, DeepX coordination. I bring robotics domain expertise + QA thinking. Most QA engineers don't understand distributed robotics systems. Most robotics engineers don't think like QA. I bring both."

---

### 4. Proven Delivery (movie_db_qa 91/100)

**Talking point:**
> "My take-home scored 91/100 - production-ready framework with Page Object Model, CI/CD integration, comprehensive test methodology. That's not just theory, that's architect-level test design that your team scored highly."

---

## 💼 Questions About the Role

### Q: "What would you do in your first 90 days?"

**Answer (90 seconds):**

> "Week 1: Assess current state
> - Understand existing telemetry from PA-AMR fleets - what data is collected? How analyzed?
> - Identify manual bottlenecks - where does QA spend time? Pain points?
> - Map observability infrastructure - Prometheus? Grafana? ELK?
> - Review field incident process - how do production failures feed back?
>
> Week 2-4: Quick win - Prove value fast
> Pick highest-pain subsystem (probably fleet coordination based on complexity). Implement dynamic logging agent that auto-adjusts logging levels based on system health. Demonstrate 3x improvement in issue detection with zero performance impact. This proves AI-powered QA value immediately.
>
> Month 2-3: Build foundation
> - Automated log correlation for ROS2 (merge component logs into application narrative)
> - Field-driven test strategy (production failures → automated regression tests)
> - Start continuous improvement loop
>
> By day 90: You have proof that Phase 2 AI-automated QA works at Rapyuta scale, with concrete metrics showing value. Then we scale it."

---

## 🎯 Closing Strong

### Your Closing Statement (30 seconds)

> "I'm excited about this opportunity, Jean-Noel. Rapyuta's scale - PA-AMR fleets across diverse customers, rapyuta.io platform, distributed teams - requires quality ARCHITECTURE, not just execution. I bring 30 years robotics systems thinking, leadership experience from TÜV SÜD, and demonstrated QA frameworks from my take-home. I understand Japanese collaboration from 26+ years of partnerships. I see quality as strategic advantage. That's what I'd bring to your team."

### Then: Ask Your Questions
Reference: qa_2of6_ask.md for selected questions

### Thank Him
> "Thank you for the conversation, Jean-Noel. This was valuable - understanding how QA fits into your organization and the challenges you're facing. I appreciate your time."

---

**Last Updated:** November 4, 2025  
**Status:** Complete manager interview guide  
**Use With:** qa_2of6_intro, qa_2of6_ask, qa_2of6_ref
