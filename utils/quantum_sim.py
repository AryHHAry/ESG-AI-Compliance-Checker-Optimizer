import pennylane as qml
from pennylane import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

def run_simulation(depth):
    """
    Runs a quantum-inspired simulation using PennyLane.
    This simulates 'multiverse' scenarios by creating a superposition of states
    and measuring the probability of 'Optimal' vs 'Suboptimal' outcomes.
    """
    num_qubits = 2 # Simple 2-qubit system for prototype speed
    dev = qml.device("default.qubit", wires=num_qubits)

    @qml.qnode(dev)
    def circuit(theta):
        # Create superposition
        qml.Hadamard(wires=0) 
        qml.Hadamard(wires=1)
        
        # Entangle based on depth
        for i in range(depth):
            qml.CNOT(wires=[0, 1])
            qml.RX(theta, wires=0)
            qml.RY(theta, wires=1)
            
        return qml.probs(wires=[0, 1])

    # Optimize or just run one shot
    # For this prototype, we just evaluating at a parameter
    # representing the "current state" (e.g., complexity of business loop)
    # A deeper depth = more complex entanglement = more varied scenarios
    
    current_param = 0.5 * depth # Dummy parameter mapping
    probs = circuit(current_param)
    
    # Map probabilities to scenarios
    # 00: High Risk, 01: Low Eff, 10: High Eff, 11: Optimized (Target)
    scenario_labels = ["High Risk", "Low Efficiency", "Moderate Success", "Quantum Optimized"]
    results = {label: float(prob) for label, prob in zip(scenario_labels, probs)}
    
    return results

def generate_multiverse_graph(depth):
    """
    Generates a NetworkX graph representing branching decision paths.
    """
    G = nx.DiGraph()
    root = "Start"
    G.add_node(root)
    
    # Create layers
    current_layer_nodes = [root]
    for i in range(min(depth, 4)): # Limit visual depth to 4 for clarity
        next_layer_nodes = []
        for node in current_layer_nodes:
            # Branch into 2 outcomes
            left = f"L{i+1}_{node}_A"
            right = f"L{i+1}_{node}_B"
            G.add_edge(node, left)
            G.add_edge(node, right)
            next_layer_nodes.extend([left, right])
        current_layer_nodes = next_layer_nodes
        
    return G

def plot_multiverse_graph(G):
    pos = nx.spring_layout(G)
    fig, ax = plt.subplots(figsize=(8, 6))
    nx.draw(G, pos, ax=ax, with_labels=False, node_size=50, node_color="#00ce7c", edge_color="#aaa", alpha=0.6)
    ax.set_title("Multiverse Scenario Branching (Quantum-Inspired)")
    return fig
