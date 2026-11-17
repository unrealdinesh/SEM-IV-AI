# Implement the back propagation algorithm.

import math
import random

def sigmoid(x):
    """Sigmoid activation function."""
    return 1.0 / (1.0 + math.exp(-x))

def sigmoid_derivative(output):
    """Derivative of sigmoid when output is already activated: sigma'(x) = sigma(x) * (1 - sigma(x))."""
    return output * (1.0 - output)

class NeuralNetwork:
    def __init__(self, input_nodes, hidden_nodes, output_nodes, lr=0.5):
        self.input_nodes = input_nodes
        self.hidden_nodes = hidden_nodes
        self.output_nodes = output_nodes
        self.lr = lr

        # Initialize weights and biases randomly between -1.0 and 1.0
        random.seed(42)
        self.w_input_hidden = [[random.uniform(-1, 1) for _ in range(hidden_nodes)] for _ in range(input_nodes)]
        self.bias_hidden = [random.uniform(-1, 1) for _ in range(hidden_nodes)]

        self.w_hidden_output = [[random.uniform(-1, 1) for _ in range(output_nodes)] for _ in range(hidden_nodes)]
        self.bias_output = [random.uniform(-1, 1) for _ in range(output_nodes)]

    def forward(self, inputs):
        """Forward pass through hidden and output layers."""
        self.inputs = inputs

        # 1. Input -> Hidden Layer
        self.hidden_outputs = []
        for j in range(self.hidden_nodes):
            net = sum(inputs[i] * self.w_input_hidden[i][j] for i in range(self.input_nodes)) + self.bias_hidden[j]
            self.hidden_outputs.append(sigmoid(net))

        # 2. Hidden -> Output Layer
        self.final_outputs = []
        for k in range(self.output_nodes):
            net = sum(self.hidden_outputs[j] * self.w_hidden_output[j][k] for j in range(self.hidden_nodes)) + self.bias_output[k]
            self.final_outputs.append(sigmoid(net))

        return self.final_outputs

    def backward(self, targets):
        """Backward pass: calculate gradients and update weights."""
        # 1. Output Layer Error & Gradient: delta_o = (target - output) * sigmoid'(output)
        output_deltas = []
        for k in range(self.output_nodes):
            error = targets[k] - self.final_outputs[k]
            delta = error * sigmoid_derivative(self.final_outputs[k])
            output_deltas.append(delta)

        # 2. Hidden Layer Error & Gradient: delta_h = (sum(w_jk * delta_k)) * sigmoid'(hidden_output)
        hidden_deltas = []
        for j in range(self.hidden_nodes):
            error = sum(self.w_hidden_output[j][k] * output_deltas[k] for k in range(self.output_nodes))
            delta = error * sigmoid_derivative(self.hidden_outputs[j])
            hidden_deltas.append(delta)

        # 3. Update Weights and Biases for Hidden -> Output
        for j in range(self.hidden_nodes):
            for k in range(self.output_nodes):
                self.w_hidden_output[j][k] += self.lr * output_deltas[k] * self.hidden_outputs[j]
        for k in range(self.output_nodes):
            self.bias_output[k] += self.lr * output_deltas[k]

        # 4. Update Weights and Biases for Input -> Hidden
        for i in range(self.input_nodes):
            for j in range(self.hidden_nodes):
                self.w_input_hidden[i][j] += self.lr * hidden_deltas[j] * self.inputs[i]
        for j in range(self.hidden_nodes):
            self.bias_hidden[j] += self.lr * hidden_deltas[j]

    def train(self, dataset, epochs=10000):
        """Train the neural network using backpropagation."""
        for epoch in range(epochs):
            total_error = 0.0
            for inputs, targets in dataset:
                outputs = self.forward(inputs)
                total_error += sum((targets[k] - outputs[k]) ** 2 for k in range(self.output_nodes))
                self.backward(targets)

            # Print loss every 2000 epochs
            if (epoch + 1) % 2000 == 0:
                mse = total_error / len(dataset)
                print(f"Epoch {epoch + 1}/{epochs} - Mean Squared Error: {mse:.6f}")


# --- Demonstration on XOR Problem ---
if __name__ == "__main__":
    # XOR truth table: non-linearly separable problem
    xor_data = [
        ([0, 0], [0]),
        ([0, 1], [1]),
        ([1, 0], [1]),
        ([1, 1], [0])
    ]

    print("=== Training Neural Network with Backpropagation (XOR) ===")
    # 2 inputs, 4 hidden nodes, 1 output node
    nn = NeuralNetwork(input_nodes=2, hidden_nodes=4, output_nodes=1, lr=0.5)
    nn.train(xor_data, epochs=10000)

    print("\n=== Testing Trained Model ===")
    print(f"{'Input':<10} | {'Target':<8} | {'Predicted (Raw)':<18} | {'Rounded'}")
    print("-" * 52)
    for inputs, targets in xor_data:
        pred = nn.forward(inputs)[0]
        print(f"{str(inputs):<10} | {targets[0]:<8} | {pred:<18.6f} | {round(pred)}")
