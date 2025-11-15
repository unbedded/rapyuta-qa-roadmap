"""
Realistic Disturbance Models
=============================

Models various real-world disturbances for ground truth simulation:
- Motor velocity variation
- Wheel slip
- Sensor noise
- IMU/compass drift
"""

import numpy as np


class DisturbanceModel:
    """
    Realistic disturbances for ground truth simulation.

    Simulates the various noise sources that cause sim-to-real gap:
    - Motor control noise (commanded vs actual velocity)
    - Wheel slip (especially on turns)
    - Sensor measurement noise (GPS, odometry)
    - Heading drift (IMU/compass bias)
    """

    def __init__(self, seed=None):
        """
        Initialize disturbance model.

        Args:
            seed: Random seed for reproducibility (None = random)
        """
        self.rng = np.random.default_rng(seed)

        # Parameters (tunable for different "realism" levels)
        self.motor_noise_std_percent = 5.0  # 5% velocity variation
        self.wheel_slip_probability = 0.05   # 5% chance per step
        self.wheel_slip_factor = 0.85        # Retain 85% velocity when slipping
        self.position_sensor_std = 0.02      # 2cm GPS/odometry noise
        self.heading_drift_std = 0.002       # ~0.1 degree drift per step

    def motor_noise(self, v_commanded):
        """
        Motor velocity varies around commanded value.

        Real motors don't perfectly achieve commanded velocity due to:
        - Control loop imperfections
        - Battery voltage variations
        - Load changes

        Args:
            v_commanded: Commanded velocity (m/s)

        Returns:
            float: Actual velocity with noise
        """
        if abs(v_commanded) < 0.01:
            return 0.0  # Don't add noise to zero command

        std = abs(v_commanded) * (self.motor_noise_std_percent / 100.0)
        return self.rng.normal(v_commanded, std)

    def wheel_slip(self, v, is_turning=False):
        """
        Occasional wheel slip reduces effective velocity.

        More likely during turns (higher lateral forces).

        Args:
            v: Current wheel velocity (m/s)
            is_turning: Whether robot is turning (higher slip probability)

        Returns:
            float: Velocity with potential slip
        """
        slip_prob = self.wheel_slip_probability
        if is_turning:
            slip_prob *= 2.0  # Double slip probability on turns

        if self.rng.random() < slip_prob:
            return v * self.wheel_slip_factor
        return v

    def sensor_noise(self, true_value, sensor_type='position'):
        """
        Add sensor measurement noise.

        Args:
            true_value: True value
            sensor_type: 'position' or 'heading'

        Returns:
            float: Measured value with noise
        """
        if sensor_type == 'position':
            std = self.position_sensor_std
        elif sensor_type == 'heading':
            std = self.heading_drift_std
        else:
            std = 0.01

        return self.rng.normal(true_value, std)

    def heading_drift(self, theta):
        """
        IMU/compass heading drifts over time.

        Cumulative drift causes heading error to grow.

        Args:
            theta: True heading (rad)

        Returns:
            float: Measured heading with drift
        """
        drift = self.rng.normal(0, self.heading_drift_std)
        return theta + drift

    def set_noise_level(self, level='medium'):
        """
        Convenience method to set all noise parameters.

        Args:
            level: 'low', 'medium', or 'high'
        """
        if level == 'low':
            self.motor_noise_std_percent = 2.0
            self.wheel_slip_probability = 0.02
            self.position_sensor_std = 0.01
            self.heading_drift_std = 0.001
        elif level == 'medium':
            self.motor_noise_std_percent = 5.0
            self.wheel_slip_probability = 0.05
            self.position_sensor_std = 0.02
            self.heading_drift_std = 0.002
        elif level == 'high':
            self.motor_noise_std_percent = 10.0
            self.wheel_slip_probability = 0.10
            self.position_sensor_std = 0.05
            self.heading_drift_std = 0.005
        else:
            raise ValueError(f"Unknown noise level: {level}")
