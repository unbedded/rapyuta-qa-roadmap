"""
Path Generator
==============

Generate velocity commands for D-shaped course.
"""

import numpy as np


class DShapedCourse:
    """
    Generate commands for D-shaped path:
    - Straight segment (0 to straight_length)
    - Semicircle turn (radius)
    - Straight segment back
    """

    def __init__(self, straight_length=5.0, radius=2.5, velocity=1.0, wheelbase=0.5):
        """
        Initialize D-shaped course.

        Args:
            straight_length: Length of straight segments (m)
            radius: Radius of semicircle turn (m)
            velocity: Target linear velocity (m/s)
            wheelbase: Robot wheelbase (m)
        """
        self.straight_length = straight_length
        self.radius = radius
        self.velocity = velocity
        self.wheelbase = wheelbase

        # Calculate total course length
        self.semicircle_length = np.pi * radius
        self.total_length = 2 * straight_length + self.semicircle_length

    def get_commands(self, t):
        """
        Get velocity commands at time t.

        Args:
            t: Time (s)

        Returns:
            tuple: (v_left, v_right) in m/s
        """
        # Calculate distance traveled
        distance = self.velocity * t

        # Wrap around if we've completed the course
        distance = distance % self.total_length

        # Determine which segment we're in
        if distance < self.straight_length:
            # First straight segment
            return self.velocity, self.velocity

        elif distance < self.straight_length + self.semicircle_length:
            # Semicircle turn
            # Use differential steering: inner wheel slower, outer wheel faster
            omega = self.velocity / self.radius  # Angular velocity

            v_left = self.velocity - omega * self.wheelbase / 2
            v_right = self.velocity + omega * self.wheelbase / 2

            return v_left, v_right

        else:
            # Second straight segment (return)
            return self.velocity, self.velocity

    def get_target_position(self, t):
        """
        Get theoretical target position at time t.

        Useful for visualization and error calculation.

        Args:
            t: Time (s)

        Returns:
            tuple: (x, y, theta) - target pose
        """
        distance = (self.velocity * t) % self.total_length

        if distance < self.straight_length:
            # First straight segment (moving in +x direction)
            x = distance
            y = 0.0
            theta = 0.0

        elif distance < self.straight_length + self.semicircle_length:
            # Semicircle turn
            arc_distance = distance - self.straight_length
            angle = arc_distance / self.radius  # Radians turned

            # Center of circle is at (straight_length, radius)
            cx = self.straight_length
            cy = self.radius

            x = cx + self.radius * np.sin(angle)
            y = cy - self.radius * np.cos(angle)
            theta = angle

        else:
            # Second straight segment (moving in -x direction)
            segment_distance = distance - self.straight_length - self.semicircle_length
            x = self.straight_length - segment_distance
            y = 2 * self.radius
            theta = np.pi

        return x, y, theta
