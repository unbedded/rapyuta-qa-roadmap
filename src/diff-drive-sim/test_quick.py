#!/usr/bin/env python3
"""
Quick Test - Verify All Components Work
=========================================

Fast smoke test (no visualization, just validation).
"""

import sys
import numpy as np

def test_imports():
    """Test all imports work."""
    print("Testing imports...", end=" ")
    try:
        from robots import DifferentialDriveRobot
        from disturbances import DisturbanceModel
        from ground_truth_sim import GroundTruthSim
        from digital_twin_sim import DigitalTwinSim
        from path_generator import DShapedCourse
        from kalman_filter import ExtendedKalmanFilter
        print("✓")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def test_robot():
    """Test basic robot kinematics."""
    print("Testing robot kinematics...", end=" ")
    try:
        from robots import DifferentialDriveRobot
        robot = DifferentialDriveRobot()
        x, y, theta = robot.update(v_left=1.0, v_right=1.0, dt=0.1)
        assert x > 0, "Robot should move forward"
        print("✓")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def test_disturbances():
    """Test disturbance models."""
    print("Testing disturbances...", end=" ")
    try:
        from disturbances import DisturbanceModel
        dist = DisturbanceModel(seed=42)
        v_noisy = dist.motor_noise(1.0)
        assert 0.8 < v_noisy < 1.2, "Noisy velocity should be ~1.0"
        print("✓")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def test_simulations():
    """Test both simulations."""
    print("Testing ground truth sim...", end=" ")
    try:
        from ground_truth_sim import GroundTruthSim
        gt = GroundTruthSim(seed=42)
        x, y, theta = gt.step(1.0, 1.0, 0.1)
        print("✓")
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

    print("Testing digital twin sim...", end=" ")
    try:
        from digital_twin_sim import DigitalTwinSim
        dt = DigitalTwinSim()
        x, y, theta = dt.step(1.0, 1.0, 0.1)
        print("✓")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def test_path_generator():
    """Test path generator."""
    print("Testing path generator...", end=" ")
    try:
        from path_generator import DShapedCourse
        course = DShapedCourse()
        v_left, v_right = course.get_commands(0.0)
        assert v_left == v_right, "Should start with straight segment"
        print("✓")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def test_kalman_filter():
    """Test Kalman filter."""
    print("Testing Kalman filter...", end=" ")
    try:
        from kalman_filter import ExtendedKalmanFilter
        kalman = ExtendedKalmanFilter()
        kalman.predict(1.0, 1.0, 0.1)
        kalman.update(np.array([0.1, 0.0, 0.0]))
        Q, R = kalman.get_covariances()
        assert Q.shape == (4, 4), "Q should be 4x4"
        assert R.shape == (3, 3), "R should be 3x3"
        print("✓")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def test_short_run():
    """Test short simulation run (no plots)."""
    print("Testing short simulation run...", end=" ")
    try:
        from ground_truth_sim import GroundTruthSim
        from digital_twin_sim import DigitalTwinSim
        from path_generator import DShapedCourse
        from kalman_filter import ExtendedKalmanFilter

        gt = GroundTruthSim(seed=42)
        dt_sim = DigitalTwinSim()
        course = DShapedCourse()
        kalman = ExtendedKalmanFilter()

        # Run for 1 second
        for t in np.arange(0, 1.0, 0.1):
            v_left, v_right = course.get_commands(t)
            x_gt, y_gt, theta_gt = gt.step(v_left, v_right, 0.1)
            x_dt, y_dt, theta_dt = dt_sim.step(v_left, v_right, 0.1)
            kalman.predict(v_left, v_right, 0.1)
            kalman.update(np.array([x_gt, y_gt, theta_gt]))

        # Check that trajectories exist
        gt_history = gt.get_history()
        dt_history = dt_sim.get_history()
        assert len(gt_history['x']) == 11, "Should have 11 points (0.0 to 1.0 at 0.1s)"
        assert len(dt_history['x']) == 11, "Should have 11 points"

        print("✓")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("  Quick Component Test")
    print("=" * 60)
    print()

    tests = [
        test_imports,
        test_robot,
        test_disturbances,
        test_simulations,
        test_path_generator,
        test_kalman_filter,
        test_short_run,
    ]

    results = []
    for test in tests:
        results.append(test())

    print()
    print("=" * 60)
    if all(results):
        print("  ✓ ALL TESTS PASSED!")
        print("=" * 60)
        print()
        print("Everything works! Ready to run:")
        print("  python demo.py")
        print()
        return 0
    else:
        print("  ✗ SOME TESTS FAILED")
        print("=" * 60)
        return 1


if __name__ == '__main__':
    sys.exit(main())
