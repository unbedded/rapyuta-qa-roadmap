# Sim-to-Real Uncertainty Quantification Demo

**Demonstrates continuous uncertainty quantification for robotics testing**

This project shows how to **measure real-world uncertainty** and use it to **calibrate simulation parameters** - closing the sim-to-real gap.

---

## 🎯 The Problem

Traditional robotics simulation assumes perfect execution:
- Motors perfectly achieve commanded velocity
- No wheel slip
- Perfect sensors
- No drift

**Reality is messier.** This causes the **sim-to-real gap** - tests pass in simulation but fail in real world.

---

## 💡 The Solution

**3-Step Approach:**

1. **Measure:** Run "ground truth" simulation with realistic disturbances (motor noise, wheel slip, sensor drift)
2. **Compare:** Run "digital twin" simulation with idealized model
3. **Learn:** Use Kalman filter to extract uncertainty (Q and R covariance matrices) showing how much reality differs from simulation

**Key Insight:** The Q and R matrices quantify the sim-to-real gap. Use these to:
- Calibrate simulation parameters to match reality
- Know if you're under-testing (sim too optimistic) or over-testing (sim too pessimistic)
- Adapt continuously as real systems age

---

## 🚀 Quick Start

### Installation

```bash
cd src/diff-drive-sim

# Install dependencies
pip install -r requirements.txt
```

### Run Demo

```bash
# Run demo (DEFAULT: random seed - different every time, best for demos!)
python demo.py

# Run with fixed seed (reproducible - same results every run)
python demo.py fixed

# Compare different noise levels
python demo.py compare
```

**Important QA Insight:**
- **Default mode (random):** Different results every run using system entropy. Best for demos - shows real variability! Good for exploring worst-case scenarios and Monte Carlo analysis.
- **Fixed mode (seed=42):** Reproducible results - same random sequence every run. Good for regression testing, debugging, and validation.
- **Real QA:** You'd run hundreds of random seeds to characterize the distribution of outcomes!

### Output

The demo generates:
- **PNG image** showing 4 plots:
  1. Trajectories (ground truth vs digital twin)
  2. Position error over time (divergence)
  3. Process noise (Q) evolution
  4. Measurement noise (R) evolution

- **Terminal output** with statistics:
  - Mean/max position error
  - Learned Q and R matrices

---

## 📊 What You'll See

### D-Shaped Course
The robot follows a D-shaped path:
- Straight segment (5m)
- Semicircle turn (radius 2.5m)
- Straight segment back

This tests both straight-line tracking and curved path following.

### Ground Truth vs Digital Twin
- **Blue solid line:** Ground truth (with realistic disturbances)
- **Red dashed line:** Digital twin (idealized)

The lines diverge over time - showing the sim-to-real gap!

### Learned Uncertainty
The Q and R plots show how the Kalman filter learns the real uncertainty:
- **Q (process noise):** Motion model uncertainty (motor noise, wheel slip)
- **R (measurement noise):** Sensor uncertainty (GPS noise, heading drift)

After ~2 seconds, **adaptive filtering** starts updating Q and R based on observed innovation (measurement residuals).

---

## 🔧 Project Structure

```
diff-drive-sim/
├── robots.py               # Differential drive kinematics
├── disturbances.py         # Realistic noise models
├── ground_truth_sim.py     # "Real world" simulation
├── digital_twin_sim.py     # Idealized simulation
├── path_generator.py       # D-shaped course
├── kalman_filter.py        # Extended Kalman Filter (extracts Q, R)
├── visualize.py            # Plotting
├── demo.py                 # Main demo script
├── requirements.txt        # Dependencies
└── README.md               # This file
```

---

## 🎓 Key Concepts

### Differential Drive Robot
- 2 wheels (left, right) with independent velocities
- Forward velocity: `v = (v_left + v_right) / 2`
- Angular velocity: `omega = (v_right - v_left) / wheelbase`

