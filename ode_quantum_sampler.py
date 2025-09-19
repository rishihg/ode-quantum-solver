import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit.primitives import Sampler

def get_classical_solution(k, x_points):
    """
    Calculates the exact analytical solution for the ODE dy/dx = -k*y.

    Args:
        k (float): The constant in the ODE.
        x_points (np.ndarray): An array of x-values to solve for.

    Returns:
        np.ndarray: The corresponding y-values of the solution y = e^(-k*x).
    """
    return np.exp(-k * x_points)

def run_quantum_sampler(y_classical_points):
    """
    Encodes classical data points into quantum circuits and retrieves them
    using a Qiskit Sampler primitive.

    The value y (between 0 and 1) is encoded in the probability of measuring
    the |0> state after an RY rotation. P(|0>) = cos^2(theta/2) = y.

    Args:
        y_classical_points (np.ndarray): The classical y-values to be encoded.

    Returns:
        list: A list of the y-values retrieved from the quantum sampler.
    """
    circuits = []
    for y_val in y_classical_points:
        # Create a quantum circuit with one qubit and one classical bit.
        qc = QuantumCircuit(1, 1)
        
        # Calculate the rotation angle theta to encode y_val.
        # Ensure the argument to arccos is within the valid domain [-1, 1].
        y_clipped = np.clip(y_val, 0, 1)
        theta = 2 * np.arccos(np.sqrt(y_clipped))
        
        # Apply the Y-rotation gate.
        qc.ry(theta, 0)
        
        # Measure the qubit.
        qc.measure(0, 0)
        circuits.append(qc)

    # Initialize the Sampler primitive.
    sampler = Sampler()
    
    # Run the circuits and get the results.
    job = sampler.run(circuits)
    result = job.result()

    # Extract the probabilities of measuring the |0> state.
    y_quantum_points = []
    for quasi_dist in result.quasi_dists:
        # Get the dictionary of binary probabilities.
        probs = quasi_dist.binary_probabilities()
        # The probability of measuring '0' corresponds to our encoded y-value.
        y_prob = probs.get('0', 0)
        y_quantum_points.append(y_prob)
        
    return y_quantum_points

def plot_results(x_points, y_classical, y_quantum):
    """
    Plots the classical and quantum solutions for comparison.

    Args:
        x_points (np.ndarray): The x-values for the plot.
        y_classical (np.ndarray): The y-values from the classical solution.
        y_quantum (list): The y-values retrieved from the quantum sampler.
    """
    plt.figure(figsize=(10, 6))
    plt.plot(x_points, y_classical, 'o-', label='Classical Solution ($e^{-kx}$)', color='blue')
    plt.plot(x_points, y_quantum, 's--', label='Quantum Sampler Measurement', color='red')
    plt.xlabel('x')
    plt.ylabel('y(x)')
    plt.title('ODE Solution Encoded and Retrieved via Quantum Sampler')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show()

if __name__ == "__main__":
    # --- Configuration ---
    K_CONSTANT = 1.0
    NUM_POINTS = 10
    X_RANGE = (0, 3)
    
    # Generate the points for the x-axis.
    x_domain = np.linspace(X_RANGE[0], X_RANGE[1], NUM_POINTS)

    # 1. Get the classical solution.
    y_classical_solution = get_classical_solution(K_CONSTANT, x_domain)
    
    # 2. Encode the classical solution and run it on the quantum sampler.
    y_quantum_results = run_quantum_sampler(y_classical_solution)
    
    # 3. Plot both results for comparison.
    plot_results(x_domain, y_classical_solution, y_quantum_results)
