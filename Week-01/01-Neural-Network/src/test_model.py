
import numpy as np

from model import initialize_parameters, forward_propagation


# Create five sample images with 784 values each
rng = np.random.default_rng(10)
X_sample = rng.random((5, 784))

# Initialize our neural network
parameters = initialize_parameters()

# Perform forward propagation
probabilities, cache = forward_propagation(
    X_sample, parameters
)

# Get the predicted digits
predictions = np.argmax(probabilities, axis=1)

print("Input shape:", X_sample.shape)

print("\nHidden layer output shape:",
      cache["A1"].shape)

print("\nOutput probabilities shape:",
      probabilities.shape)

print("\nPredicted digits:", predictions)

print("\nProbabilities for first image:")
print(np.round(probabilities[0], 4))

print("\nSum of probabilities for each image:")
print(np.sum(probabilities, axis=1))

print("\nNeural network forward propagation successful!")
                                      