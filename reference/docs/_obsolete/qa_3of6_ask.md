# Round 3 - Questions to Ask Abhishek Sharma

**Interviewer:** Abhishek Sharma (Staff Engineer, PA-AMR Architect, 6+ Patents)
**Interview:** Tuesday Nov 4, 5:00 PM PST
**Duration:** 1 hour
**Focus:** Architecture, Technical Depth, Scale

---

## 🎯 Strategy for Asking Questions

### **Time Management:**
- Reserve **10-15 minutes** at end of interview for YOUR questions
- Prepare 6-7 questions, but only ask 3-5 based on time
- Listen for openings to insert questions naturally during conversation
- Don't rapid-fire - make it conversational

### **Pick Questions Based On:**
- **If technical depth shown:** Ask architecture questions
- **If strategic discussion:** Ask vision/roadmap questions
- **If they mention pain points:** Ask targeted questions about those
- **If time is short:** Ask highest-priority questions only (marked ⭐)

### **Every Question Serves Multiple Purposes:**
1. **Gather information** (what you actually want to know)
2. **Demonstrate expertise** (you understand the domain)
3. **Show preparation** (you researched their tech)
4. **Position yourself** (architect-level, not execution-level)
5. **Open discussions** (about frameworks you can bring)

---

## ⭐ TOP PRIORITY QUESTIONS (If Time Limited - Pick 3)

### **1. ROS2↔ROS1 Communication Architecture** ⭐⭐⭐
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

### **2. Fleet Scale & WebSocket Scalability** ⭐⭐⭐
> "What's the largest PA-AMR fleet deployment currently in production? With WebSocket on port 9010, I assume each robot maintains its own persistent connection - so at scale, you're managing hundreds of concurrent WebSocket connections. Have you hit any scalability limits? Do you use load balancing with sticky sessions, or single server? And what about reconnection storms - when a warehouse power cycles and 50 robots come online simultaneously?"

**Why Ask This:**
- Shows you understand **one WebSocket per robot** (not shared connection)
- Demonstrates **scalability thinking** (hundreds of connections = architectural concern)
- Identifies **operational challenges** (thundering herd, connection management)
- Shows you think about **real-world scenarios** (power failures, warehouse reboots)
- Opens discussion about current pain points vs future concerns
- Ties directly to QA: "How do you test at scale? Load testing with simulated connections?"

---

### **3. Most Common Failure Modes** ⭐⭐⭐
> "What are the most common failure modes in PA-AMR deployments? Which failures are hardest to debug - network issues, coordination edge cases, or something else?"

**Why Ask This:**
- Shows you think about reliability, not just features
- Identifies pain points AI-QA can address
- Demonstrates field-focused mindset (not just lab testing)
- Opens discussion about your TFS/DeepX debugging experience
- Directly informs QA strategy (test what actually breaks)

---

## 🏗️ TECHNICAL ARCHITECTURE QUESTIONS

### **Q4: Observability Architecture**
> "For PA-AMR fleet coordination, what observability tools do you currently use to monitor the cloud-robot WebSocket communication and distributed ROS message flows? How do you correlate logs across the cloud, edge, and robot layers?"

**Why Ask This:**
- Shows you understand distributed observability challenge
- Opens discussion about AI-powered observability (your solution)
- Technical depth question
- Positions your Facebook AR log correlation experience

---

### **Q5: ROS2 Logging Extraction Strategy**
> "For PA-AMR logging architecture - how do you extract logs from ROS2 pub/sub? Do you use observer nodes subscribing to topics, ROS bags with rolling queues, or have individual nodes log directly to infrastructure? I imagine it's a mix - what's been your experience with the tradeoffs?"

**Why Ask This:**
- Shows deep understanding of ROS2 architecture (pub/sub vs logging are separate concerns)
- Demonstrates practical implementation thinking (not just theory)
- No "right answer" - opens discussion about their actual approach
- Identifies if they've architected this or it's ad-hoc
- Shows you think about network overhead, latency, and reliability tradeoffs

---

### **Q6: Customer Environment Validation**
> "Each customer warehouse has unique WiFi quality, layout, and obstacle patterns. How does PA-AMR architecture handle this diversity? Do you profile customer environments pre-deployment, or discover issues reactively?"

**Why Ask This:**
- Shows you understand field validation challenge
- Positions your customer environment profiling framework
- Demonstrates real-world systems thinking
- Opens discussion about sim-to-real gap

---

### **Q7: Architecture Evolution Since 2017 Paper**
> "I read the 2017 research paper on fleet management approaches using Rapyuta. The paper mentioned limitations around high availability, elasticity, and edge-proxy topology. Has the architecture evolved since then? How does the current production system handle those challenges?"

**Why Ask This:**
- Shows you did technical homework (read research papers!)
- Demonstrates historical understanding
- Opens discussion about current state vs research
- Positions you as someone who does deep research

---

## ⚡ SCALE & PERFORMANCE QUESTIONS

### **Q8: Testing Distributed Coordination at Scale**
> "What's the biggest challenge in testing PA-AMR fleet coordination? How do you validate multi-robot scenarios - simulation, staging, or Testing in Production?"

