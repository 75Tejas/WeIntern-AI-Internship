
import numpy as np


# ---------------------------------
# 1. Initialize weights and biases
# ---------------------------------

def initialize_parameters(input_size=784, hidden_size=64,
                          output_size=10, seed=42):

    rng = np.random.default_rng(seed)

    W1 = rng.standard_normal((input_size, hidden_size)) * np.sqrt(2.0 / input_size)
    b1 = np.zeros((1, hidden_size))

    W2 = rng.standard_normal((hidden_size, output_size)) * np.sqrt(1.0 / hidden_size)
    b2 = np.zeros((1, output_size))

    return {
        "W1": W1,
        "b1": b1,
        "W2": W2,
        "b2": b2
    }


# ---------------------------------
# 2. ReLU activation
# ---------------------------------

def relu(Z):

    return np.maximum(0, Z)


# ---------------------------------
# 3. Softmax activation
# ---------------------------------

def softmax(Z):

    shifted_Z = Z - np.max(Z, axis=1, keepdims=True)

    exp_values = np.exp(shifted_Z)

    probabilities = exp_values / np.sum(
        exp_values, axis=1, keepdims=True
    )

    return probabilities


# ---------------------------------
# 4. Forward propagation
# ---------------------------------

def forward_propagation(X, parameters):

    W1 = parameters["W1"]
    b1 = parameters["b1"]

    W2 = parameters["W2"]
    b2 = parameters["b2"]

    Z1 = X @ W1 + b1

    A1 = relu(Z1)

    Z2 = A1 @ W2 + b2

    A2 = softmax(Z2)

    cache = {
        "X": X,
        "Z1": Z1,
        "A1": A1,
        "Z2": Z2,
        "A2": A2
    }

    return A2, cache
def cross_entropy_loss(probabilities, targets):

    # Prevent log(0)
    probabilities = np.clip(probabilities, 1e-9, 1.0)

    # Calculate cross-entropy loss
    loss = -np.mean(
        np.sum(targets * np.log(probabilities), axis=1)
    )

    return loss


def backward_propagation(cache, parameters, targets):

    # Number of training examples in this batch
    m = targets.shape[0]

    W2 = parameters["W2"]

    # --------------------------------
    # Output layer gradients
    # --------------------------------

    dZ2 = (cache["A2"] - targets) / m

    dW2 = cache["A1"].T @ dZ2

    db2 = np.sum(dZ2, axis=0, keepdims=True)

    # --------------------------------
    # Hidden layer gradients
    # --------------------------------

    dA1 = dZ2 @ W2.T

    # Derivative of ReLU
    dZ1 = dA1 * (cache["Z1"] > 0)

    dW1 = cache["X"].T @ dZ1

    db1 = np.sum(dZ1, axis=0, keepdims=True)

    # Return all gradients
    gradients = {
        "dW1": dW1,
        "db1": db1,
        "dW2": dW2,
        "db2": db2
    }

    return gradients
def update_parameters(parameters, gradients, learning_rate):

    # Update weights of hidden layer
    parameters["W1"] -= learning_rate * gradients["dW1"]

    # Update hidden layer biases
    parameters["b1"] -= learning_rate * gradients["db1"]

    # Update output layer weights
    parameters["W2"] -= learning_rate * gradients["dW2"]

    # Update output layer biases
    parameters["b2"] -= learning_rate * gradients["db2"]

    return parameters