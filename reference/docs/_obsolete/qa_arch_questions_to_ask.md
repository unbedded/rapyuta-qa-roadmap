# QA Architect - Questions to Ask Interviewers

**Purpose:** Strategic questions that demonstrate architectural thinking and technical depth

**Interview Dates:**
- Round 2: Monday Nov 3, 5:00 PM PST - Jean-Noel CHAPELLE (Engineering Manager)
- Round 3: Tuesday Nov 4, 5:00 PM PST - Abhishek Sharma (Staff Engineer, PA-AMR Architect)

---

## 🎯 Questions for Jean-Noel CHAPELLE (Engineering Manager)

### **Category: QA Strategy & Organization**

**Q1: Field-Driven QA Approach**
> "How does field data from deployed PA-AMR fleets currently inform test strategy? When a robot fails a mission at a customer site, how does that feed back into regression testing? What's the biggest gap between what you test and what actually happens in warehouses?"

**Why Ask This:**
- Shows you understand field QA concept
- Identifies gaps you can fill
- Demonstrates strategic thinking (test strategy, not just execution)

---

**Q2: Testing at Scale**
> "How do you prioritize testing when you can't test everything? With PA-AMR deployed across multiple customer environments, is there a systematic approach to risk-based test strategy, or is it more ad-hoc? How does QA learn from production incidents?"

**Why Ask This:**
- Shows you understand "boiling the ocean" problem
- Positions your field-driven test strategy framework
- Demonstrates architect-level thinking

---

**Q3: QA Architecture Evolution**
> "Where do you see QA's role in the product lifecycle - does it stop at pre-production validation, or extend to field monitoring and customer success? How does QA currently integrate with system health monitoring?"

**Why Ask This:**
- Positions your full lifecycle QA framework
- Identifies if they see QA as narrow (pre-prod only) or broad (field ownership)
- Opens discussion about your architect-level vision

---

**Q4: AI-QA Integration**
> "Is the QA team currently using AI tools for testing? If so, which aspects (test generation, execution, analysis)? Where do you see AI having the most impact on quality engineering at Rapyuta?"

**Why Ask This:**
- Assesses their AI-QA maturity (Phase 1? Phase 2?)
- Opens discussion about your AI evangelist positioning
- Shows you're forward-thinking

---

**Q5: Cross-Functional Collaboration**
> "How does the QA team collaborate with Tokyo/Germany/India engineering teams? What are the biggest challenges in distributed QA coordination?"

**Why Ask This:**
- Shows awareness of international team structure
- Demonstrates your 26+ years Japanese collaboration experience
- Identifies collaboration pain points you can address

---

**Q6: Customer Log Access & Transparency**
> "When PA-AMR robots are deployed at customer sites - how transparent are customers in sharing logs and telemetry data? Can you remotely access real-time logs, or do you rely on customers reporting issues first? How does that affect your ability to do proactive field QA versus reactive troubleshooting?"

**Why Ask This:**
- Shows understanding of field operations reality (not just lab testing)
- Identifies operational constraint that affects QA strategy
- Opens discussion about privacy, compliance, customer trust
- Demonstrates you think about practical deployment challenges
- Could identify gap where AI-powered edge analysis helps (process locally, send only insights)

---

### **Category: Process & Culture**

**Q6: Quality Culture**
> "How is quality ownership distributed across the organization? Is it 'QA team finds bugs' or 'everyone owns quality with QA architecting the systems'?"

**Why Ask This:**
- Identifies cultural maturity
- Positions yourself as enabler/architect, not just tester
- Shows you understand quality as organizational capability

---

**Q7: Career Growth & Impact**
> "What does success look like for this QA Architect role in the first 6-12 months? What are the biggest quality challenges you're hoping this role will solve?"

**Why Ask This:**
- Clarifies expectations
- Identifies high-priority problems
- Shows goal-oriented thinking

---

**Q8: Team Structure**
> "What's the current QA team structure? Will this role involve building/mentoring a team, or primarily systems/framework architecture?"

**Why Ask This:**
- Clarifies scope (individual contributor vs leadership)
- Shows willingness to enable others
- Identifies growth opportunities

---

