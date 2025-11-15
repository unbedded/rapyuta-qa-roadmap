# CI/CD Integration for QA - Round 2 Reference

**Purpose:** Quick reference for CI/CD questions in Jean-Noel interview (and foundation for Abhishek Round 3)

**Date:** November 3, 2025 (Interview Day)

---

## 🎯 Core Principle: COPY EXACT ENVIRONMENT

> **"Test in the SAME container that ships to production"**

**Why it matters:**
- ✅ Eliminates "works on my machine" problems
- ✅ Exact OS, libraries, dependencies, versions
- ✅ High confidence: tests pass → production works

**How it works:**
1. Build production Docker container with all dependencies
2. Push to private registry (AWS ECR)
3. CI pulls SAME container for testing
4. Customer robots run SAME container
5. **Zero drift** between test and production environments

---

## 🏗️ Infrastructure Options: GitHub Actions vs Jenkins

### **GitHub Actions (Cloud-Based)**

**What you get:**
- GitHub provides Ubuntu VMs in their cloud (Microsoft Azure data centers)
- **Zero infrastructure management** - GitHub handles everything
- **Free tier:** 2,000 minutes/month for private repos
- **Paid:** $0.48/hour for Linux builds

**What you CAN test (software-only):**
```yaml
runs-on: ubuntu-latest
container: rapyuta/pa-amr:v1.2.3  # Pull from AWS ECR
```
- ✅ Unit tests (pure software logic)
- ✅ API tests (HTTP requests/responses)
- ✅ Simulation (Gazebo, Isaac Sim - 100% software)
- ✅ ROSBAG replay (recorded sensor data)
- ✅ Linting, formatting, type checking

**What you CANNOT test:**
- ❌ Real motors, sensors, robots
- ❌ Environmental chambers (temperature, humidity)
- ❌ GPU-accelerated tests (no NVIDIA GPU available)
- ❌ ARM architecture (only x86_64)
- ❌ Internal network resources (private databases, APIs)
- ❌ Large test data (> 100 GB - slow download from S3)
- ❌ Tests > 6 hours (hard limit)

---

### **Jenkins (Self-Hosted Build Server)**

**What you need:**
- **Jenkins server** - Schedules jobs, manages queue (can be in cloud)
- **Jenkins agents** - Physical machines in your lab that run actual tests
- **Your responsibility** - Updates, security, capacity planning

**Infrastructure:**
```
┌─────────────────────────────────────────┐
│  Jenkins Server (orchestration)         │
│  - Can be in cloud or on-premises       │
│  - Schedules jobs, displays results     │
└─────────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────────┐
│  Jenkins Agent (LOCAL - Tokyo lab)      │
│  - Physical machine in your office      │
│  - Connected to:                        │
│    • Test robot (USB/Ethernet)          │
│    • Environmental chamber (RS-232)     │
│    • LiDAR, cameras (USB)               │
│    • WiFi testbed (local network)       │
│    • NAS with 500 GB ROSBAG data        │
└─────────────────────────────────────────┘
```

**What you CAN test (software + hardware):**
- ✅ Everything GitHub Actions can do
- ✅ **Hardware-in-Loop (HWIL)** - Real robots, sensors, motors
- ✅ **Environmental testing** - Temperature chambers, humidity
- ✅ **GPU testing** - NVIDIA RTX for Isaac Sim, perception
- ✅ **Custom architecture** - ARM (Jetson), real-time Linux
- ✅ **Internal network** - Private databases, APIs behind firewall
- ✅ **Large test data** - 500 GB ROSBAGs on local NAS (instant access)
- ✅ **Unlimited duration** - 24-hour burn-in tests

---

## 📊 Decision Matrix: When to Use What

| Requirement | GitHub Actions | Jenkins | Winner |
|-------------|---------------|---------|---------|
| **Fast setup** | ✅ Minutes | ❌ Days/weeks | GitHub |
| **Zero maintenance** | ✅ GitHub manages | ❌ You manage | GitHub |
| **Unit/API tests** | ✅ Perfect | ✅ Works | GitHub (free) |
| **Simulation only** | ✅ Perfect | ✅ Works | GitHub (free) |
| **HWIL** | ❌ Impossible | ✅ Required | **Jenkins** |
| **Build > 6 hours** | ❌ Hard limit | ✅ Unlimited | **Jenkins** |
| **GPU required** | ❌ No GPU | ✅ NVIDIA RTX | **Jenkins** |
| **ARM architecture** | ❌ x86 only | ✅ Any arch | **Jenkins** |
| **Internal network** | ❌ Public cloud | ✅ Private | **Jenkins** |
| **Large test data (500GB)** | ❌ Slow download | ✅ Local NAS | **Jenkins** |
| **Security/compliance** | ❌ 3rd party | ✅ Your control | **Jenkins** |
| **Cost (< 100 hrs/mo)** | ✅ Free/cheap | ❌ More $ | GitHub |
| **Cost (> 500 hrs/mo)** | ❌ Expensive | ✅ Cheaper | **Jenkins** |