### Disturbances (Ground Truth)
1. **Motor noise:** Actual velocity varies ±5% from commanded
2. **Wheel slip:** Occasional slip (5% probability, retains 85% velocity)
3. **Sensor noise:** Position measurement ±2cm, heading ±0.002 rad
4. **Heading drift:** IMU/compass drift accumulates over time

### Kalman Filter
- **Predict:** Propagate state forward based on control input
- **Update:** Correct state estimate with noisy measurement
- **Innovation:** Difference between measurement and prediction
- **Q matrix:** Process noise covariance (motion model uncertainty)
- **R matrix:** Measurement noise covariance (sensor uncertainty)

### Adaptive Filtering
After initial transient (~2s), the filter adapts Q and R based on innovation statistics:
- If innovations are larger than expected → increase R (sensor noise underestimated)
- If prediction errors are large → increase Q (model uncertainty underestimated)

**This is the continuous calibration loop!**

---

## 🔬 Experiments to Try

### 1. Change Noise Level
```python
# In demo.py
results = run_demo(duration=30.0, noise_level='high')
```

Higher noise = larger sim-to-real gap = larger Q and R values learned.

### 2. Different Course
Edit `path_generator.py` to try:
- Figure-8 path (two circles)
- Square path (sharp turns)
- Random waypoints

### 3. Disable Adaptive Filtering
Comment out this line in `demo.py`:
```python
# kalman.adapt_covariances(window=20)
```

Q and R will stay at initial guesses - see how bad static parameters are!

### 4. Add More Disturbances
Edit `disturbances.py` to add:
- Battery voltage drop (motors slow down over time)
- Temperature effects (friction changes)
- Intermittent communication delays

---

## 📈 Interpreting Results

### Mean Position Error
- **< 5 cm:** Good sim-to-real alignment
- **5-10 cm:** Moderate divergence
- **> 10 cm:** Significant sim-to-real gap

