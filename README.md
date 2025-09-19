### ODE Solution Representation using Qiskit Sampler
This project demonstrates how to solve a simple ordinary differential equation (ODE) and then represent its solution by encoding the values into the state of a quantum bit (qubit). It uses ```NumPy``` for the classical calculation and ```Qiskit``` for the quantum representation and measurement.

Note: This is not a quantum ODE solver. It is an educational tool to show how a set of classical values can be encoded as quantum state probabilities and then retrieved using the Qiskit ```Sampler``` primitive.

### The Problem: A Simple ODE
The script addresses the first-order ODE:
$$ \frac{dy}{dx} = -k \cdot y $$

With an initial condition of ```y(0) = 1```, the analytical solution is:
$$ y(x) = e^{-kx} $$

This solution is first calculated classically to serve as our baseline.

### The Quantum Representation
The core of this project is to take the continuous values from the classical solution ```y(x)``` and encode them into a quantum state. Since ```y(x) = e^{-kx}``` produces values between 0 and 1, it can be directly mapped to the probability of a qubit being measured in a specific state (e.g., the ```0⟩``` state).

**Encoding Method**
We use a single qubit and a Y-rotation gate (```RY```) to prepare the state. The probability of measuring a qubit in the ```|0⟩``` state after applying an ```RY(θ)``` gate to the initial ```|0⟩``` state is given by:
$$ P(|0⟩) = \cos^2\left(\frac{\theta}{2}\right) $$

To make this probability equal to our target value ```y```, we set:
$$ y = \cos^2\left(\frac{\theta}{2}\right) $$

Solving for the rotation angle ```θ```, we get:
$$ \theta = 2 \cdot \arccos\left(\sqrt{y}\right) $$

For each point ```(x, y)``` in our classical solution, we create a quantum circuit that applies an ```RY``` gate with the corresponding ```θ```.

**Measurement with Qiskit Sampler**
The ```qiskit.primitives.Sampler``` is an ideal tool for this task. It runs each circuit and returns the probability distribution of the measurement outcomes without needing to accumulate a large number of individual shots. We then extract the probability of the ```'0'``` outcome, which should closely match our original ```y``` value.

### How to Run the Code
**Prerequisites**
Ensure you have Python 3 installed, along with the following libraries:

- ```qiskit```

- ```numpy```

- ```matplotlib```

You can install them using pip:
```python
pip install qiskit numpy matplotlib
```
**Execution**
Save the code as ode_quantum_sampler.py.

Run the script from your terminal:
```python
python ode_solve.py
```
### Expected Output
The script will generate a plot comparing the exact classical solution to the values retrieved from the quantum sampler. The two lines should overlap almost perfectly, demonstrating the success of the encoding and retrieval process.