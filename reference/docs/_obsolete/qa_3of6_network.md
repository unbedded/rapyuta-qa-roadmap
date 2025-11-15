# Network Testing for Distributed Fleet Systems

**For Round 3 Interview with Abhishek Sharma - PA-AMR Architect**

---

## 🔌 The Challenge

**"How do you test network issues in a distributed fleet?"**

Network failures are one of the hardest things to test because they're:
- Non-deterministic (timing varies, intermittent failures)
- Compound at scale (20 robots = 20× communication complexity)
- Rarely binary (not just "up" or "down", but degraded performance)
- Hard to reproduce (flaky networks are the worst)

---

## 🎯 Four-Layer Testing Approach

### 1. Simulation Level - Software Fault Injection

**Tools:**
- **`tc` (Traffic Control)** - Linux built-in tool for network manipulation
- **`toxiproxy`** - Shopify's proxy for simulating network failures
- **`Comcast`** - Netflix's network fault injection tool
- **`iptables`** - Firewall rules to block specific traffic patterns
- **`netem` (Network Emulator)** - Part of tc, adds latency/loss/corruption

**What you can inject:**
```bash
# Add 100ms latency with 10ms jitter
tc qdisc add dev eth0 root netem delay 100ms 10ms

# Add 5% packet loss
tc qdisc add dev eth0 root netem loss 5%

# Throttle bandwidth to 1Mbps
tc qdisc add dev eth0 root tbf rate 1mbit burst 32kbit latency 400ms

# Combine: latency + packet loss + reordering
tc qdisc add dev eth0 root netem delay 50ms 10ms loss 2% reorder 25% 50%
```

**Using toxiproxy (more structured):**
```python
# Python example
from toxiproxy import Toxiproxy

proxy = Toxiproxy()
proxy.create(name="robot_comm", listen="0.0.0.0:8474", upstream="coordinator:8474")

# Add latency toxic
proxy.add_toxic(name="latency", type="latency", attributes={"latency": 1000})

# Add packet loss
proxy.add_toxic(name="loss", type="timeout", attributes={"timeout": 500})

# Test your system with degraded network
run_fleet_coordination_test()

# Remove toxics
proxy.destroy()
```

**Scenarios to test:**
- **Split-brain:** Zone A can't talk to Zone B (network partition)
- **Asymmetric failure:** Robot A → B works, but B → A fails
- **Gradual degradation:** Start at 0ms latency, slowly increase to 2000ms
- **Burst loss:** Lose 10 packets in a row, then perfect for 100 packets

---

### 2. HWIL Level - Physical Network Manipulation

**Setup:**
- Programmable network switches that can drop packets on command
- Hardware network emulators (WANem, Apposite Linktropy)
- VM-based emulators (GNS3, EVE-NG)
- Raspberry Pi as network bridge with tc rules

**Advantages over software injection:**
- Tests real hardware network stack (TCP retries, congestion control)
- Real robot behavior under degraded conditions
- Catches timing issues in real firmware

**Example setup:**
```
Robot 1 ----\
Robot 2 ------> [ Network Emulator ] ----> Fleet Coordinator
Robot 3 ----/       (Raspberry Pi)              (Cloud)
             - Can inject faults
             - Can monitor traffic
             - Can replay captures
```

**What HWIL catches that simulation misses:**
- TCP congestion control behavior
- Real WiFi contention (multiple robots on same AP)
- Firmware-level retry logic
- Buffer overflow under high load

---

### 3. Chaos Engineering - Production-Like Testing

**Not just binary failures - test degraded modes:**

