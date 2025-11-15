# Questions to Ask Interviewers - All Rounds

**For:** Rapyuta Robotics QA Architect Interview Process

**Purpose:** Smart, insightful questions organized by interviewer type and round

---

## 📖 How to Use This Document

**Strategy:**
- Pick 3-4 questions per interview
- Choose based on interviewer role (engineer vs manager vs director)
- Mix tactical + strategic + culture questions
- Let conversation flow - don't force all questions

**Question Types:**
- 🔧 **Technical** - Architecture, tools, systems
- 📊 **Strategic** - Vision, roadmap, priorities  
- 👥 **Culture** - Team dynamics, collaboration, values
- 🎯 **Role-Specific** - Expectations, success criteria, challenges

---

# ROUND 2: Jean-Noel CHAPELLE (Engineering Manager)

## 📊 Strategic & Process Questions

**Q1: "How does the QA team collaborate with Tokyo and Germany engineering teams?"**
- Shows you understand distributed team dynamics
- Opens discussion of communication, processes, time zones
- Demonstrates cultural awareness

**Q2: "What's the biggest gap in QA capabilities right now?"**
- Identifies pain points you could solve
- Shows you're thinking about impact, not just fitting in
- Opens discussion of priorities and what matters most

**Q3: "How do you balance testing thoroughness with release velocity?"**
- Shows you understand business pressure
- Opens discussion of pragmatic QA (not perfectionism)
- Demonstrates strategic thinking about trade-offs

**Q4: "What does success look like for this role in 6-12 months?"**
- Clarifies expectations clearly
- Shows you're thinking about measurable outcomes
- Demonstrates accountability mindset
- Gets specific deliverables defined

**Q5: "How is the QA team integrated with development workflows?"**
- Shows you understand process integration
- Opens discussion of CI/CD, automation, agile practices
- Demonstrates collaborative mindset (not gatekeeper)

## 🤖 Technology & Vision Questions

**Q6: "What's your vision for AI-powered QA at Rapyuta?"**
- Aligns your strengths with their needs
- Opens discussion of transformation vs status quo
- Shows forward-thinking, not just "do the job"
- Your differentiator - most QA candidates won't ask this

**Q7: "How does field data from deployed PA-AMR fleets feed back to QA?"**
- Shows you understand Testing in Production
- Opens discussion of continuous improvement
- Demonstrates cloud robotics mindset

## 👥 Culture & Team Questions

**Q8: "What's the QA team structure and size?"**
- Understand who you'd work with
- Team size indicates maturity level
- Opens discussion of mentoring opportunities

**Q9: "What's the interview process from here?"**
- Practical logistics
- Shows planning ahead
- Understand timeline and next steps

---

# ROUND 3: Abhishek Sharma (PA-AMR Architect)

## 🔧 Technical Architecture Questions

**Q1: "How do you handle fault injection testing for multi-robot coordination?"**
- Opens discussion of their testing approach
- Shows you think about failure modes, not just happy path
- Lets him showcase his architectural expertise (6 patents!)

**Q2: "What's your approach to chaos engineering - simulation vs production?"**
- Shows you understand Testing in Production
- Positions you as thinking about realistic testing
- Opens discussion of observability infrastructure

**Q3: "How do you detect and handle Byzantine failures in the fleet?"**
- Advanced question (robot sends conflicting information)
- Shows distributed systems knowledge
- Demonstrates systems-level thinking, not just individual robot testing

**Q4: "How does the ROS1/ROS2 bridge work between PA-AMR and rapyuta.io platform?"**
- Shows you did deep technical research
- Addresses gap you discovered in architecture
- Opens discussion of integration testing challenges

**Q5: "What's your testing pyramid for fleet behavior - simulation vs HWIL vs full fleet?"**
- Shows you understand scale testing challenges
- Opens discussion of cost vs coverage trade-offs
- Positions you to discuss continuous calibration approach

## 🎯 Fleet-Specific Questions

