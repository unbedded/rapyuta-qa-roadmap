## 5. Analytical Thinking (5-10 min)

### **Expected: "How do you approach complex problems?"**

"I use systematic decomposition:

**1. Understand the problem:** What's the actual issue? What's the desired outcome? What are the constraints?

**2. Break it down:** Decompose complex problem into smaller, manageable pieces.

**3. Prioritize:** Which pieces are critical path? What can wait?

**4. Analyze trade-offs:** Every solution has costs and benefits - I evaluate them explicitly.

**5. Prototype/test:** Validate assumptions before committing to full solution.

**6. Iterate:** Use feedback to refine approach.

Example: When the DeepX fleet performance degraded, I didn't immediately start optimizing code. First, I measured (profiling), then isolated the bottleneck (ROS2 node graph), then validated the hypothesis (controlled tests), then implemented the fix, then tested thoroughly before deployment. This systematic approach led to 87.5% improvement."

### **Expected: "How do you handle disagreements about quality vs speed?"**

"Rapyuta's mission and values guide my approach here - especially empathy. Yes, we need to be fearless and driven to meet deadlines. But in the context of empathy, I have to advocate for the operators using these robots and the customers relying on them.

**My approach is data-driven and methodical:**

**1. Quantify the risk:** What's the actual impact? Is this a safety issue? Performance degradation? User frustration? I use data - not opinions - to frame the conversation.

**2. Understand business context:** What's the urgency? What's the deployment scale? **Is this a quick demo for one customer or getting installed into 100 field locations?** Cost of delay vs cost of failure changes dramatically with scale.

**3. Propose alternatives:**
- Can we reduce scope instead of reducing quality?
- Can we do staged rollout with monitoring?
- Can we automate critical tests to buy time?

**4. Make hard decisions with methodology:** Use FMEA's RPN (Risk Priority Number): **Severity × Occurrence × Detection**. A bad bug you can't observe could live in the system causing chaos for a long time - detection matters! This removes emotion from the debate.

**5. Advocate for empathy:** As QA, I represent users who aren't in the room. If shipping this will frustrate operators or cause robot failures that impact their work, I have to push back - but with data.

**6. Be pragmatic:** Not everything needs 100% testing. Safety-critical? No shortcuts. Non-critical feature? Risk-based prioritization.

**Example using RPN:**
- Bug A: Robot crashes on startup - **showstopper** (severity=10), rare (2), easy to detect (2) → RPN = 40 → Must fix, but you'll catch it fast
- Bug B: Robot occasionally drops items - **workaround exists** (operator can retry, severity=5), common (8), hard to detect (9) → RPN = 360 → **HIGHER PRIORITY!** Operators frustrated but won't report as "broken"
- Bug C: UI cosmetic issue - **full workaround** (severity=2), constant (10), obvious (1) → RPN = 20 → Ship it, fix later

**Key question for severity: Can the user work around it or is it a showstopper?** This factors directly into empathy - understanding operator impact.

**Business context changes everything:**
- **Demo for 1 customer next week:** Bug B (drops items) might be acceptable with monitoring - we can watch for issues and hot-patch if needed
- **Deploying to 100 field locations:** Bug B is CRITICAL - you can't monitor 100 sites 24/7, and frustrated operators at scale means business impact. Must fix before deployment.

**Example from experience:** My V-model experience taught me shortcuts in testing cost more later. For TÜV certification, no compromises - systematic validation required. But for non-safety features, we were pragmatic about coverage levels based on RPN analysis.

The key is being **fearless in advocating for quality** while being **driven by data and methodology**, not just gut feeling. That's empathy in action - understanding the impact on real people using our robots."

---