## 🎯 Questions for Abhishek Sharma (PA-AMR Staff Engineer/Architect)

### **Category: Technical Architecture**

**Q1: ROS2↔ROS1 Communication Architecture (Critical!)**
> "I'm curious about the cloud-robot communication architecture. PA-AMR runs ROS2 locally, rapyuta.io platform uses ROS1, and I saw WebSocket on port 9010 for robot-cloud communication. Are you sending serialized ROS messages over WebSocket, or is WebSocket an application-level API? I ask because if it's serialized ROS messages, you'd need full message translation and that's bandwidth-heavy for high-frequency topics like /scan at 40 Hz. But if it's application-level - task assignments, status reports - that's more elegant for WAN latency. Do you have a minimal ROS bridge for specific topics like global planner goals, or is everything abstracted to the application layer?"

**Why Ask This:**
- Shows you understand **separation of concerns** (transport vs protocol vs application semantics)
- Demonstrates **bandwidth/latency thinking** (40 Hz topics over WAN = architectural problem)
- Shows real-world ROS deployment experience (not just theory)
- No assumptions - genuinely asks to understand their architecture
- Identifies **critical testing implications:**
  - If Option 1 (serialized ROS): Test message fidelity, bandwidth, latency
  - If Option 2 (application API): Test contract, state machine, error handling
  - If Option 3 (hybrid): Test degraded mode when WebSocket down
- Opens discussion about **degraded operation** (what works when cloud is down?)
- Reveals whether ROS bridge is a QA pain point or non-issue

---

**Q2: Observability Architecture**
> "For PA-AMR fleet coordination, what observability tools do you currently use to monitor the cloud-robot WebSocket communication and distributed ROS message flows? How do you correlate logs across the cloud, edge, and robot layers?"

**Why Ask This:**
- Shows you understand distributed observability challenge
- Opens discussion about AI-powered observability (your solution)
- Technical depth question

---

**Q3: Architecture Evolution (2017 Paper)**
> "I read the 2017 research paper on fleet management approaches using Rapyuta. The paper mentioned limitations around high availability, elasticity, and edge-proxy topology. Has the architecture evolved since then? How does the current production system handle those challenges?"

**Why Ask This:**
- Shows you did technical homework (read research papers!)
- Demonstrates historical understanding
- Opens discussion about current state vs research

---

**Q4: Customer Environment Validation**
> "Each customer warehouse has unique WiFi quality, layout, and obstacle patterns. How does PA-AMR architecture handle this diversity? Do you profile customer environments pre-deployment, or discover issues reactively?"

**Why Ask This:**
- Shows you understand field validation challenge
- Positions your customer environment profiling framework
- Demonstrates real-world systems thinking

---

**Q5: Testing Distributed Coordination**
> "What's the biggest challenge in testing PA-AMR fleet coordination? How do you validate multi-robot scenarios - simulation, staging, or Testing in Production?"

**Why Ask This:**
- Identifies testing pain points
- Opens discussion about TiP architecture (your solution)
- Shows understanding of scale challenges

---

### **Category: Scale & Performance**

**Q6: Fleet Scale & WebSocket Scalability**
> "What's the largest PA-AMR fleet deployment currently in production? With WebSocket on port 9010, I assume each robot maintains its own persistent connection - so at scale, you're managing hundreds of concurrent WebSocket connections. Have you hit any scalability limits? Do you use load balancing with sticky sessions, or single server? And what about reconnection storms - when a warehouse power cycles and 50 robots come online simultaneously?"

**Why Ask This:**
- Shows you understand **one WebSocket per robot** (not shared connection)
- Demonstrates **scalability thinking** (hundreds of connections = architectural concern)
- Identifies **operational challenges** (thundering herd, connection management)
- Shows you think about **real-world scenarios** (power failures, warehouse reboots)
- Opens discussion about current pain points vs future concerns
- Ties directly to QA: "How do you test at scale? Load testing with simulated connections?"

---

**Q7: Failure Modes**
> "What are the most common failure modes in PA-AMR deployments? Which failures are hardest to debug - network issues, coordination edge cases, or something else?"

**Why Ask This:**
- Shows you think about reliability
- Identifies pain points AI-QA can address
- Demonstrates field-focused mindset