**Q6: "How do you test graceful degradation when robots fail?"**
- Shows you think about robustness, not just nominal operation
- Opens discussion of fault tolerance architecture
- Demonstrates quality mindset (what breaks, not just what works)

**Q7: "What's the hardest scaling challenge you've encountered going from 5 to 20 robots?"**
- Shows respect for his expertise
- Opens conversation about interesting technical problems
- Gives insight into pain points you could help solve
- Non-linear complexity (N² communication, deadlocks, emergent behavior)

**Q8: "How does field data feed back to improve testing strategies?"**
- Shows you understand continuous improvement
- Opens discussion of field-driven QA
- Positions you to discuss Phase 2 AI-QA capabilities

## 👥 Role & Collaboration Questions

**Q9: "What's the most important QA capability missing today?"**
- Identifies pain points directly
- Opens discussion of what you could contribute
- Shows you're thinking about gaps, not just status quo

**Q10: "If I join, what would success look like in my first 90 days?"**
- Shows you're thinking about delivering value fast
- Clarifies expectations explicitly
- Demonstrates results-oriented mindset
- Gets specific about priorities

---

# ROUNDS 4-6: Future Interviewers (TBD)

## For QA Team Lead / QA Manager

**Q1: "What's the current QA team structure and how would this role fit in?"**
- Understand reporting relationships
- Team dynamics and collaboration

**Q2: "What are the biggest QA challenges the team faces right now?"**
- Current pain points
- Where you could have immediate impact

**Q3: "How do you measure QA effectiveness?"**
- Understand their metrics (code coverage? field success rate? velocity?)
- Shows you think about outcomes, not just activities

**Q4: "What's the QA tooling stack - frameworks, CI/CD, monitoring?"**
- Technical infrastructure understanding
- Integration points with existing systems

**Q5: "How does QA collaborate with development - embedded? Separate?"**
- Process integration
- Agile team structure

## For Director / VP Engineering

**Q1: "What's the product roadmap for PA-AMR in the next 12 months?"**
- Strategic direction
- What features/capabilities are coming
- How QA needs to scale

**Q2: "How does rapyuta.io differentiate from competitors in the AMR space?"**
- Business strategy understanding
- What makes them unique
- Quality's role in competitive advantage

**Q3: "What's the vision for rapyuta.io platform evolution?"**
- Long-term thinking
- Where the platform is heading
- QA's strategic role

**Q4: "How do you see AI transforming QA at Rapyuta over the next 2-3 years?"**
- Forward-looking
- Your differentiator
- Opens discussion of transformation vs status quo

**Q5: "What's the biggest technical debt challenge for PA-AMR or rapyuta.io?"**
- Honest problems understanding
- Where quality could help
- Shows you're thinking about legacy issues

## For Product Manager

**Q1: "How do you define acceptance criteria for new features?"**
- QA involvement in requirements
- Definition of done
- Testability from design phase

**Q2: "How does customer feedback flow back to product development?"**
- Field data → product iteration
- Customer-driven quality
- Continuous improvement loop

**Q3: "What's the most common customer complaint about PA-AMR?"**
- Real pain points
- Where QA can have most impact
- Field reliability vs lab testing

**Q4: "How do you balance new features vs stability/quality?"**
- Product philosophy
- Velocity vs quality trade-offs
- Stakeholder management

## For Cross-Functional (DevOps/SRE)

**Q1: "What's the deployment pipeline for PA-AMR software updates?"**
- CI/CD infrastructure
- Release cadence
- Testing gates in pipeline

**Q2: "How do you handle rollbacks if a deployment has issues?"**
- Incident response
- Testing in Production strategy
- Canary deployments, feature flags?

**Q3: "What observability tools are used in production?"**
- Monitoring stack (Prometheus? Grafana? ELK?)
- Log aggregation across fleet
- Distributed tracing?

**Q4: "How do you correlate logs across 20 robots + cloud coordinator?"**
- Distributed debugging
- Where AI-powered QA could help
- Your technical sweet spot

