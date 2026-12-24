
import numpy as np

from data_loader import load_mnist


# STEP 1: Flatten and normalize images
def preprocess_images(images):

    # Check that the images have the expected dimensions
    if images.ndim != 3 or images.shape[1:] != (28, 28):
        raise ValueError("Expected images with shape (N, 28, 28)")

    # Flatten 28x28 images into 784 values
    flattened = images.reshape(images.shape[0], 784)

    # Convert to float32 for neural network calculations
    flattened = flattened.astype(np.float32)

    # Normalize pixel values between 0 and 1
    normalized = flattened / 255.0

    return normalized


# STEP 2: Convert labels into one-hot vectors
def one_hot_encode(labels, num_classes=10):

    labels = np.asarray(labels)

    if labels.ndim != 1:
        raise ValueError("Labels must be a one-dimensional array.")

    if labels.size and (
        labels.min() < 0 or labels.max() >= num_classes
    ):
        raise ValueError("Label is outside the valid class range.")

    # Create an array filled with zeros
    encoded = np.zeros(
        (labels.size, num_classes),
        dtype=np.float32
    )

    # Place 1 at the correct digit position
    encoded[np.arange(labels.size), labels.astype(np.int64)] = 1.0

    return encoded


# STEP 3: Prepare the complete dataset
def prepare_dataset():

    print("Loading MNIST dataset...")

    X_train, y_train, X_test, y_test = load_mnist()

    print("\nPreprocessing training images...")

    X_train = preprocess_images(X_train)

    print("Preprocessing testing images...")

    X_test = preprocess_images(X_test)

    print("Encoding training labels...")

    y_train_encoded = one_hot_encode(y_train)

    print("Encoding testing labels...")

    y_test_encoded = one_hot_encode(y_test)

    return (
        X_train,
        y_train,
        y_train_encoded,
        X_test,
        y_test,
        y_test_encoded
    )


# STEP 4: Test our preprocessing
if __name__ == "__main__":

    (
        X_train,
        y_train,
        y_train_encoded,
        X_test,
        y_test,
        y_test_encoded
    ) = prepare_dataset()

    print("\n========== PREPROCESSING RESULTS ==========")

    print("Training images:", X_train.shape)
    print("Training labels:", y_train.shape)
    print("Training one-hot labels:", y_train_encoded.shape)

    print("Testing images:", X_test.shape)
    print("Testing labels:", y_test.shape)
    print("Testing one-hot labels:", y_test_encoded.shape)

    print("\nMinimum pixel value:", X_train.min())
    print("Maximum pixel value:", X_train.max())

    print("\nFirst training label:", y_train[0])
    print("Its one-hot representation:", y_train_encoded[0])

    print("\nPreprocessing completed successfully!")

    