```python
# Chaos engineering script
import random
import time

def chaos_network_injection(duration_seconds):
    """Randomly inject network faults during fleet operation"""

    scenarios = [
        ("high_latency", 0.1, lambda: inject_latency(500)),  # 10% chance
        ("packet_loss", 0.05, lambda: inject_loss(10)),       # 5% chance
        ("bandwidth_throttle", 0.03, lambda: throttle_bw(100)), # 3% chance
        ("partition", 0.01, lambda: partition_network()),     # 1% chance (rare!)
    ]

    end_time = time.time() + duration_seconds

    while time.time() < end_time:
        time.sleep(random.uniform(10, 60))  # Random interval

        scenario_name, probability, inject_fn = random.choice(scenarios)

        if random.random() < probability:
            print(f"Injecting {scenario_name}...")
            inject_fn()

            # Hold fault for random duration
            hold_time = random.uniform(5, 30)
            time.sleep(hold_time)

            print(f"Clearing {scenario_name}...")
            clear_all_faults()
```

**What to monitor during chaos tests:**
- Does task allocation retry correctly?
- Do robots replan routes when coordinator is unreachable?
- Does the fleet coordinator detect network partitions?
- How long until system recovers after fault clears?
- Are there cascading failures? (One network issue triggers robot failures)

**Key metrics:**
- Recovery time (fault cleared → system normal)
- Graceful degradation (system still functions at reduced capacity?)
- Data loss (any messages permanently lost?)
- State consistency (do robots and coordinator agree on world state?)

---

### 4. Field Data - Measure Real Network Behavior

**What to log from production fleet:**
```python
# Each robot logs network telemetry
network_telemetry = {
    'message_sent': {
        'timestamp': unix_timestamp,
        'destination': robot_id or 'coordinator',
        'message_type': 'heartbeat' | 'task_ack' | 'status_update',
        'payload_size_bytes': 1024,
    },
    'message_received': {
        'timestamp': unix_timestamp,
        'source': robot_id or 'coordinator',
        'round_trip_time_ms': 45.2,
    },
    'message_dropped': {
        'timestamp': unix_timestamp,
        'timeout_ms': 5000,
        'retry_count': 3,
    },
}

# Fleet coordinator logs
coordinator_network_telemetry = {
    'active_connections': 18,  # out of 20 robots
    'average_latency_ms': 32.5,
    'p99_latency_ms': 450.0,
    'messages_per_second': 125,
    'bandwidth_utilization_mbps': 2.3,
}
```

**Statistical analysis:**
```python
import numpy as np
from scipy import stats

# Analyze latency distribution
latencies = load_field_latencies()  # milliseconds

# Fit distribution (usually log-normal for network latency)
shape, loc, scale = stats.lognorm.fit(latencies)

print(f"Latency distribution: LogNormal(μ={loc}, σ={scale})")
print(f"Mean: {np.mean(latencies):.1f}ms")
print(f"P95: {np.percentile(latencies, 95):.1f}ms")
print(f"P99: {np.percentile(latencies, 99):.1f}ms")

# Feed back to simulation
simulation.set_network_latency(
    distribution='lognormal',
    mean=loc,
    std=scale,
    p99_cutoff=np.percentile(latencies, 99)
)
```

**Build realistic models:**
- **Latency:** Usually log-normal (μ=15ms, σ=25ms, fat tail to 500ms)
- **Packet loss:** Burst loss model (Gilbert-Elliott model)
- **Bandwidth:** Time-of-day dependent (warehouse shift changes)
- **Failures:** Exponential inter-arrival time for network partitions

---

## 🧪 Critical Test Scenarios

### Scenario 1: Heartbeat Timeout - False Death
```
Problem: Robot appears dead, but is just network-partitioned
Test: Inject 30-second network partition to single robot
Expected behavior:
  - Coordinator marks robot as "unreachable" (not "failed")
  - Tasks NOT reassigned immediately (grace period)
  - Robot continues current task autonomously
  - When network restores, robot re-registers
  - State reconciliation happens (robot reports what it did)
```

### Scenario 2: Task Assignment Race Condition
```
Problem: Two robots claim same task due to delayed ACK
Test:
  1. Coordinator sends task to Robot A
  2. Inject network delay on Robot A's ACK
  3. Coordinator times out, sends task to Robot B
  4. Robot A's ACK arrives (late)
Expected behavior:
  - Coordinator detects double-assignment
  - Uses timestamp/sequence number to resolve
  - One robot gets task, other gets cancellation
  - No task duplication in system
```

