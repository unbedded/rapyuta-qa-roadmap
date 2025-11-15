"""
Digital Twin Simulation
========================

Idealized simulation without disturbances.
This is the "perfect model" that doesn't match reality.
"""

from robots import DifferentialDriveRobot


class DigitalTwinSim:
    """
    Idealized simulation without disturbances.

    This represents the "digital twin" - perfect execution,
    no noise, no uncertainty. This is what typical simulations
    assume, but it doesn't match reality.

    The goal: Use data from ground truth to calibrate this
    model to be more realistic.
    """

    def __init__(self):
        """Initialize digital twin simulation."""
        self.robot = DifferentialDriveRobot()

    def step(self, v_left_cmd, v_right_cmd, dt):
        """
        Simulate one time step - perfect execution.

        Args:
            v_left_cmd: Commanded left wheel velocity (m/s)
            v_right_cmd: Commanded right wheel velocity (m/s)
            dt: Time step (s)

        Returns:
            tuple: (x, y, theta) - perfect pose
        """
        # Perfect execution - commands are perfectly followed
        # No motor noise, no wheel slip, no sensor noise
        return self.robot.update(v_left_cmd, v_right_cmd, dt)

    def get_pose(self):
        """Get current pose."""
        return self.robot.get_pose()

    def get_history(self):
        """Get trajectory history."""
        return self.robot.get_history()

    def reset(self):
        """Reset to initial state."""
        self.robot.reset()