---

## 💰 When to Justify Jenkins Overhead

**Use Jenkins when you need ANY of these:**

### 1. **Hardware-in-Loop (HWIL)** 🔴 CRITICAL
- Real robots, sensors, motors, environmental chambers
- **No alternative** - cloud CI cannot do this

### 2. **GPU Requirements**
- Isaac Sim (NVIDIA robotics simulator)
- Camera-based perception testing with CUDA
- ML model inference validation
- Realistic sensor rendering

### 3. **Custom Architecture**
- ARM processors (NVIDIA Jetson, Raspberry Pi)
- Real-time Linux kernel for robotics
- Custom OS builds (Yocto, Buildroot)

### 4. **Large Test Data (> 100 GB)**
- 500 GB ROSBAG collections from field
- HD warehouse maps, 3D point clouds
- Thousands of camera images for perception
- **Jenkins:** Local NAS = instant access
- **GitHub:** Download from S3 = 30 min overhead per build

### 5. **Internal Network Access**
- Private databases (staging replica)
- Internal APIs behind firewall
- Customer-specific environments (VPN to warehouse)
- Hardware devices on private network

### 6. **Security/Compliance**
- Code cannot leave your network
- Data sovereignty (Japan data laws, GDPR)
- Customer contract restrictions
- Defense/healthcare compliance

### 7. **Build Time > 6 Hours**
- GitHub Actions: 6 hour max per job
- Jenkins: Unlimited (24-hour burn-in tests)

### 8. **Cost at Scale**
- **GitHub Actions:** $0.48/hour
- **Jenkins (reserved EC2):** $0.40/hour
- **Break-even:** ~100 build-hours/month
- **At 500+ hours/month:** Jenkins is cheaper AND gives HWIL

### 9. **High Concurrency**
- GitHub Actions free tier: 20 concurrent jobs max
- Jenkins: YOU control capacity (add more agents as team grows)

### 10. **Enterprise Integration**
- Existing Jenkins infrastructure
- LDAP/Active Directory authentication
- Internal monitoring (Prometheus, Grafana)
- Custom reporting dashboards

---

## 🎯 Rapyuta's Likely Setup: Hybrid Architecture

```
┌──────────────────────────────────────────────────────┐
│         GITHUB ACTIONS (Every PR, Fast Feedback)     │
│  runs-on: ubuntu-latest                              │
│  container: 123456789.dkr.ecr.us-west-2.amazonaws.com/rapyuta/pa-amr:latest
│                                                       │
│  ✅ Unit tests (< 1 min)                             │
│  ✅ API tests (< 5 min)                              │
│  ✅ Gazebo simulation (< 10 min)                     │
│  ✅ ROSBAG replay (< 10 min)                         │
│  ✅ Lint, format, type check                         │
│                                                       │
│  Triggers: Every push, every PR                      │
│  Cost: FREE (under 2000 min/month)                   │
└──────────────────────────────────────────────────────┘
                         ↓ (if passes)
┌──────────────────────────────────────────────────────┐
│         JENKINS (Nightly, Pre-Release, HWIL)         │
│  agent: { label 'hwil-testbed-tokyo' }              │
│  container: rapyuta/pa-amr:latest  # SAME IMAGE     │
│                                                       │
│  ✅ HWIL with real robots (2 hours)                  │
│  ✅ GPU-based Isaac Sim (4 hours)                    │
│  ✅ Environmental testing (8 hours)                  │
│  ✅ 500 GB ROSBAG regression (4 hours)               │
│  ✅ ARM/Jetson architecture tests (2 hours)          │
│  ✅ Long-duration burn-in (24 hours)                 │
│                                                       │
│  Triggers: Nightly (2 AM), pre-release, on-demand   │
│  Cost: 3x build agents @ $400/mo = $1,200/month     │
└──────────────────────────────────────────────────────┘
```

**Why hybrid:**
- **Fast feedback** from GitHub Actions (minutes)
- **Comprehensive validation** from Jenkins (hours/days)
- **Cost-effective** (free tier for frequent checks, Jenkins for deep validation)
- **Best of both worlds** (cloud convenience + local hardware access)

---

## 🐳 Container Registry: Where Images Live

### **Options:**