### Scenario 3: Coordinator Failover
```
Problem: Central coordinator loses network connection
Test: Partition coordinator from all robots for 60 seconds
Expected behavior:
  - Robots continue current tasks
  - No new task assignments during partition
  - Robots enter "autonomous mode" (finish task, return to safe zone)
  - When coordinator reconnects, it rebuilds state from robot reports
  - No data loss
```

### Scenario 4: Asymmetric Network Failure
```
Problem: Robot A can send to B, but B's replies don't reach A
Test: Use iptables to block only return traffic
Expected behavior:
  - Robot A detects missing ACKs
  - Falls back to broadcast or indirect routing
  - Or escalates to coordinator for conflict resolution
  - System doesn't deadlock waiting for response
```

### Scenario 5: Bandwidth Saturation (ROSBAG Upload)
```
Problem: PREACT experience - uploading video/ROSBAG saturates 5G link
Test: All 20 robots try to upload diagnostics simultaneously
Expected behavior:
  - Upload queue with prioritization (critical alerts first)
  - Bandwidth throttling to leave headroom for coordination messages
  - Upload can be paused if critical coordination needed
  - No coordination message loss due to upload traffic
```

---

## 📊 Test Matrix

| Latency | Packet Loss | Bandwidth | Partition Type | Duration | Priority |
|---------|-------------|-----------|----------------|----------|----------|
| 0ms     | 0%          | Full      | None           | Baseline | High     |
| 50ms    | 1%          | Full      | None           | 1 hour   | High     |
| 100ms   | 5%          | Full      | None           | 1 hour   | High     |
| 500ms   | 10%         | Full      | None           | 30 min   | Medium   |
| 2000ms  | 0%          | Full      | None           | 10 min   | Medium   |
| 50ms    | 0%          | 1Mbps     | None           | 30 min   | Medium   |
| 100ms   | 5%          | 100Kbps   | None           | 10 min   | Low      |
| Variable| 2%          | Full      | Single robot   | 5 min    | High     |
| Variable| 2%          | Full      | Zone-Zone      | 5 min    | High     |
| Variable| 2%          | Full      | Coordinator    | 2 min    | Critical |

**Prioritization based on FMEA/RPN:**
- Safety impact (can network failure cause collision?)
- Observability (will we detect the failure?)
- Occurrence (how likely in production?)

---

## 🔍 Observability During Network Tests

**Metrics to track:**

```python
network_health_dashboard = {
    # Real-time metrics
    'active_robots': 18,  # out of 20
    'average_latency': 45.2,  # ms
    'p99_latency': 450.0,  # ms (watch for spikes!)
    'packet_loss_rate': 0.02,  # 2%
    'messages_queued': 125,  # backlog building up?

    # Retry metrics
    'retry_count_per_minute': 8,
    'max_retries_before_success': 3,
    'messages_abandoned': 0,  # CRITICAL - should be zero!

    # State consistency
    'coordinator_robot_position_delta': 0.05,  # meters (should be small!)
    'stale_state_count': 2,  # robots with >10s old state
    'conflicting_task_assignments': 0,  # should be zero!

    # Recovery metrics
    'time_to_reconnect': 12.3,  # seconds
    'messages_replayed_on_reconnect': 45,
}
```

**Alerts to configure:**
- Latency P99 > 1000ms for 60 seconds
- Packet loss rate > 5% sustained
- Any robot disconnected > 30 seconds
- Message queue depth > 500 (backlog growing)
- State inconsistency detected (coordinator vs robot disagree)

---

## 💪 Your PREACT Experience Connection

