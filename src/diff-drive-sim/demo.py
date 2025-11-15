#!/usr/bin/env python3
"""
Sim-to-Real Uncertainty Quantification Demo
============================================

Demonstrates the core concept:
1. Ground truth (with disturbances) represents "reality"
2. Digital twin (idealized) represents "simulation"
3. Kalman filter extracts uncertainty (Q, R matrices)
4. Visualize divergence and learned uncertainty

Usage:
    python demo.py
"""

import numpy as np
import matplotlib.pyplot as plt

from ground_truth_sim import GroundTruthSim
from digital_twin_sim import DigitalTwinSim
from path_generator import DShapedCourse
from kalman_filter import ExtendedKalmanFilter
from visualize import plot_results, save_figure


def run_demo(duration=30.0, dt=0.1, noise_level='medium', seed=42):
    """
    Run simulation demo.

    Args:
        duration: Simulation duration (s)
        dt: Time step (s)
        noise_level: 'low', 'medium', or 'high'
        seed: Random seed for reproducibility

    Returns:
        dict: Results including trajectories and learned parameters
    """
    print("=" * 60)
    print("  Sim-to-Real Uncertainty Quantification Demo")
    print("=" * 60)
    print(f"\nConfiguration:")
    print(f"  Duration: {duration}s")
    print(f"  Time step: {dt}s")
    print(f"  Noise level: {noise_level}")
    print(f"  Random seed: {seed}")
    print()

    # Initialize simulations
    print("Initializing simulations...")
    ground_truth = GroundTruthSim(seed=seed, noise_level=noise_level)
    digital_twin = DigitalTwinSim()
    course = DShapedCourse(straight_length=5.0, radius=2.5, velocity=1.0)
    kalman = ExtendedKalmanFilter()

    # Data logging
    kalman_Q_history = []
    kalman_R_history = []
    kalman_state_history = []  # NEW: Log Kalman state estimates
    kalman_P_history = []       # NEW: Log state covariance
    time_vector = []

    # Simulation loop
    print(f"Running simulation for {duration}s...")
    steps = int(duration / dt)

    for i, t in enumerate(np.arange(0, duration, dt)):
        # Progress indicator
        if i % 50 == 0:
            progress = (t / duration) * 100
            print(f"  Progress: {progress:.1f}% (t={t:.1f}s)", end='\r')

        # Get velocity commands for D-shaped course
        v_left, v_right = course.get_commands(t)

        # Ground truth simulation (with disturbances)
        x_gt, y_gt, theta_gt = ground_truth.step(v_left, v_right, dt)

        # Digital twin simulation (idealized)
        x_dt, y_dt, theta_dt = digital_twin.step(v_left, v_right, dt)

        # Kalman filter: estimate state and uncertainty
        kalman.predict(v_left, v_right, dt)
        kalman.update(np.array([x_gt, y_gt, theta_gt]))

        # Log covariances (this is the key data!)
        Q, R = kalman.get_covariances()
        kalman_Q_history.append(Q)
        kalman_R_history.append(R)

        # NEW: Log Kalman state estimate and covariance
        kalman_state = kalman.get_state()
        kalman_P = kalman.get_state_covariance()
        kalman_state_history.append(kalman_state.copy())
        kalman_P_history.append(kalman_P.copy())

        time_vector.append(t)

        # Adaptive filtering: update Q, R based on innovation
        # Delay start to t=10.0 to show initial tracking error (before learning)
        if t > 10.0:  # Start adaptation after longer transient (shows learning effect)
            kalman.adapt_covariances(window=20)

    print("\n\nSimulation complete!")

    # Get trajectory histories
    gt_history = ground_truth.get_history()
    dt_history = digital_twin.get_history()

    # Calculate final statistics
    gt_x = np.array(gt_history['x'])
    gt_y = np.array(gt_history['y'])
    dt_x = np.array(dt_history['x'])
    dt_y = np.array(dt_history['y'])

    position_error = np.sqrt((gt_x - dt_x)**2 + (gt_y - dt_y)**2)
    mean_error = np.mean(position_error) * 100  # cm
    max_error = np.max(position_error) * 100    # cm

    print(f"\nResults:")
    print(f"  Mean position error: {mean_error:.2f} cm")
    print(f"  Max position error: {max_error:.2f} cm")

    # Get final Q and R matrices
    final_Q = kalman_Q_history[-1]
    final_R = kalman_R_history[-1]

    print(f"\n  Learned Process Noise (Q):")
    print(f"    Position variance: {final_Q[0,0]:.6f} m²")
    print(f"    Heading variance: {final_Q[2,2]:.6f} rad²")

    print(f"\n  Learned Measurement Noise (R):")
    print(f"    Position variance: {final_R[0,0]:.6f} m²")
    print(f"    Heading variance: {final_R[2,2]:.6f} rad²")

    # Visualization
    print("\nGenerating visualization...")
    fig = plot_results(gt_history, dt_history,
                      kalman_Q_history, kalman_R_history,
                      kalman_state_history, kalman_P_history,
                      time_vector, dt)

    # Save figure (include seed in filename to avoid overwriting)
    filename = f'sim_to_real_demo_{noise_level}_noise_seed{seed}.png'
    save_figure(fig, filename)

    print("\n" + "=" * 60)
    print("  KEY INSIGHT")
    print("=" * 60)
    print("The Q and R matrices show HOW MUCH the digital twin")
    print("underestimates reality. Use these to calibrate your")
    print("simulation parameters!")
    print("=" * 60)

    return {
        'gt_history': gt_history,
        'dt_history': dt_history,
        'kalman_Q_history': kalman_Q_history,
        'kalman_R_history': kalman_R_history,
        'kalman_state_history': kalman_state_history,  # NEW
        'kalman_P_history': kalman_P_history,          # NEW
        'time_vector': time_vector,
        'mean_error_cm': mean_error,
        'max_error_cm': max_error,
        'final_Q': final_Q,
        'final_R': final_R
    }


