
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

from preprocess import prepare_dataset

from model import (
    initialize_parameters,
    forward_propagation,
    cross_entropy_loss,
    backward_propagation,
    update_parameters
)


# ---------------------------------
# Training configuration
# ---------------------------------

EPOCHS = 5
BATCH_SIZE = 128
LEARNING_RATE = 0.1


# ---------------------------------
# Evaluate model accuracy
# ---------------------------------

def evaluate(X, labels, parameters, batch_size=512):

    correct = 0

    for start in range(0, len(X), batch_size):

        end = start + batch_size

        X_batch = X[start:end]
        y_batch = labels[start:end]

        probabilities, _ = forward_propagation(
            X_batch, parameters
        )

        predictions = np.argmax(probabilities, axis=1)

        correct += np.sum(predictions == y_batch)

    accuracy = correct / len(X)

    return accuracy


# ---------------------------------
# Main training function
# ---------------------------------

def train():

    print("Loading and preparing MNIST data...")

    (
        X_train,
        y_train,
        y_train_encoded,
        X_test,
        y_test,
        _
    ) = prepare_dataset()

    print("\nInitializing neural network...")

    parameters = initialize_parameters()

    rng = np.random.default_rng(42)

    loss_history = []

    print("\nStarting training...\n")

    # Loop through epochs
    for epoch in range(EPOCHS):

        # Randomly shuffle training examples
        indices = rng.permutation(X_train.shape[0])

        epoch_loss = 0.0

        # Process mini-batches
        for start in range(0, X_train.shape[0], BATCH_SIZE):

            batch_indices = indices[start:start + BATCH_SIZE]

            X_batch = X_train[batch_indices]

            y_batch = y_train_encoded[batch_indices]

            # Forward propagation
            probabilities, cache = forward_propagation(
                X_batch, parameters
            )

            # Calculate loss
            loss = cross_entropy_loss(
                probabilities, y_batch
            )

            # Backpropagation
            gradients = backward_propagation(
                cache, parameters, y_batch
            )

            # Update weights and biases
            parameters = update_parameters(
                parameters, gradients, LEARNING_RATE
            )

            epoch_loss += loss * len(batch_indices)

        # Average loss for this epoch
        epoch_loss /= X_train.shape[0]

        loss_history.append(epoch_loss)

        print(
            f"Epoch {epoch + 1}/{EPOCHS} "
            f"- Loss: {epoch_loss:.4f}"
        )

    # ---------------------------------
    # Final testing
    # ---------------------------------

    print("\nEvaluating trained neural network...")

    test_accuracy = evaluate(
        X_test, y_test, parameters
    )

    print(f"\nTest Accuracy: {test_accuracy * 100:.2f}%")

    # ---------------------------------
    # Save trained model
    # ---------------------------------

    output_folder = Path("outputs")
    output_folder.mkdir(exist_ok=True)

    model_path = output_folder / "model_parameters.npz"

    np.savez_compressed(model_path, **parameters)

    print("\nModel saved at:", model_path)

    # ---------------------------------
    # Visualize training loss
    # ---------------------------------

    plt.figure(figsize=(8, 5))

    plt.plot(
        range(1, EPOCHS + 1),
        loss_history,
        marker="o"
    )

    plt.title("Training Loss Over Epochs")
    plt.xlabel("Epoch")
    plt.ylabel("Cross-Entropy Loss")

    plt.xticks(range(1, EPOCHS + 1))
    plt.grid(True)

    plt.savefig(output_folder / "training_loss.png")

    plt.close()

    print("Training graph saved successfully!")


if __name__ == "__main__":

    train()