#### 1. **Docker Hub (Public Registry)**
```yaml
container: ros:humble  # Shorthand for docker.io/library/ros:humble
```
- **Location:** docker.io (Docker's public cloud)
- **Free for public images**
- **Good for:** Open source, standard software (ROS, Ubuntu, Python)

#### 2. **AWS ECR (Private Registry)** 🔒 RECOMMENDED
```yaml
container: 123456789.dkr.ecr.us-west-2.amazonaws.com/rapyuta/pa-amr:v1.2.3
```
- **Location:** Your AWS account
- **Private** - only your team can access
- **Good for:** Company's custom production images
- **Cost:** Pay per GB stored + bandwidth

#### 3. **GitHub Container Registry (GHCR)**
```yaml
container: ghcr.io/rapyuta-robotics/pa-amr:latest
```
- **Location:** GitHub's container registry
- **Good for:** Keeping code + containers in same place

---

## 🔄 How Copy Exact Environment Works

### **Step 1: Build Production Container**
```dockerfile
# Dockerfile - defines production environment
FROM ros:humble                           # Ubuntu 22.04 + ROS2 Humble
RUN apt-get update && apt-get install -y \
    ros-humble-navigation2 \
    ros-humble-gazebo-ros-pkgs \
    python3-pytest
COPY ./pa-amr /opt/pa-amr                # Your robot code
WORKDIR /opt/pa-amr
RUN colcon build                          # Build ROS2 packages
CMD ["ros2", "launch", "pa_amr", "robot.launch.py"]
```

### **Step 2: Push to Private Registry**
```bash
# Build with version tag
docker build -t rapyuta/pa-amr:v1.2.3 .

# Tag for AWS ECR
docker tag rapyuta/pa-amr:v1.2.3 \
  123456789.dkr.ecr.us-west-2.amazonaws.com/rapyuta/pa-amr:v1.2.3

# Push to registry
docker push 123456789.dkr.ecr.us-west-2.amazonaws.com/rapyuta/pa-amr:v1.2.3
```

### **Step 3: Test in SAME Container (GitHub Actions)**
```yaml
# .github/workflows/ci.yml
jobs:
  test:
    runs-on: ubuntu-latest
    container: 123456789.dkr.ecr.us-west-2.amazonaws.com/rapyuta/pa-amr:v1.2.3
    # ↑ EXACT SAME IMAGE that ships to production
    steps:
      - uses: actions/checkout@v4
      - name: Run unit tests
        run: colcon test
      - name: Run API tests
        run: pytest tests/api/
```

### **Step 4: Test in SAME Container (Jenkins HWIL)**
```groovy
// Jenkinsfile
pipeline {
  agent {
    docker {
      image '123456789.dkr.ecr.us-west-2.amazonaws.com/rapyuta/pa-amr:v1.2.3'
      args '--device=/dev/ttyUSB0 --gpus all'  # Access robot hardware + GPU
    }
  }
  stages {
    stage('HWIL Test') {
      steps {
        sh 'python test_motor_control.py --robot-ip=192.168.1.100'
      }
    }
  }
}
```

### **Step 5: Deploy to Customer (SAME Container)**
```bash
# On customer's robot
docker pull 123456789.dkr.ecr.us-west-2.amazonaws.com/rapyuta/pa-amr:v1.2.3
docker run --network host --privileged \
  123456789.dkr.ecr.us-west-2.amazonaws.com/rapyuta/pa-amr:v1.2.3
```

**RESULT:**
- ✅ CI tests ran in `rapyuta/pa-amr:v1.2.3`
- ✅ Jenkins HWIL ran in `rapyuta/pa-amr:v1.2.3`
- ✅ Customer robot runs `rapyuta/pa-amr:v1.2.3`
- ✅ **ZERO environment drift**

---

## 🌙 Nightly Builds: How They Work

### **GitHub Actions Nightly:**
```yaml
name: Nightly Regression
on:
  schedule:
    - cron: '0 2 * * *'  # 2 AM UTC every night
jobs:
  nightly:
    runs-on: ubuntu-latest
    container: rapyuta/pa-amr:latest
    steps:
      - name: Download ROSBAG test data from S3
        run: aws s3 sync s3://rapyuta-test-data/rosba
gs/ ./rosba
gs/
      - name: Run full regression suite
        run: pytest tests/regression/ --full-suite --timeout=7200
      - name: Upload results to dashboard
        if: always()
        run: |
          pytest --junit-xml=results.xml
          curl -X POST https://qa-dashboard.rapyuta.io/api/results \
            -F "file=@results.xml"
```

**What happens:**
1. **2 AM UTC** - GitHub cron trigger fires
2. **GitHub spins up VM** (their cloud)
3. **Downloads container** from AWS ECR
4. **Downloads test data** from S3 (ROSBAGs)
5. **Runs 1000+ tests** (2-4 hours)
6. **Posts results** to QA dashboard
7. **Destroys VM** (you only pay for those 4 hours)

**No dedicated "build machine" needed** - GitHub provides it on-demand!

---

### **Jenkins Nightly (for HWIL):**
```groovy
// Jenkinsfile
pipeline {
  triggers {
    cron('0 2 * * *')  # 2 AM every night
  }
  agent {
    label 'hwil-testbed-tokyo'  # Physical machine in Tokyo lab
  }
  stages {
    stage('Download ROSBAGs') {
      steps {
        sh 'aws s3 sync s3://test-data/rosba
gs/ /mnt/nas/rosba
gs/'
        // ↑ Syncs to local NAS once, then reused (fast)
      }
    }
    stage('Nightly HWIL Regression') {
      steps {
        sh '''
          for bag in /mnt/nas/rosba
gs/*.bag; do
            ros2 bag play $bag &
            pytest tests/regression/ --bag=$bag --timeout=600
          done
        '''
      }
    }
    stage('Environmental Chamber') {
      steps {
        sh 'python hwil_tests/environmental.py --temp=-10:40 --humidity=10:90'
      }
    }
  }
  post {
    always {
      junit 'test-results/*.xml'
      publishHTML([reportDir: 'test-results', reportName: 'HWIL Report'])
    }
  }
}
```

---

## 📋 Quality Gates: Progressive Validation

### **Your movie_db_qa Pipeline (Example):**
```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5

      # Gate 1: Fast formatting check (10 seconds)
      - name: Ruff Format
        run: ruff format --check

      # Gate 2: Linting (30 seconds)
      - name: Ruff Lint
        run: ruff check

      # Gate 3: Type checking (1 minute)
      - name: Mypy
        run: mypy .

      # Gate 4: Unit tests (2 minutes)
      - name: Pytest
        run: pytest -q
```

**Why this order:**
1. **Fast checks first** - Fail fast principle
2. **No point running tests if code doesn't even lint**
3. **Each gate validates different quality aspect:**
   - Format: Code style consistency
   - Lint: Code quality (unused vars, complexity)
   - Type check: Type safety
   - Tests: Functional correctness

---

### **ROS2 Pipeline (Progressive):**
```yaml
jobs:
  unit-tests:
    runs-on: ubuntu-latest
    container: ros:humble
    steps:
      - name: Build ROS2 workspace
        run: colcon build
      - name: Run unit tests (FAST - 5 min)
        run: colcon test

  integration-tests:
    needs: unit-tests  # Only run if unit tests pass
    runs-on: ubuntu-latest
    container: ros:humble
    steps:
      - name: Launch Gazebo
        run: ros2 launch my_robot gazebo.launch.py &
      - name: Run integration tests (MEDIUM - 30 min)
        run: pytest tests/integration/

  hwil-tests:
    needs: integration-tests  # Only run if integration passes
    runs-on: self-hosted
    labels: [hwil-testbed]
    steps:
      - name: Run HWIL tests (SLOW - 2 hours)
        run: pytest tests/hwil/ --robot-ip=192.168.1.100
```

**Benefits:**
- ✅ Unit tests fail fast (5 min) → Don't waste 2 hours on HWIL
- ✅ Integration tests validate software logic → Before expensive hardware tests
- ✅ HWIL only runs when software is known good → Maximizes hardware utilization

---

## 🔥 Flaky Test Handling (From Top 1% Article)

**Principle:** "One flaky test in CI destroys entire QA team credibility"

### **Strategy:**

#### **1. Disable Immediately**
```yaml
- name: Critical Tests (BLOCKING)
  run: pytest tests/critical/

- name: Flaky Tests (NON-BLOCKING)
  run: pytest tests/flaky/ || true
  continue-on-error: true
```

#### **2. Root Cause Analysis**
- Is it timing? (race condition, sleep-based waits)
- External dependency? (network timeout, 3rd party API)
- Test data pollution? (tests interfering with each other)
- Environment issue? (works locally, fails in CI)

#### **3. Architect It Out**
- Mock unstable dependencies
- Control test data (fixtures, factories)
- Avoid sleep-based waits (use proper synchronization)
- Implement retries with exponential backoff (for genuinely intermittent conditions)
- Separate flaky UI tests from reliable API tests

#### **4. Track & Report**
```yaml
- name: Report flaky tests
  if: always()
  run: |
    # Generate flaky test dashboard
    pytest --json-report=flaky-tests.json
    # Update FMEA dashboard with RPN exposure
    python scripts/update_fmea_dashboard.py
    # Create Jira ticket for each flaky test
    python scripts/create_jira_for_flaky.py
```

**Dashboard shows:**
- Number of disabled tests
- FMEA RPN exposure (risk we're accepting)
- Age of each flaky test (how long has it been broken?)
- Assigned owner (who's fixing it?)

**Rule:** Either fix root cause or REMOVE test - no permanent flaky tests

---

## 💬 Interview Talking Points

### **When asked: "How do you integrate testing into CI/CD?"**

**Your answer (60 seconds):**
> "I use a layered approach. In movie_db_qa, I built a GitHub Actions pipeline with progressive quality gates - format check, linting, type checking, then tests. Fast checks first to fail fast.
>
> For Rapyuta's PA-AMR, I'd extend this: GitHub Actions for fast PR feedback - unit tests, API tests, Gazebo simulation. All run in containers pulled from AWS ECR, ensuring we test in the COPY EXACT environment that ships to production.
>
> For Hardware-in-Loop, GPU testing, and large ROSBAG datasets, I'd use Jenkins with local agents in Tokyo lab. Nightly builds run full HWIL suite with real robots and environmental chambers.
>
> Key principle: Progressive validation. Unit tests pass in 5 minutes → Integration in 30 minutes → HWIL in 2 hours. Fail fast at each layer."

---

### **When asked: "How do you handle flaky tests in CI?"**

**Your answer (45 seconds):**
> "If a test is flaky, I disable it immediately - mark it non-blocking with `continue-on-error: true`. But I don't stop there.
>
> Root cause it: Is it timing? External dependency? Test data pollution? Then architect the flakiness out - mock unstable dependencies, control test data, avoid sleep-based waits, implement proper synchronization.
>
> At movie_db_qa, I used Playwright's auto-waiting instead of hardcoded sleeps. At Facebook AR, we used ROSBAGs for deterministic replay - same inputs, same outputs, every time.
>
> And critically - track disabled tests in a dashboard showing FMEA RPN exposure, so leadership knows the risk. As the Top 1% article says: 'One flaky test destroys entire QA team credibility.'"

---

### **When asked: "Why would we use Jenkins instead of GitHub Actions?"**

**Your answer (60 seconds):**
> "GitHub Actions is perfect for fast feedback - unit tests, API tests, simulation. Zero maintenance, runs in seconds.
>
> But for PA-AMR, we need Jenkins for four critical cases:
>
> **One:** Hardware-in-Loop - real robots, sensors, environmental chambers. Can't do that in cloud.
>
> **Two:** GPU testing - Isaac Sim and perception validation need NVIDIA RTX. GitHub Actions has no GPU.
>
> **Three:** Large test data - if we have 500 GB of ROSBAG regression data, downloading from S3 to GitHub Actions every build is slow. Jenkins with local NAS gives instant access.
>
> **Four:** Target architecture - if PA-AMR runs on NVIDIA Jetson (ARM + CUDA), we need to test on actual hardware, not x86 simulation.
>
> I'd use BOTH: GitHub Actions for fast PR checks, Jenkins for nightly HWIL and pre-release validation."

---

## 🎯 Key Concepts to Internalize

### **1. Copy Exact Environment**
- Test in SAME container that ships to production
- Eliminates environment drift
- High confidence in CI results

### **2. Progressive Validation (Testing Pyramid)**
- Unit (fast) → Integration (medium) → System (slow) → HWIL (very slow)
- Fail fast at each layer
- Don't waste expensive hardware tests if unit tests fail

### **3. Fast Feedback Loop**
- GitHub Actions: < 10 minutes for PR checks
- Developers get immediate feedback
- Broken code doesn't block entire team

### **4. Comprehensive Validation**
- Jenkins nightly: Full HWIL, environmental, long-duration
- Catches hardware issues, edge cases, environmental failures
- Before field deployment

### **5. Flaky Tests = Broken Tests**
- Disable immediately
- Root cause and fix
- Track disabled tests with FMEA RPN exposure
- One flaky test destroys CI credibility

### **6. Cloud + Local Hybrid**
- Cloud (GitHub Actions): Fast, cheap, zero maintenance
- Local (Jenkins): HWIL, GPU, large data, custom hardware
- Best of both worlds

---

**Status:** ✅ COMPLETE - CI/CD knowledge captured and interview-ready

**Last Updated:** November 3, 2025 (Interview Day - 2 hours before!)

**Next Step:** Generate PDF and practice talking points OUT LOUD