> "At PREACT, we dealt with flaky 5G networks - the network didn't fail cleanly, it just got slow. This is harder to test than binary failures. We had to:
> - Log upload queue lengths (were ROSBAGs piling up?)
> - Monitor 5G signal strength correlation with upload failures
> - Implement adaptive quality - reduce video resolution when bandwidth drops
> - Test recovery after dead zones (tunnels, underground parking)
>
> The key lesson: Network testing isn't about simulating perfect outages, it's about testing graceful degradation under realistic messy conditions."

---

## 🔌 WebSocket vs MQTT for Fleet Communication

**Important distinction for rapyuta.io testing:**

### WebSocket
```
WebSocket = TCP-based (reliable, ordered delivery)
- NOT like UDP - it inherits TCP's reliability guarantees
- Ordered delivery (messages arrive in order)
- Automatic retransmission (lost packets are resent)
- Flow control (congestion management)

BUT: No built-in QoS levels
- If you send 100 messages and connection drops, no built-in way to resume
- Application must implement message acknowledgment if needed
```

**Use case:** Real-time dashboard updates (browser ↔ rapyuta.io cloud)
- Operator monitoring fleet status
- Real-time robot position updates on map
- Alert notifications

**Testing considerations:**
- Test WebSocket reconnection (what happens when connection drops?)
- Test message ordering (does dashboard show stale data after reconnect?)
- Test backpressure (can server keep up with 20 robots × 10 messages/sec?)

---

### MQTT (Likely used for robot ↔ cloud)
```
MQTT = Has explicit QoS levels on top of TCP

QoS 0 (At most once):  Fire and forget, may lose messages
QoS 1 (At least once): Guaranteed delivery, may duplicate
QoS 2 (Exactly once):  Guaranteed delivery, no duplicates (slowest)
```

**Use case:** Robot telemetry and command/control
- Robot status updates → cloud
- Task assignments → robot
- Emergency stop commands (use QoS 2!)

**Testing considerations:**
- Test QoS behavior: Does QoS 2 actually prevent duplicates?
- Test retained messages: Does new robot get last known state?
- Test last will & testament: Does cloud know when robot dies?

---

### ROS2 DDS (Alternative: Direct peer-to-peer)
```
ROS2 DDS = Can use UDP or TCP transport

UDP mode (default):
  - Best-effort delivery (like UDP)
  - Low latency
  - Good for high-frequency sensor data

TCP mode (reliable):
  - Guaranteed delivery (like TCP)
  - Higher latency
  - Good for commands, critical messages
```

**Use case:** Robot ↔ robot direct communication (if not going through cloud)
- Collision avoidance coordination
- Task handoff between nearby robots

---

## 🛠️ Recommended Tools Summary

| Tool | Use Case | Cost |
|------|----------|------|
| **tc (netem)** | Linux command-line, fast testing | Free |
| **toxiproxy** | Structured API-based fault injection | Free (open source) |
| **Comcast** | Netflix tool, good for chaos testing | Free (open source) |
| **iptables** | Low-level packet filtering | Free |
| **WANem** | Hardware emulator, realistic | $$ Hardware cost |
| **Wireshark** | Monitor actual traffic, debug | Free |
| **tcpdump** | Command-line packet capture | Free |
| **iperf3** | Bandwidth/latency measurement | Free |
| **MQTT broker** | Test MQTT QoS behavior | Free (Mosquitto) |

---

## 🎯 Key Interview Talking Points

1. **"Network failures compound at scale"** - 20 robots have 20× the communication complexity
2. **"Flaky networks are harder than binary failures"** - PREACT 5G experience
3. **"Test degraded modes, not just outages"** - High latency, intermittent drops
4. **"Measure field behavior, feed back to simulation"** - Continuous calibration applies to network too
5. **"Observability is critical"** - Silent network failures are the worst

**If asked about HWIL:** "HWIL for AMRs has limited value for *sensors*, but it's valuable for *network testing* - testing real TCP stack under load, WiFi contention, firmware retry logic."

---

**Bottom line:** Network testing is about systematically exploring the space between "perfect" and "completely broken" - because that's where real fleets operate.