---

**Q8: ROS2 Node Architecture**
> "How many ROS2 nodes typically run per PA-AMR robot? Which nodes are compute-intensive and which are latency-sensitive? How does that inform your cloud vs edge vs robot computation distribution?"

**Why Ask This:**
- Technical depth question
- Shows you understand distributed compute tradeoffs
- Opens discussion about testing different node types

---

**Q8b: LXC Container Architecture (Optional Deep Dive)**
> "I noticed rapyuta.io uses LXC for containerizing ROS nodes rather than Docker. That's an interesting choice - I'm guessing the lower overhead (~100KB vs 10-20MB per container) and faster startup times matter when you're running 15-20 ROS nodes per robot across a fleet. How do you manage container orchestration with LXC? Do you have custom tooling built into the Container Task Set, or do you use something like LXD? And from a reliability perspective, how do you handle container failures - is it automatic restart with exponential backoff, or more sophisticated health checking?"

**Why Ask This:**
- Shows you did DEEP technical homework (LXC is not common knowledge!)
- Demonstrates understanding of kernel-level containerization (cgroups, namespaces)
- Shows you understand performance tradeoffs (overhead, startup time, resource efficiency)
- Opens discussion about their custom orchestration layer (Container Task Set)
- Identifies container reliability as QA concern (failure modes, restart policies, health checks)
- Shows you think about scale (15-20 nodes × 1000 robots = 15,000-20,000 containers)
- **Optional** - only ask if conversation goes deep technical and time permits

---

**Q9: ROS2 Logging Extraction Strategy**
> "For PA-AMR logging architecture - how do you extract logs from ROS2 pub/sub? Do you use observer nodes subscribing to topics, ROS bags with rolling queues, or have individual nodes log directly to infrastructure? I imagine it's a mix - what's been your experience with the tradeoffs?"

**Why Ask This:**
- Shows deep understanding of ROS2 architecture (pub/sub vs logging are separate concerns)
- Demonstrates practical implementation thinking (not just theory)
- No "right answer" - opens discussion about their actual approach
- Identifies if they've architected this or it's ad-hoc
- Shows you think about network overhead, latency, and reliability tradeoffs

---

**Q10: WebSocket Payload Format & API Versioning**
> "I noticed rapyuta.io uses WebSocket on port 9010 for cloud-robot communication. WebSocket is just the transport layer - what's the actual payload format? JSON, Protobuf, something custom? I ask because version control is critical for fleet deployments - if you update the cloud API but robots in the field are running older firmware, how do you ensure compatibility? Does the protocol support schema evolution, or do you version the entire API and maintain backward compatibility manually? Have you considered gRPC for built-in version compatibility through Protobuf field numbering?"

**Why Ask This:**
- Shows deep understanding (WebSocket ≠ payload format, just transport)
- Identifies **actual QA problem** (version mismatches in field deployments)
- Demonstrates knowledge of gRPC and modern microservices architecture
- Not criticism - acknowledges there are valid reasons for WebSocket (legacy, browser compatibility)
- Opens discussion about contract testing, schema evolution, API versioning strategy
- Shows you think about long-term maintainability and compatibility testing

---

**Q11: Immutable Infrastructure & Fleet Consistency**
> "For fleet deployments with 100+ PA-AMR robots across multiple customer sites, how do you ensure OS and configuration consistency? Do you use immutable infrastructure patterns - like read-only root filesystems, image-based OS updates (Ubuntu Core?), or container-based immutability? I've worked with Docker-based immutability before but it was slow (5-30 second boot overhead). I'm curious if you're using faster approaches like read-only root with OverlayFS, or BTRFS/ZFS snapshots? The reason I ask is that config drift is a huge QA challenge - you can't have 100 robots running slightly different versions, it makes failure reproduction impossible."

**Why Ask This:**
- Shows deep systems engineering knowledge (immutable infrastructure patterns)
- Demonstrates practical experience ("Docker was slow, learned better approaches")
- Shows understanding of fleet management challenges (config drift, reproducibility)
- Identifies specific technologies (Ubuntu Core, OverlayFS, BTRFS/ZFS)
- Connects to QA concern (reproducibility, test consistency across fleet)
- Shows you think about operational challenges at scale
- Open-ended - genuinely curious about their approach, not prescriptive
- **Optional** - only ask if conversation becomes deeply technical about infrastructure

