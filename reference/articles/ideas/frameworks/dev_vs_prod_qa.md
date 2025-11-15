# Development vs Production QA Framework

**Category:** Framework
**Tags:** #testing-in-production #modern-qa #architecture

## The Framework

Modern QA partitions into two complementary phases:

### Phase 1: Development QA (Pre-Production)
**Goal:** Build quality in + catch obvious issues early

**Activities:**
- Unit testing, integration testing, simulation
- Static analysis, code review, CI/CD gates
- Controlled, repeatable environments

**Strengths:** Fast feedback, cheap to fix, developer-friendly
**Limitations:** Can't replicate production complexity

### Phase 2: Production QA (Testing in Production - TiP)
**Goal:** Validate in real world + rapidly detect/fix issues

**Activities:**
- Feature flags (dark launches, gradual rollouts)
- Canary deployments (automated rollback)
- Robust observability (real-time monitoring)
- Chaos engineering (controlled failure injection)

**Strengths:** Real-world validation, scale testing, customer-specific configs
**Limitations:** Higher risk (requires architectural safety measures)

## Why It Matters

**For cloud robotics:**
- Can't simulate every warehouse environment
- Issues only appear at scale (50+ robots)
- Customer-specific configurations vary widely
- Time-to-market pressure demands rapid iteration

**Traditional thinking:** "Testing in production is reckless"
**Modern reality:** "Testing in production is mandatory - just make it safe"

## The Safety Architecture

Testing in Production requires:
1. **Feature management** (toggles, percentage rollouts)
2. **Observability stack** (metrics, logs, traces, AI-powered)
3. **Automated rollback** (health checks, metric thresholds)
4. **Deployment pipeline** (blue-green, canary, gradual traffic shifting)
5. **Incident response** (alerting, runbooks, post-mortems)

## The Meme

> "I don't always test my code, but when I do, I do it in production" 😄

Reference: `reference/TestInProduction.jpeg`

## Where Used

- When asked about testing approach for distributed systems
- Demonstrating modern QA thinking (not just "run tests before deploy")
- Showing architectural depth

## Connects To

- [[observability_imperative]] - Production QA requires observability
- [[testing_in_production]] - Detailed TiP techniques
- [[rapyuta_cloud_architecture]] - Why Rapyuta needs this
- [[ironman_reliability]] - IRONMAN applies to both phases

## Interview Usage

When asked "How would you test PA-AMR fleet system?":
> "I'd approach this in two phases. Phase 1: Development QA with simulation, unit tests, integration tests in staging. This catches obvious issues fast. But Phase 2 is critical: Production QA using feature flags to roll out to 1 robot → 5 robots → full fleet, with robust observability to detect issues instantly and automated rollback if metrics degrade. You can't simulate every warehouse configuration - you have to test in production safely."

---

**Source:** `reference/dev_vs_production_qa_framework.md`
**Last Updated:** Nov 1, 2025