### Q Matrix Values (Process Noise Covariance)
- **Small Q:** Motion model is accurate (or you're under-testing!)
- **Large Q:** Motion model has high uncertainty (realistic)
- **Q growing over time:** Adaptive filter learning real characteristics

### R Matrix Values (Measurement Noise Covariance)
- **Small R:** Sensors are accurate (or you're under-testing!)
- **Large R:** Sensors are noisy (realistic)
- **R changing after adaptation:** Filter learning true sensor characteristics

---

## 🎯 State Estimation Convergence

**The Kalman filter doesn't just extract Q and R - it also estimates the robot's true state!**

### What Gets Estimated
The filter estimates 4 state variables:
1. **x position** (m) - Robot's X coordinate
2. **y position** (m) - Robot's Y coordinate
3. **theta (heading)** (rad) - Robot's orientation
4. **v (velocity)** (m/s) - Robot's forward speed

### Convergence Behavior

**Initial Transient (0-2 seconds):**
- Filter starts with initial guess: `[0, 0, 0, 0]`
- Measurements are noisy (±5cm position, ±0.002 rad heading)
- State estimates "hunt" for true values
- Covariance P shrinks as confidence grows

**After Convergence (2-10 seconds):**
- State estimates track ground truth closely
- Innovation (measurement residual) becomes small
- Adaptive filtering refines Q and R based on innovation statistics
- Steady-state tracking with bounded error

**Typical Convergence Metrics:**
- **Position error:** Converges to ±2-5cm (limited by sensor noise)
- **Heading error:** Converges to ±0.002-0.005 rad
- **Velocity error:** Converges to ±0.05 m/s

---

## 🔬 Why Convergence Matters for QA

### 1. Validates the Filter is Working
If state estimates DON'T converge to ground truth:
- ❌ Q or R are badly miscalibrated
- ❌ Motion model doesn't match reality
- ❌ Sensors are worse than expected
- ❌ System identification failed

**Good convergence = filter correctly models the system!**

### 2. Quantifies Estimation Uncertainty
The covariance matrix P tells you confidence in state estimates:
- **Small P:** High confidence (filter converged)
- **Large P:** Low confidence (still converging or bad model)
- **P growing over time:** Filter diverging (BAD - indicates model mismatch)

### 3. Enables Boundary Value Testing
Once you know state estimation accuracy:
- Test at 3-sigma boundaries (99.7% confidence)
- Example: If position error is N(0, 5cm), test at ±15cm offset
- Design tests that stress worst-case state estimation scenarios

### 4. Supports Multi-Robot Coordination Testing
Rapyuta PA-AMR uses estimated states for:
- Collision avoidance (need accurate position estimates)
- Formation control (need accurate heading estimates)
- Fleet coordination (need accurate velocity estimates)

**Poor state estimation = coordination failures = deadlocks!**

---

## 📊 How to Visualize Convergence (Future Enhancement)

**Would add 3 additional plots to visualization:**

**Plot 5: State Estimate Convergence**
- X-axis: Time (s)
- Y-axis: State error (estimated - ground truth)
- 4 lines: position_x error, position_y error, heading error, velocity error
- Should converge to near-zero after ~2 seconds

**Plot 6: Innovation (Measurement Residual)**
- X-axis: Time (s)
- Y-axis: Innovation magnitude (m or rad)
- Shows `measurement - prediction` over time
- Should become small and zero-mean after convergence

**Plot 7: Covariance Trace (Total Uncertainty)**
- X-axis: Time (s)
- Y-axis: `trace(P)` (sum of diagonal elements)
- Shows total state uncertainty shrinking over time
- Should decrease rapidly initially, then plateau at steady-state

**Implementation note:** These would require logging additional data from `demo.py`:
```python
# In demo.py, add:
kalman_state_history = []  # Estimated state
ground_truth_history = []  # True state
innovation_history = []    # Measurement residuals
P_trace_history = []       # Covariance trace

# Then plot differences to show convergence
```

---

## 🔬 Rigorous Q and R Estimation (Advanced Topic)

**Current Implementation: Simplified Heuristic**

The `kalman_filter.py` code uses a simplified approach for learning Q and R:
- **R estimation:** `R = empirical_innovation_cov - H*P*H'` (theoretically sound)
- **Q estimation:** Heuristic based on innovation magnitude ratio (simplified)

This works for demos and initial prototyping, but **production systems need rigor**.

---

### Why Rigorous Q Estimation is Hard

**The Problem:**
- R can be directly estimated from innovation statistics (S = H*P*H' + R)
- Q affects P indirectly through prediction propagation
- **You can't separate Q from P without additional information**

**The Solution: Innovation Autocorrelation Analysis**

If Q and R are correctly tuned, the innovation sequence should be **white noise**:
- Zero mean: `E[innovation] = 0`
- Uncorrelated over time: `E[innovation(k) * innovation(k-lag)] = 0` for all `lag > 0`

If innovations are **correlated**, it means Q is underestimated (process model uncertainty too small).

---

### Method 1: Innovation Autocorrelation Test (Mehra 1970)

**Reference:** Mehra, R.K. (1970). "On the Identification of Variances and Adaptive Kalman Filtering." *IEEE Transactions on Automatic Control*.

**Algorithm:**

```python
def check_innovation_whiteness(innovation_history, max_lag=10):
    """
    Test if innovations are uncorrelated (white noise).

    Returns:
        autocorr: Array of autocorrelation coefficients
        is_white: True if innovations pass whiteness test
    """
    innovations = np.array(innovation_history)  # Shape: (N, 3)
    N = len(innovations)

    # Compute autocorrelation for each lag
    autocorr = []
    for lag in range(1, max_lag + 1):
        # Correlation between innovation(k) and innovation(k-lag)
        corr = np.corrcoef(
            innovations[lag:].flatten(),
            innovations[:-lag].flatten()
        )[0, 1]
        autocorr.append(corr)

    # Chi-squared test for whiteness
    # Under null hypothesis (white noise), autocorr ~ N(0, 1/sqrt(N))
    threshold = 1.96 / np.sqrt(N)  # 95% confidence
    is_white = all(abs(r) < threshold for r in autocorr)

    return autocorr, is_white

# Usage in adaptive loop
autocorr, is_white = check_innovation_whiteness(kalman.innovation_history)

if not is_white:
    # Innovations are correlated → Q is too small
    kalman.Q *= 1.1  # Increase process noise
else:
    # Innovations are white → Q is about right (or too large)
    # Use R estimation to fine-tune
```

**Interpretation:**
- **Positive autocorrelation:** Q underestimated (increase Q)
- **Negative autocorrelation:** Q overestimated (decrease Q)
- **Near-zero autocorrelation:** Q is well-tuned

---

### Method 2: Maximum Likelihood Estimation

**Reference:** Ljung, L. (1999). *System Identification: Theory for the User*.

**Idea:**
Choose Q and R to maximize the likelihood of observing the innovation sequence.

**Algorithm:**

```python
def likelihood(Q, R, innovation_history, H, P_history):
    """
    Compute log-likelihood of innovation sequence given Q and R.

    L = -0.5 * sum( log(det(S_k)) + innovation_k' * inv(S_k) * innovation_k )

    where S_k = H * P_k * H' + R
    """
    log_likelihood = 0

    for k, innovation in enumerate(innovation_history):
        P = P_history[k]
        S = H @ P @ H.T + R  # Innovation covariance

        # Avoid singular matrices
        S += 1e-6 * np.eye(S.shape[0])

        # Log-likelihood contribution
        log_likelihood -= 0.5 * np.log(np.linalg.det(S))
        log_likelihood -= 0.5 * innovation.T @ np.linalg.inv(S) @ innovation

    return log_likelihood

# Optimization loop
from scipy.optimize import minimize

def objective(params):
    # params = [Q_diag[0], Q_diag[1], Q_diag[2], Q_diag[3],
    #           R_diag[0], R_diag[1], R_diag[2]]
    Q = np.diag(params[:4])
    R = np.diag(params[4:])
    return -likelihood(Q, R, innovation_history, H, P_history)

result = minimize(objective, initial_guess, bounds=bounds)
optimal_Q = np.diag(result.x[:4])
optimal_R = np.diag(result.x[4:])
```

**Pros:**
- Theoretically optimal (finds true Q and R given data)
- Handles non-stationary systems

**Cons:**
- Computationally expensive (optimization required)
- Requires storing P history (memory intensive)
- Can get stuck in local minima

---

### Method 3: Residual-Based Adaptive Filtering

**Reference:** Myers, K.A. & Tapley, B.D. (1976). "Adaptive Sequential Estimation with Unknown Noise Statistics." *IEEE Transactions on Automatic Control*.

**Idea:**
Use both **innovation** (measurement residual) and **state prediction residual** to estimate Q.

```python
def adapt_Q_from_residuals(kalman, state_history, prediction_history):
    """
    Estimate Q from state prediction errors.

    Prediction residual: actual_state(k+1) - predicted_state(k+1|k)
    """
    residuals = []

    for k in range(len(state_history) - 1):
        # How far off was our prediction?
        prediction_error = state_history[k+1] - prediction_history[k+1]
        residuals.append(prediction_error)

    # Empirical covariance of prediction errors
    residual_cov = np.cov(np.array(residuals).T)

    # Q is related to residual covariance through state transition
    # Q ≈ residual_cov (simplified - rigorous approach uses F matrix)
    estimated_Q = residual_cov

    # Smooth update
    alpha = 0.05
    kalman.Q = (1 - alpha) * kalman.Q + alpha * estimated_Q
```

**Pros:**
- Directly uses prediction errors (not just innovations)
- More information than innovation alone

**Cons:**
- Requires knowing true state (not available in real systems!)
- Useful for sim-to-real calibration (ground truth sim provides "true" state)

---

### Recommended Production Approach

**Phase 1: Offline Calibration (Lab/Simulation)**
1. Collect data from real robot (or high-fidelity simulation)
2. Use **Maximum Likelihood** to find optimal Q and R
3. Validate with **innovation autocorrelation test**
4. Deploy these Q and R as initial values

**Phase 2: Online Adaptation (Field Deployment)**
1. Use **simplified heuristic** (current implementation) for slow drift
2. Periodically run **innovation whiteness test** to detect Q miscalibration
3. If whiteness fails, trigger Q re-tuning (increase/decrease based on correlation sign)
4. Log Q and R evolution for fleet-wide analysis

**Phase 3: Fleet Learning (Continuous Improvement)**
1. Aggregate Q and R estimates from 100+ robots
2. Identify distributions (mean, variance, outliers)
3. Use learned distributions for Monte Carlo testing
4. Update simulation parameters based on fleet data

---

### Process Noise Sources for Differential Drive

**Your insight was correct! Here are 11 sources of Q:**

**Motion Model Uncertainty:**
1. **Wheel diameter mismatch** - Left/right wheels not exactly same size
2. **Wheelbase uncertainty** - Distance between wheels varies with load
3. **Wheel slip** - Especially on smooth floors or during acceleration
4. **Floor friction variation** - Carpet vs tile vs concrete

**Actuator Uncertainty:**
5. **PID control errors** - Commanded velocity ≠ actual velocity
6. **Motor dead zones** - Threshold before motors engage
7. **Battery voltage drop** - Motors slow down as battery drains

**External Disturbances:**
8. **Collisions with obstacles** - Small bumps cause unmodeled accelerations
9. **Payload mass changes** - Inertia affects acceleration response
10. **Air resistance** - Negligible at low speeds, but exists

**Sensor-Induced Motion Uncertainty:**
11. **Time delays** - Control loop latency causes state evolution uncertainty

All of these contribute to **Q** (the process noise covariance).

---

## 🎯 Application to Real Robotics

### How This Helps Real QA
1. **Embed Kalman filters in production robots** (passive data collection)
2. **Log Q and R matrices** from real fleet operations
3. **Feed back into simulation:** Update sim parameters to match learned Q and R
4. **Continuous calibration:** As fleet ages, Q and R update automatically
5. **Quantify confidence:** Can answer "is our simulation accurate enough?"

### For Rapyuta PA-AMR
- Collect uncertainty data from 100-robot warehouse fleet
- Use learned distributions for boundary value testing (3-sigma events)
- Test heterogeneous fleets (70% nominal, 20% degraded, 10% edge-case)
- Validate graceful degradation (one outlier robot shouldn't deadlock fleet)

---

## 🚀 Next Steps

### Easy Enhancements
1. Add more disturbance types (battery drain, communication delays)
2. Implement different courses (figure-8, square, random)
3. Plot innovation statistics (show adaptive filtering in action)
4. Add multi-robot coordination (2+ robots, collision avoidance)

### Advanced Features
1. **Non-Gaussian noise:** Heavy-tailed distributions for outliers
2. **Bimodal distributions:** Intermittent failures (works perfectly OR fails badly)
3. **ROS2 integration:** Run as ROS2 nodes, publish to topics
4. **Gazebo integration:** Replace pure Python with actual physics engine
5. **Hardware-in-loop:** Use real robot encoders/IMU for ground truth

---

## 📚 References

### Concepts Used
- **Differential drive kinematics:** Standard unicycle model
- **Extended Kalman Filter:** Nonlinear state estimation
- **Adaptive filtering:** Online parameter estimation
- **Sim-to-real transfer:** Domain randomization, system identification

### Related Work
- "Sim-to-Real Transfer in Deep Reinforcement Learning for Robotics: a Survey"
- ISO 13849-1: Performance Levels for safety-critical systems
- Probabilistic Robotics (Thrun, Burgard, Fox)

---

## 👤 Author

**Spencer Barrett**
- Interview prep for Rapyuta Robotics QA Architect role
- Demonstrates sim-to-real uncertainty quantification approach

---

## 📝 License

Educational/demo purposes - feel free to use and modify!

---

## 🎉 Have Fun!

This is a **working demonstration** of a powerful concept. The code is simple (~500 lines total) but the insight is deep:

**Measure uncertainty from reality, use it to calibrate simulation, close the sim-to-real gap.**

Enjoy exploring! 🤖
