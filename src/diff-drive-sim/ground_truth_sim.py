"""
Ground Truth Simulation
========================

Simulates the "real world" with realistic disturbances.
This is what actually happens when robot moves in physical world.
"""

from robots import DifferentialDriveRobot
from disturbances import DisturbanceModel


class GroundTruthSim:
    """
    Ground truth simulation with realistic disturbances.

    This represents the "real robot" - includes all the messy
    real-world effects that cause sim-to-real gap:
    - Motor velocity variations
    - Wheel slip
    - Sensor noise
    - Heading drift
    """

    def __init__(self, seed=None, noise_level='medium'):
        """
        Initialize ground truth simulation.

        Args:
            seed: Random seed for reproducibility
            noise_level: 'low', 'medium', or 'high'
        """
        self.robot = DifferentialDriveRobot()
        self.disturbances = DisturbanceModel(seed=seed)
        self.disturbances.set_noise_level(noise_level)

    def step(self, v_left_cmd, v_right_cmd, dt):
        """
        Simulate one time step with disturbances.

        Args:
            v_left_cmd: Commanded left wheel velocity (m/s)
            v_right_cmd: Commanded right wheel velocity (m/s)
            dt: Time step (s)

        Returns:
            tuple: (x_measured, y_measured, theta_measured)
                   Pose as measured by noisy sensors
        """
        # 1. Apply motor noise (commanded vs actual velocity)
        v_left_actual = self.disturbances.motor_noise(v_left_cmd)
        v_right_actual = self.disturbances.motor_noise(v_right_cmd)

        # 2. Check if turning (higher slip probability)
        is_turning = abs(v_right_actual - v_left_actual) > 0.1

        # 3. Apply wheel slip
        v_left_actual = self.disturbances.wheel_slip(v_left_actual, is_turning)
        v_right_actual = self.disturbances.wheel_slip(v_right_actual, is_turning)

        # 4. Update robot with actual (disturbed) velocities
        x_true, y_true, theta_true = self.robot.update(v_left_actual, v_right_actual, dt)

        # 5. Add sensor noise to measurements
        x_measured = self.disturbances.sensor_noise(x_true, 'position')
        y_measured = self.disturbances.sensor_noise(y_true, 'position')
        theta_measured = self.disturbances.heading_drift(theta_true)

        return x_measured, y_measured, theta_measured

    def get_true_pose(self):
        """Get true pose (before sensor noise)."""
        return self.robot.get_pose()

    def get_history(self):
        """Get trajectory history."""
        return self.robot.get_history()

    def reset(self):
        """Reset to initial state."""
        self.robot.reset()
