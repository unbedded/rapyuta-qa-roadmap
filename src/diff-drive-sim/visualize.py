"""
Visualization
=============

Plot results showing sim-to-real gap and learned uncertainty.
"""

import numpy as np
import matplotlib.pyplot as plt


def plot_results(ground_truth_history, digital_twin_history,
                 kalman_Q_history, kalman_R_history,
                 kalman_state_history, kalman_P_history,
                 time_vector, dt):
    """
    Create comprehensive visualization of results.

    Shows:
    1. Trajectories (ground truth vs digital twin vs Kalman estimate)
    2. Position error + P trace (divergence + convergence health)
    3. Learned process noise (Q matrix)
    4. Learned measurement noise (R matrix)

    Args:
        ground_truth_history: Dict with 'x', 'y', 'theta' lists
        digital_twin_history: Dict with 'x', 'y', 'theta' lists
        kalman_Q_history: List of Q matrices over time
        kalman_R_history: List of R matrices over time
        kalman_state_history: List of Kalman state estimates [x, y, theta, v]
        kalman_P_history: List of state covariance matrices P
        time_vector: Time values (s)
        dt: Time step (s)
    """
    # Extract trajectory data
    gt_x = np.array(ground_truth_history['x'])
    gt_y = np.array(ground_truth_history['y'])
    gt_theta = np.array(ground_truth_history['theta'])

    dt_x = np.array(digital_twin_history['x'])
    dt_y = np.array(digital_twin_history['y'])
    dt_theta = np.array(digital_twin_history['theta'])

    # Extract Kalman state estimates
    kalman_states = np.array(kalman_state_history)  # Shape: (N, 4) where 4 = [x, y, theta, v]
    kalman_x = kalman_states[:, 0]
    kalman_y = kalman_states[:, 1]

    # Calculate position error
    position_error = np.sqrt((gt_x - dt_x)**2 + (gt_y - dt_y)**2)
    heading_error = np.abs(gt_theta - dt_theta)

    # Calculate P trace (total state uncertainty)
    P_trace = [np.trace(P) for P in kalman_P_history]

    # Note: History arrays include initial state (t=-dt), but time_vector starts at t=0
    # So we need to align them by skipping the first history element
    # This ensures position_error matches time_vector length
    if len(position_error) == len(time_vector) + 1:
        position_error = position_error[1:]
        heading_error = heading_error[1:]

    # Extract variance evolution from Q and R
    Q_x_var = [Q[0, 0] for Q in kalman_Q_history]
    Q_theta_var = [Q[2, 2] for Q in kalman_Q_history]
    R_x_var = [R[0, 0] for R in kalman_R_history]
    R_theta_var = [R[2, 2] for R in kalman_R_history]

    # Create figure with 2x2 subplots
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Sim-to-Real Gap: Ground Truth vs Digital Twin', fontsize=16)

    # ===== Plot 1: Trajectories =====
    ax = axes[0, 0]
    ax.plot(gt_x, gt_y, 'b-', linewidth=2, label='Ground Truth (Real)', alpha=0.8)
    ax.plot(dt_x, dt_y, 'r--', linewidth=2, label='Digital Twin (NO feedback!)', alpha=0.8)
    # Mark Kalman with circles (every 20 points) so it's visible over ground truth
    ax.plot(kalman_x, kalman_y, 'g-', linewidth=1.5, alpha=0.6)
    ax.plot(kalman_x[::20], kalman_y[::20], 'go', markersize=6, label='Kalman Estimate', alpha=0.8)
    ax.set_xlabel('X Position (m)', fontsize=12)
    ax.set_ylabel('Y Position (m)', fontsize=12)
    ax.set_title('Trajectories: Ground Truth vs Sim vs Kalman Filter', fontsize=14)
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.axis('equal')

    # Mark start and end
    ax.plot(gt_x[0], gt_y[0], 'ko', markersize=10, label='Start')
    ax.plot(gt_x[-1], gt_y[-1], 'ks', markersize=10, label='End')

    # ===== Plot 2: Error Over Time + P Trace (Dual Y-axis) =====
    ax = axes[0, 1]
    ax.plot(time_vector, position_error * 100, 'k-', linewidth=2, label='Position Error (DT vs GT)')
    ax.set_xlabel('Time (s)', fontsize=12)
    ax.set_ylabel('Position Error (cm)', fontsize=12, color='k')
    ax.set_title('Divergence + Filter Convergence Health', fontsize=14)
    ax.grid(True, alpha=0.3)
    ax.tick_params(axis='y', labelcolor='k')

    # Add statistics
    mean_error = np.mean(position_error) * 100
    max_error = np.max(position_error) * 100
    ax.text(0.05, 0.95, f'Mean Error: {mean_error:.2f} cm\nMax Error: {max_error:.2f} cm',
            transform=ax.transAxes, fontsize=10, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    # NEW: Add P trace on second y-axis (filter convergence)
    ax2 = ax.twinx()
    ax2.plot(time_vector, P_trace, 'purple', linewidth=2, label='P Trace (State Uncertainty)', alpha=0.7)
    ax2.set_ylabel('P Trace (Total State Uncertainty)', fontsize=12, color='purple')
    ax2.tick_params(axis='y', labelcolor='purple')

    # Combined legend (bottom to avoid covering data)
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, fontsize=9, loc='lower right')

    # ===== Plot 3: Process Noise Evolution (Q) =====
    ax = axes[1, 0]
    ax.plot(time_vector, Q_x_var, 'b-', linewidth=2, label='Position Uncertainty')
    ax.plot(time_vector, np.array(Q_theta_var) * 10, 'g-', linewidth=2, label='Heading Uncertainty (×10)')
    ax.set_xlabel('Time (s)', fontsize=12)
    ax.set_ylabel('Variance', fontsize=12)
    ax.set_title('Process Noise (Q): Motion Model Uncertainty\n(Learned from Real Data)', fontsize=14)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    # Highlight adaptation region (starts at t=10s)
    adaptation_start_idx = None
    for i, t in enumerate(time_vector):
        if t >= 10.0:
            adaptation_start_idx = i
            break
    if adaptation_start_idx is not None:
        ax.axvspan(time_vector[adaptation_start_idx], time_vector[-1], alpha=0.1, color='green',
                   label='Adaptation Active')
        ax.axvline(x=10.0, color='green', linestyle='--', linewidth=1, alpha=0.5)

    # ===== Plot 4: Measurement Noise Evolution (R) =====
    ax = axes[1, 1]
    ax.plot(time_vector, R_x_var, 'r-', linewidth=2, label='Position Sensor Noise')
    ax.plot(time_vector, np.array(R_theta_var) * 10, 'orange', linewidth=2, label='Heading Sensor Noise (×10)')
    ax.set_xlabel('Time (s)', fontsize=12)
    ax.set_ylabel('Variance', fontsize=12)
    ax.set_title('Measurement Noise (R): Sensor Uncertainty\n(Learned from Real Data)', fontsize=14)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    # Highlight adaptation region (starts at t=10s)
    if adaptation_start_idx is not None:
        ax.axvspan(time_vector[adaptation_start_idx], time_vector[-1], alpha=0.1, color='red',
                   label='Adaptation Active')
        ax.axvline(x=10.0, color='red', linestyle='--', linewidth=1, alpha=0.5)

    plt.tight_layout()
    return fig


