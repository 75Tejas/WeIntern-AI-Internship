
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

from preprocess import prepare_dataset
from model import forward_propagation


# Load the trained model
def load_model():

    model_path = Path("outputs/model_parameters.npz")

    if not model_path.exists():
        raise FileNotFoundError(
            "Trained model not found. Run train.py first."
        )

    saved_data = np.load(model_path)

    parameters = {
        key: saved_data[key]
        for key in ("W1", "b1", "W2", "b2")
    }

    return parameters


# Generate predictions in batches
def predict(X, parameters, batch_size=512):

    predictions = []

    for start in range(0, len(X), batch_size):

        X_batch = X[start:start + batch_size]

        probabilities, _ = forward_propagation(
            X_batch, parameters
        )

        batch_predictions = np.argmax(
            probabilities, axis=1
        )

        predictions.append(batch_predictions)

    return np.concatenate(predictions)


# Calculate confusion matrix
def calculate_confusion_matrix(actual, predicted):

    matrix = np.zeros((10, 10), dtype=int)

    np.add.at(matrix, (actual, predicted), 1)

    return matrix


# Calculate precision, recall and F1-score
def calculate_metrics(matrix):

    true_positive = np.diag(matrix).astype(float)

    predicted_count = matrix.sum(axis=0)
    actual_count = matrix.sum(axis=1)

    precision = np.divide(
        true_positive,
        predicted_count,
        out=np.zeros(10),
        where=predicted_count != 0
    )

    recall = np.divide(
        true_positive,
        actual_count,
        out=np.zeros(10),
        where=actual_count != 0
    )

    f1_score = np.divide(
        2 * precision * recall,
        precision + recall,
        out=np.zeros(10),
        where=(precision + recall) != 0
    )

    accuracy = true_positive.sum() / matrix.sum()

    return accuracy, precision, recall, f1_score


# Main evaluation
def main():

    print("Loading MNIST test data...")

    _, _, _, X_test, y_test, _ = prepare_dataset()

    print("Loading trained model...")

    parameters = load_model()

    print("Generating predictions...")

    predictions = predict(X_test, parameters)

    matrix = calculate_confusion_matrix(
        y_test, predictions
    )

    accuracy, precision, recall, f1 = calculate_metrics(
        matrix
    )

    print("\n========== MODEL EVALUATION ==========")

    print(f"Test Accuracy: {accuracy * 100:.2f}%")

    print("\nDigit-wise evaluation:")

    print("Digit | Precision | Recall | F1-score")

    for digit in range(10):

        print(
            f"{digit:5} | "
            f"{precision[digit]:9.4f} | "
            f"{recall[digit]:6.4f} | "
            f"{f1[digit]:8.4f}"
        )

    output_folder = Path("outputs")
    output_folder.mkdir(exist_ok=True)

    # Save confusion matrix
    plt.figure(figsize=(9, 7))

    plt.imshow(matrix, cmap="Blues")

    plt.title("Confusion Matrix")
    plt.xlabel("Predicted Digit")
    plt.ylabel("Actual Digit")

    plt.xticks(range(10))
    plt.yticks(range(10))

    plt.colorbar()

    for i in range(10):
        for j in range(10):

            plt.text(
                j, i, str(matrix[i, j]),
                ha="center",
                va="center",
                color="black"
            )

    plt.tight_layout()

    plt.savefig(
        output_folder / "confusion_matrix.png"
    )

    plt.close()

    # Save sample predictions
    fig, axes = plt.subplots(4, 5, figsize=(12, 9))

    for i, ax in enumerate(axes.flat):

        ax.imshow(
            X_test[i].reshape(28, 28),
            cmap="gray"
        )

        actual = y_test[i]
        predicted = predictions[i]

        ax.set_title(
            f"Actual: {actual} | Pred: {predicted}",
            color="green" if actual == predicted else "red"
        )

        ax.axis("off")

    plt.tight_layout()

    plt.savefig(
        output_folder / "predictions.png"
    )

    plt.close()

    print("\nEvaluation completed!")

    print("Saved: outputs/confusion_matrix.png")
    print("Saved: outputs/predictions.png")


if __name__ == "__main__":

    main()