**Why Ask This:**
- Identifies testing pain points
- Opens discussion about TiP architecture (your solution)
- Shows understanding of scale challenges
- Connects to Scenario 2 prep (multi-robot coordination)

---

### **Q9: ROS2 Node Architecture & Compute Distribution**
> "How many ROS2 nodes typically run per PA-AMR robot? Which nodes are compute-intensive and which are latency-sensitive? How does that inform your cloud vs edge vs robot computation distribution?"

**Why Ask This:**
- Technical depth question
- Shows you understand distributed compute tradeoffs
- Opens discussion about testing different node types
- Identifies observability requirements (different nodes need different monitoring)

---

## 🔬 ADVANCED TECHNICAL QUESTIONS (Use If Deep Technical Discussion)

### **Q10: WebSocket Payload Format & API Versioning**
> "I noticed rapyuta.io uses WebSocket on port 9010 for cloud-robot communication. WebSocket is just the transport layer - what's the actual payload format? JSON, Protobuf, something custom? I ask because version control is critical for fleet deployments - if you update the cloud API but robots in the field are running older firmware, how do you ensure compatibility? Does the protocol support schema evolution, or do you version the entire API and maintain backward compatibility manually? Have you considered gRPC for built-in version compatibility through Protobuf field numbering?"

**Why Ask This:**
- Shows deep understanding (WebSocket ≠ payload format, just transport)
- Identifies **actual QA problem** (version mismatches in field deployments)
- Demonstrates knowledge of gRPC and modern microservices architecture
- Not criticism - acknowledges there are valid reasons for WebSocket (legacy, browser compatibility)
- Opens discussion about contract testing, schema evolution, API versioning strategy
- Shows you think about long-term maintainability and compatibility testing

---

### **Q11: LXC Container Architecture** (Optional Deep Dive)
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

### **Q12: Immutable Infrastructure & Fleet Consistency**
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

## 🚀 AI & FUTURE VISION QUESTIONS

### **Q13: AI-Powered Quality Vision**
> "I see AI transforming QA from reactive testing to proactive quality architecture - dynamic logging agents, automated log correlation, predictive quality. Where is Rapyuta on that journey? What excites you most about AI-powered quality engineering?"

**Why Ask This:**
- Positions your AI evangelist identity
- Assesses their vision vs your roadmap
- Opens discussion about future collaboration
- Shows forward-thinking mindset

---

### **Q14: Digital Twin & Simulation Architecture**
> "For testing multi-robot coordination, are you using digital twin concepts - maintaining a continuously corrected simulation that mirrors production? I read some recent research on using Gazebo or Isaac Sim for PA-AMR fleet validation. What's been your experience with simulation fidelity vs real-world behavior?"

**Why Ask This:**
- Shows you read background articles (digital twins)
- Connects to Scenario 3 prep (sim-to-real gap)
- Opens discussion about simulation testing strategy
- Demonstrates understanding of validation challenges

---

## 📋 QUESTIONS TO AVOID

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

## 🎯 RECOMMENDED QUESTION FLOW

**If you have 15 minutes for questions:**

**Start with:** Q1 (ROS2/ROS1 bridge) - shows deep homework
**Follow with:** Q2 (Fleet scale/WebSocket) - shows scalability thinking
**Then:** Q3 (Common failure modes) - identifies pain points you can solve
**If time:** Q5 (Logging extraction) - shows deep ROS2 understanding
**Close with:** Q13 (AI vision) - forward-looking, positions your value

**If you only have 10 minutes:**

**Start with:** Q1 (ROS2/ROS1 bridge)
**Follow with:** Q3 (Common failure modes)
**Close with:** Q13 (AI vision)

**If you only have 5 minutes:**

**Ask:** Q1 (ROS2/ROS1 bridge) - most important to understand architecture
**Ask:** Q3 (Common failure modes) - directly informs QA strategy

---

## 💡 Meta-Strategy

**Every question is also a statement:**
- "How do you correlate distributed logs?" = "I understand distributed observability challenges"
- "How does field data inform test strategy?" = "I think about field-driven testing"
- "Has the architecture evolved since 2017 paper?" = "I read your research publications"
- "What about reconnection storms?" = "I think about operational edge cases"

**The goal is NOT to:**
- Get all answers (some questions are conversation starters)
- Show off knowledge (humble curiosity)
- Stump the interviewer (collaborative exploration)

**The goal IS to:**
- Understand their architecture (inform your QA strategy)
- Demonstrate depth (architect-level thinking)
- Position yourself (AI-powered QA transformation)
- Open collaboration (you can help solve these challenges)

---

## 🎤 Delivery Tips

1. **Be genuinely curious** - these aren't "gotcha" questions, you really want to know
2. **Listen actively** - their answer might lead to better follow-up questions
3. **Connect to your experience** - "When I worked with ROS2 at Facebook AR, we faced..."
4. **Don't interrupt** - let them finish, then ask clarifying questions
5. **Take notes** - shows you value their insights

---

**Last Updated:** November 3, 2025 (Round 3 Prep)
**Purpose:** Strategic questions for Abhishek Sharma (PA-AMR Staff Engineer/Architect)
**Note:** Adapt based on conversation flow - don't force questions if topic already covered naturally
