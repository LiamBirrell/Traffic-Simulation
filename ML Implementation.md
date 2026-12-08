## V2 Roadmap: Hybrid Composite MILP & 1D CNN Surrogate

V1 demonstrated that coupling a Gurobi Master Problem with a custom stochastic cellular automata simulator via Logic-Based Benders Decomposition improves network throughput by 12% over the fixed-timing baseline (3,187 vs. 2,845 vehicles). However, optimising 32,400+ second-by-second binary variables and running a full 1-hour simulation on every candidate solution creates a major computational bottleneck.

V2 focuses on scaling the optimisation engine by combining mathematical programming with deep learning in two main upgrades:

### 1. Composite-Variable Master Problem
Instead of deciding every traffic light state second by second, the 1-hour horizon will be broken into discrete time blocks (e.g., six 10-minute intervals). A dedicated pattern generator will build a library of pre-validated, constraint-compliant phase sequences—seeded with the V1 3,187-car schedule alongside structured splits and targeted local variations. Gurobi will then optimise over these composite block variables, drastically shrinking the search space while guaranteeing phase duration (20–90s) and incompatibility rules by construction.

### 2. PyTorch 1D CNN Gatekeeper inside Gurobi
To avoid wasting runtime simulating weak schedules, a lightweight 1D Convolutional Neural Network will be trained on 500–1,000 parallelised simulation runs to predict total throughput directly from a `(9, 3600)` binary schedule. The trained model will be embedded inside Gurobi's `MIPSOL` callback as a fast surrogate gatekeeper:
- **Weak candidates** (predicted well below the current best) are pruned immediately with lazy cuts using the CNN's estimate plus a safety buffer, skipping the simulator entirely.
- **Promising candidates** are passed to the full cellular automata simulator for exact throughput scoring and 75% lane-congestion feasibility cuts.

### Goal
Significantly cut down solver runtime and simulator calls per iteration, allowing Gurobi to explore far more of the solution space and push corridor throughput beyond the V1 3,187-car mark.