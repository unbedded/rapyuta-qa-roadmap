"""
Differential Drive Robot Kinematics Model
==========================================

Simple 2-wheel differential drive robot with basic physics.
"""

import numpy as np


class DifferentialDriveRobot:
    """
    Differential drive robot with 2 wheels.

    State: (x, y, theta)
    - x, y: Position in meters
    - theta: Heading in radians (0 = pointing right/east)

    Control: (v_left, v_right)
    - v_left: Left wheel velocity (m/s)
    - v_right: Right wheel velocity (m/s)
    """

    def __init__(self, x=0.0, y=0.0, theta=0.0, wheelbase=0.5):
        """
        Initialize robot.

        Args:
            x: Initial x position (m)
            y: Initial y position (m)
            theta: Initial heading (rad)
            wheelbase: Distance between wheels (m)
        """
        self.x = x
        self.y = y
        self.theta = theta
        self.wheelbase = wheelbase

        # Track history for plotting
        self.history = {
            'x': [x],
            'y': [y],
            'theta': [theta],
            'v': [0.0],
            'omega': [0.0]
        }

    def update(self, v_left, v_right, dt):
        """
        Update robot pose based on wheel velocities.

        Uses simple unicycle model with differential steering.

        Args:
            v_left: Left wheel velocity (m/s)
            v_right: Right wheel velocity (m/s)
            dt: Time step (s)

        Returns:
            tuple: (x, y, theta) - updated pose
        """
        # Compute linear and angular velocity
        v = (v_left + v_right) / 2.0  # Forward velocity
        omega = (v_right - v_left) / self.wheelbase  # Angular velocity

        # Update pose using simple Euler integration
        # (Good enough for demo, could use RK4 for higher accuracy)
        self.x += v * np.cos(self.theta) * dt
        self.y += v * np.sin(self.theta) * dt
        self.theta += omega * dt

        # Wrap theta to [-pi, pi]
        self.theta = np.arctan2(np.sin(self.theta), np.cos(self.theta))

        # Log history
        self.history['x'].append(self.x)
        self.history['y'].append(self.y)
        self.history['theta'].append(self.theta)
        self.history['v'].append(v)
        self.history['omega'].append(omega)

        return self.x, self.y, self.theta

    def get_pose(self):
        """Get current pose."""
        return self.x, self.y, self.theta

    def get_history(self):
        """Get trajectory history."""
        return self.history

    def reset(self, x=0.0, y=0.0, theta=0.0):
        """Reset robot to initial pose."""
        self.x = x
        self.y = y
        self.theta = theta
        self.history = {
            'x': [x],
            'y': [y],
            'theta': [theta],
            'v': [0.0],
            'omega': [0.0]
        }