---

# UNIVERSAL QUESTIONS (Any Interviewer)

## Culture & Team Dynamics

**Q1: "What do you enjoy most about working at Rapyuta?"**
- Culture insight from their perspective
- What they value
- Authentic vs canned answer tells you a lot

**Q2: "What's the biggest challenge Rapyuta is facing right now?"**
- Honest problems
- Company-wide context
- Where you could help

**Q3: "How does Rapyuta support professional growth and learning?"**
- Training budget
- Conference attendance
- Learning culture

**Q4: "What's the work-life balance like, especially with Tokyo headquarters?"**
- Time zone expectations
- Meeting culture
- Async vs sync work

## Logistics & Practical

**Q5: "What's the relocation support for moving to Japan?"**
- Visa sponsorship process
- Housing assistance
- Language support
- Cultural onboarding

**Q6: "What's the typical day-to-day for this role?"**
- Tactical vs strategic work mix
- Meeting load
- Hands-on vs leadership

**Q7: "What are the next steps in the interview process?"**
- Timeline
- Who else will I meet
- Decision timeframe

**Q8: "Are there any concerns about my background that I can address?"**
- Direct feedback opportunity
- Address objections in real-time
- Shows confidence

---

# QUESTIONS TO ASK BASED ON WHAT YOU LEARN

## If They Mention Network Issues

**"What tools do you use for network debugging in production?"**
- Validate what Abhishek tested
- Understand actual stack
- Position your PREACT experience

## If They Mention Scaling Challenges

**"What's the failure mode you see most often when scaling from 10 to 20 robots?"**
- Specific technical insight
- Opens discussion of emergent behavior
- Your fleet experience applies

## If They Mention Customer Deployments

**"How do you handle the diversity of customer environments - different warehouses, WiFi setups, obstacle patterns?"**
- Testing in Production mindset
- Customer environment profiling
- Field-driven QA

## If They Mention Unreal Engine

**"How do you validate simulation fidelity - how do you know Unreal accurately represents real warehouse conditions?"**
- Sim-to-real gap
- Continuous calibration (your demo!)
- Digital twin concept

## If They Mention Release Pressure

**"How do you decide what's 'good enough' to ship vs what needs more testing?"**
- Risk-based prioritization
- Pragmatic quality
- Business vs technical trade-offs

---

# QUESTIONS YOU SHOULD NOT ASK

❌ **"What does this company do?"** (Do your research!)

❌ **"What's the salary range?"** (HR handles this, not engineers)

❌ **"How much vacation time?"** (HR topic, sounds like you're not engaged)

❌ **"Can I work remotely?"** (Role is Japan-based, already established)

❌ **"Do you use ROS2?"** (You should already know from research)

❌ **"When will I hear back?"** (Ask at the end: "What are next steps?")

---

# QUESTION SELECTION STRATEGY

## By Interviewer Type

**Engineers (Abhishek, architects, ICs):**
- 70% technical questions
- 20% collaboration questions  
- 10% role-specific questions

**Managers (Jean-Noel):**
- 40% strategic questions
- 30% culture/team questions
- 30% role expectations

**Directors/VPs:**
- 50% strategic/vision questions
- 30% business/product questions
- 20% culture questions

## By Interview Stage

**Early rounds (1-3):**
- Focus on role fit, technical depth
- Understand pain points
- Clarify expectations

**Late rounds (4-6):**
- Focus on culture, team dynamics
- Strategic vision alignment
- Logistics and next steps

## General Guidelines

**Always ask:**
- At least 2-3 questions per interview
- Mix of prepared + follow-up questions based on conversation
- End with "What are the next steps?"

**Never:**
- Ask questions already answered in the conversation
- Ask questions answered on their website
- Ask about salary/benefits with technical interviewers
- Dominate the question time (5-10 min max)

---

**Last Updated:** November 4, 2025  
**Covers:** All interview rounds  
**Next Action:** Select 3-4 questions before each interview based on interviewer role