---

## 🎯 Questions for BOTH Interviewers

### **Category: AI & Quality**

**Q: AI-Powered Quality Vision**
> "I see AI transforming QA from reactive testing to proactive quality architecture - dynamic logging agents, automated log correlation, predictive quality. Where is Rapyuta on that journey? What excites you most about AI-powered quality engineering?"

**Why Ask This:**
- Positions your AI evangelist identity
- Assesses their vision vs your roadmap
- Opens discussion about future collaboration

---

### **Category: Company & Product**

**Q: Market Leadership Impact**
> "With 67% market share in Japan warehouse automation, how does that scale advantage inform your product development and quality strategy? Do you see quality as a competitive differentiator?"

**Why Ask This:**
- Shows you understand market position
- Connects quality to business value
- Demonstrates strategic thinking

---

**Q: Customer Success Integration**
> "How closely does the engineering team work with customers post-deployment? Are there regular feedback loops from field operations back to development and QA?"

**Why Ask This:**
- Shows you understand customer-centric quality
- Identifies feedback loop maturity
- Opens discussion about your field-driven strategy

---

## 📝 Question Strategy

### **Order of Questions (General Approach):**

1. **Start Broad:** Company/team/culture questions (warm up)
2. **Technical Depth:** Architecture, observability, testing challenges
3. **Forward-Looking:** AI, vision, future collaboration
4. **Practical:** Role expectations, success metrics

### **Time Management:**

- **Reserve 10-15 minutes for YOUR questions** (1-hour interview)
- **Prepare 5-6 questions** but only ask 3-4 (time permitting)
- **Listen for openings** to insert questions naturally during conversation
- **Don't rapid-fire** - make it conversational

### **Pick Questions Based On:**

- **If technical depth shown:** Ask architecture questions
- **If strategic discussion:** Ask vision/roadmap questions
- **If they mention pain points:** Ask targeted questions about those
- **If time is short:** Ask highest-priority questions only

---

## ✅ Priority Questions (If Time Limited)

### **For Jean-Noel (Manager):**
1. ⭐ Field-driven QA approach (gap identification)
2. ⭐ Success in first 6-12 months (expectations)
3. AI-QA integration (vision alignment)

### **For Abhishek (Architect):**
1. ⭐ ROS1/ROS2 bridge (shows technical homework)
2. ⭐ WebSocket payload format & API versioning (shows distributed systems/gRPC knowledge)
3. ⭐ ROS2 logging extraction strategy (shows deep ROS2 understanding)
4. ⭐ Observability architecture (opens AI-observability discussion)
5. ⭐ Most common failure modes (identifies pain points)

---

## 🚫 Questions to AVOID

**Don't Ask:**
- ❌ "What does the company do?" (you should know this!)
- ❌ "What tech stack do you use?" (you researched this!)
- ❌ "What will I be working on?" (too passive, not architect-level)
- ❌ Salary/benefits (not for technical rounds)
- ❌ Yes/no questions (open-ended questions show depth)

**Instead:**
- ✅ "I read that you use ROS2 Foxy with SLAM-based navigation - how do you..."
- ✅ "I noticed in the 2017 paper that... has that evolved?"
- ✅ "What are the biggest quality challenges you're hoping this role will solve?"

---

## 💡 Meta-Strategy

**These questions serve multiple purposes:**
1. **Gather information** (what you actually want to know)
2. **Demonstrate expertise** (you understand the domain)
3. **Show preparation** (you researched their tech)
4. **Position yourself** (architect-level, not execution-level)
5. **Open discussions** (about frameworks you can bring)

**Every question is also a statement:**
- "How do you correlate distributed logs?" = "I understand distributed observability challenges"
- "How does field data inform test strategy?" = "I think about field-driven testing"
- "Has the architecture evolved since 2017 paper?" = "I read your research publications"

---

**Last Updated:** Nov 1, 2025
**Purpose:** Strategic questions for Rounds 2 & 3
**Note:** Adapt based on conversation flow - don't force questions if topic already covered
