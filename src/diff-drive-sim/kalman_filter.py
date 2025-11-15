"""
Extended Kalman Filter
=======================

Estimates robot state and quantifies uncertainty.

KEY INSIGHT: The Q and R covariance matrices tell us how much
uncertainty exists in reality. We can use these to calibrate
the digital twin simulation!
"""

import numpy as np


class ExtendedKalmanFilter:
    """
    Extended Kalman Filter for differential drive robot.

    State vector: [x, y, theta, v]
    - x, y: Position (m)
    - theta: Heading (rad)
    - v: Linear velocity (m/s)

    This filter serves two purposes:
    1. Estimate robot state from noisy measurements
    2. **Extract uncertainty parameters (Q, R) from real data**
    """

    def __init__(self):
        """Initialize EKF with initial guesses for Q and R."""
        # State estimate: [x, y, theta, v]
        self.x = np.array([0.0, 0.0, 0.0, 0.0])

        # State covariance (confidence in state estimate)
        self.P = np.eye(4) * 0.1

        # Process noise covariance (Q) - initially guessed
        # This represents uncertainty in our motion model
        self.Q = np.diag([0.01, 0.01, 0.005, 0.05])

        # Measurement noise covariance (R) - initially guessed
        # This represents sensor noise
        self.R = np.diag([0.05, 0.05, 0.02])

        # Innovation (measurement residual) for diagnostics
        self.innovation = np.zeros(3)
        self.innovation_history = []

        # Wheelbase for model
        self.wheelbase = 0.5

    def predict(self, v_left, v_right, dt):
        """
        Prediction step: Propagate state forward based on control input.

        Args:
            v_left: Left wheel velocity (m/s)
            v_right: Right wheel velocity (m/s)
            dt: Time step (s)
        """
        # Extract current state
        x, y, theta, v = self.x

        # Compute velocities
        v_new = (v_left + v_right) / 2.0
        omega = (v_right - v_left) / self.wheelbase

        # State transition (nonlinear)
        x_new = x + v_new * np.cos(theta) * dt
        y_new = y + v_new * np.sin(theta) * dt
        theta_new = theta + omega * dt
        theta_new = np.arctan2(np.sin(theta_new), np.cos(theta_new))  # Wrap

        # Update state
        self.x = np.array([x_new, y_new, theta_new, v_new])

        # Linearized state transition (Jacobian)
        F = np.array([
            [1, 0, -v_new * np.sin(theta) * dt, np.cos(theta) * dt],
            [0, 1,  v_new * np.cos(theta) * dt, np.sin(theta) * dt],
            [0, 0, 1, 0],
            [0, 0, 0, 1]
        ])

        # Covariance prediction
        self.P = F @ self.P @ F.T + self.Q

    def update(self, measurement):
        """
        Update step: Correct state estimate with measurement.

        Args:
            measurement: np.array([x_measured, y_measured, theta_measured])
        """
        # Measurement model: H maps state to measurements
        # We measure x, y, theta (but not v directly)
        H = np.array([
            [1, 0, 0, 0],  # x
            [0, 1, 0, 0],  # y
            [0, 0, 1, 0],  # theta
        ])

        # Predicted measurement
        z_pred = H @ self.x

        # Innovation (difference between measurement and prediction)
        self.innovation = measurement - z_pred

        # CRITICAL: Wrap heading innovation to [-π, π]
        # Without this, innovations can be 6 rad when they should be 0.02 rad!
        # This causes adaptive filter to grossly overestimate heading noise
        self.innovation[2] = np.arctan2(np.sin(self.innovation[2]), np.cos(self.innovation[2]))

        self.innovation_history.append(self.innovation.copy())

        # Innovation covariance
        S = H @ self.P @ H.T + self.R

        # Kalman gain
        K = self.P @ H.T @ np.linalg.inv(S)

        # State update
        self.x = self.x + K @ self.innovation

        # Covariance update
        I = np.eye(4)
        self.P = (I - K @ H) @ self.P

    def get_state(self):
        """Get current state estimate."""
        return self.x.copy()

    def get_covariances(self):
        """
        Get Q and R matrices.

        **THIS IS THE KEY OUTPUT!**
        These matrices quantify uncertainty in the real system.
        """
        return self.Q.copy(), self.R.copy()

    def get_state_covariance(self):
        """Get state covariance P."""
        return self.P.copy()

    def adapt_covariances(self, window=20):
        """
        Adaptive filtering: Update Q and R based on innovation statistics.

        **THIS IS THE MAGIC!**
        By analyzing innovation (measurement residuals), we can
        estimate the true noise characteristics of the real system.

        THEORY:
        Innovation covariance: S = H*P*H' + R
        - Empirical innovation covariance gives us S
        - We know H and P from the filter
        - Therefore: R = S - H*P*H'

        SIMPLIFICATION WARNING:
        This implementation uses a simplified heuristic approach.
        A rigorous approach would require:
        - Innovation autocorrelation analysis (Mehra, 1970)
        - Maximum Likelihood estimation
        - Chi-squared whiteness test
        See README.md for details on production-grade methods.

        Args:
            window: Number of recent innovations to use
        """
        if len(self.innovation_history) < window:
            return

        # Get recent innovations
        recent = np.array(self.innovation_history[-window:])
        # Shape: (window, 3) where 3 is [x, y, theta] measurements

        # Compute empirical innovation covariance
        # This is S = H*P*H' + R
        empirical_innovation_cov = np.cov(recent.T)

        # Measurement matrix
        H = np.array([
            [1, 0, 0, 0],  # x
            [0, 1, 0, 0],  # y
            [0, 0, 1, 0],  # theta
        ])

        # Compute the predicted innovation covariance from current P
        # This is the H*P*H' term
        predicted_innovation_cov = H @ self.P @ H.T

        # ========================================
        # STEP 1: Estimate R (Measurement Noise)
        # ========================================
        # Extract just the sensor noise component
        # R = S - H*P*H'
        estimated_R = empirical_innovation_cov - predicted_innovation_cov

        # Ensure positive definite (numerical stability)
        # Symmetrize (in case of numerical errors)
        estimated_R = (estimated_R + estimated_R.T) / 2.0

        # Regularize to ensure positive definite
        # Add small diagonal term to prevent singular matrices
        estimated_R = estimated_R + 1e-6 * np.eye(3)

        # Ensure minimum noise floor (prevent over-confidence)
        min_variance = np.diag([1e-5, 1e-5, 1e-6])  # [x, y, theta] minimums
        estimated_R = np.maximum(estimated_R, min_variance)

        # Update R using exponential smoothing
        # Moderate learning rate for demo (faster convergence)
        # Production systems would use slower rates (0.01-0.02)
        alpha_R = 0.15  # Learning rate for R
        self.R = (1 - alpha_R) * self.R + alpha_R * estimated_R

        # ========================================
        # STEP 2: Adapt Q (Process Noise)
        # ========================================
        # HEURISTIC: If innovations are consistently larger than expected
        # (even after adjusting R), it means our process model Q is too small.
        #
        # RIGOROUS APPROACH would use:
        # - Innovation autocorrelation: E[innovation(k) * innovation(k-lag)]
        # - Should be zero for all lag > 0 if Q and R are correct
        # - If correlated, Q is underestimated
        # - See Mehra (1970): "On the Identification of Variances and
        #   Adaptive Kalman Filtering"
        #
        # TODO: Implement innovation autocorrelation check for production use

        # Compute innovation magnitude ratio
        # (How much larger is empirical S compared to predicted S from R alone?)
        expected_S = self.R  # If Q = 0, S would equal R
        empirical_trace = np.trace(empirical_innovation_cov)
        expected_trace = np.trace(expected_S)

        # If empirical innovations are much larger than R alone explains,
        # it means process noise Q is underestimated
        innovation_ratio = empirical_trace / max(expected_trace, 1e-6)

        # Optional debug output (uncomment to see adaptation in action)
        # print(f"Innovation ratio: {innovation_ratio:.3f}, Q_trace: {np.trace(self.Q):.6f}, R_trace: {np.trace(self.R):.6f}")

        # Adaptive Q scaling based on innovation ratio
        # If ratio > 1.5, increase Q (process model has more uncertainty)
        # If ratio < 0.8, decrease Q (process model has less uncertainty)
        if innovation_ratio > 1.5:
            # Innovations too large → increase process noise
            alpha_Q = 0.10  # Moderate learning rate for demo (faster convergence)
            # Production systems would use slower rates (0.01-0.02)
            Q_scale = 1.0 + alpha_Q * (innovation_ratio - 1.0)
            self.Q = self.Q * Q_scale
        elif innovation_ratio < 0.8:
            # Innovations too small → decrease process noise
            alpha_Q = 0.10
            Q_scale = 1.0 - alpha_Q * (1.0 - innovation_ratio)
            self.Q = self.Q * max(Q_scale, 0.5)  # Don't shrink too fast

        # Ensure Q doesn't collapse to zero (minimum process noise floor)
        min_Q = np.diag([1e-6, 1e-6, 1e-7, 1e-4])  # [x, y, theta, v] minimums
        self.Q = np.maximum(self.Q, min_Q)

        # Ensure Q doesn't explode (maximum process noise ceiling)
        max_Q = np.diag([1.0, 1.0, 0.5, 2.0])  # [x, y, theta, v] maximums
        self.Q = np.minimum(self.Q, max_Q)

    def get_position_uncertainty(self):
        """
        Get position uncertainty (std deviation).

        Returns:
            float: Standard deviation of position estimate (m)
        """
        # Position covariance is 2x2 top-left of P
        pos_cov = self.P[:2, :2]
        # Return trace (sum of x and y variances)
        return np.sqrt(np.trace(pos_cov))

    def get_heading_uncertainty(self):
        """
        Get heading uncertainty (std deviation).

        Returns:
            float: Standard deviation of heading estimate (rad)
        """
        return np.sqrt(self.P[2, 2])

    def reset(self):
        """Reset filter to initial state."""
        self.x = np.array([0.0, 0.0, 0.0, 0.0])
        self.P = np.eye(4) * 0.1
        self.innovation = np.zeros(3)
        self.innovation_history = []