def plot_comparison_simple(ground_truth_history, digital_twin_history):
    """
    Simple 2D trajectory comparison.

    Args:
        ground_truth_history: Dict with 'x', 'y' lists
        digital_twin_history: Dict with 'x', 'y' lists
    """
    gt_x = np.array(ground_truth_history['x'])
    gt_y = np.array(ground_truth_history['y'])
    dt_x = np.array(digital_twin_history['x'])
    dt_y = np.array(digital_twin_history['y'])

    plt.figure(figsize=(10, 8))
    plt.plot(gt_x, gt_y, 'b-', linewidth=2, label='Ground Truth (Real)', alpha=0.8)
    plt.plot(dt_x, dt_y, 'r--', linewidth=2, label='Digital Twin (Sim)', alpha=0.8)
    plt.plot(gt_x[0], gt_y[0], 'go', markersize=12, label='Start')
    plt.plot(gt_x[-1], gt_y[-1], 'rs', markersize=12, label='End')

    plt.xlabel('X Position (m)', fontsize=14)
    plt.ylabel('Y Position (m)', fontsize=14)
    plt.title('Sim-to-Real Gap: D-Shaped Course', fontsize=16)
    plt.legend(fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.axis('equal')
    plt.tight_layout()

    # Calculate error statistics
    position_error = np.sqrt((gt_x - dt_x)**2 + (gt_y - dt_y)**2)
    mean_error = np.mean(position_error) * 100
    max_error = np.max(position_error) * 100

    plt.text(0.05, 0.95, f'Mean Error: {mean_error:.2f} cm\nMax Error: {max_error:.2f} cm',
             transform=plt.gca().transAxes, fontsize=12, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.7))

    return plt.gcf()


def save_figure(fig, filename='sim_to_real_demo.png'):
    """Save figure to file."""
    fig.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"Figure saved to: {filename}")