def compare_noise_levels():
    """
    Run demo with different noise levels to show the effect.
    """
    print("\n" + "=" * 60)
    print("  Comparing Different Noise Levels")
    print("=" * 60)

    noise_levels = ['low', 'medium', 'high']
    results = {}

    for level in noise_levels:
        print(f"\n*** Running with {level.upper()} noise ***")
        results[level] = run_demo(duration=20.0, noise_level=level, seed=42)

    # Summary comparison
    print("\n" + "=" * 60)
    print("  COMPARISON SUMMARY")
    print("=" * 60)
    print(f"{'Noise Level':<15} {'Mean Error (cm)':<20} {'Max Error (cm)':<20}")
    print("-" * 60)
    for level in noise_levels:
        mean = results[level]['mean_error_cm']
        max_err = results[level]['max_error_cm']
        print(f"{level.upper():<15} {mean:<20.2f} {max_err:<20.2f}")

    return results


if __name__ == '__main__':
    import sys
    import secrets  # Cryptographically secure random (like std::random_device)

    # Check command line arguments
    if len(sys.argv) > 1 and sys.argv[1] == 'compare':
        # Run comparison of noise levels
        results = compare_noise_levels()
    elif len(sys.argv) > 1 and sys.argv[1] == 'fixed':
        # Run with fixed seed (reproducible)
        print("\nRunning with FIXED seed (reproducible testing)...")
        print("SEED=42 (same results every run)\n")
        results = run_demo(duration=30.0, noise_level='medium', seed=42)
    else:
        # DEFAULT: Run with random seed (different every time) - BEST FOR DEMOS
        random_seed = secrets.randbits(32) % 1000000
        print("\nRunning with RANDOM seed (shows variability)...")
        print(f"Seed: {random_seed} (from system entropy)")
        print("For reproducible results, run: python demo.py fixed")
        print("To compare noise levels, run: python demo.py compare\n")
        results = run_demo(duration=30.0, noise_level='medium', seed=random_seed)

    # Show plot
    plt.show()

    print("\nDemo complete! Check the generated PNG file for results.")
