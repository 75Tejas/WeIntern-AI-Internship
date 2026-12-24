
import gzip
import struct
from pathlib import Path
from urllib.request import urlretrieve

import numpy as np


# Location from which we download MNIST
BASE_URL = "https://storage.googleapis.com/cvdf-datasets/mnist/"

# Our four dataset files
DATA_FILES = {
    "train_images": "train-images-idx3-ubyte.gz",
    "train_labels": "train-labels-idx1-ubyte.gz",
    "test_images": "t10k-images-idx3-ubyte.gz",
    "test_labels": "t10k-labels-idx1-ubyte.gz"
}


# Create a directory and download a file if needed
def download_file(filename):

    data_folder = Path(__file__).resolve().parents[1] / "data" / "raw"
    data_folder.mkdir(parents=True, exist_ok=True)

    file_path = data_folder / filename

    # Avoid downloading the same file again
    if file_path.exists() and file_path.stat().st_size > 0:
        print(f"Already downloaded: {filename}")
        return file_path

    url = BASE_URL + filename

    print(f"Downloading: {filename}")

    try:
        urlretrieve(url, file_path)

    except Exception as error:
        if file_path.exists():
            file_path.unlink()

        raise RuntimeError(
            f"Could not download {filename}. "
            "Check your internet connection and try again."
        ) from error

    print(f"Downloaded successfully: {filename}")

    return file_path


# Read image data from a compressed MNIST file
def load_images(file_path):

    with gzip.open(file_path, "rb") as file:

        # Read the 16-byte image header
        header = file.read(16)

        if len(header) != 16:
            raise ValueError("Invalid MNIST image header.")

        magic, count, rows, cols = struct.unpack(
            ">IIII", header
        )

        # Check whether this is an image file
        if magic != 2051:
            raise ValueError("Invalid MNIST image file.")

        # Convert pixel bytes into a NumPy array
        images = np.frombuffer(
            file.read(), dtype=np.uint8
        ).copy()

        # Verify the number of pixels
        if images.size != count * rows * cols:
            raise ValueError("Image data size does not match header.")

        # Reshape into individual 28x28 images
        images = images.reshape(count, rows, cols)

        return images


# Read digit labels from a compressed MNIST file
def load_labels(file_path):

    with gzip.open(file_path, "rb") as file:

        # Read the 8-byte label header
        header = file.read(8)

        if len(header) != 8:
            raise ValueError("Invalid MNIST label header.")

        magic, count = struct.unpack(">II", header)

        if magic != 2049:
            raise ValueError("Invalid MNIST label file.")

        labels = np.frombuffer(
            file.read(), dtype=np.uint8
        ).copy()

        if labels.size != count:
            raise ValueError("Label count does not match header.")

        return labels


# Main function to load the complete dataset
def load_mnist():

    print("Preparing MNIST dataset...\n")

    train_images_path = download_file(DATA_FILES["train_images"])
    train_labels_path = download_file(DATA_FILES["train_labels"])

    test_images_path = download_file(DATA_FILES["test_images"])
    test_labels_path = download_file(DATA_FILES["test_labels"])

    print("\nReading dataset files...\n")

    X_train = load_images(train_images_path)
    y_train = load_labels(train_labels_path)

    X_test = load_images(test_images_path)
    y_test = load_labels(test_labels_path)

    print("MNIST dataset loaded successfully!")

    return X_train, y_train, X_test, y_test


# Run this file directly to test the dataset loader
if __name__ == "__main__":

    X_train, y_train, X_test, y_test = load_mnist()

    print("\n--- DATASET INFORMATION ---")

    print("Training images:", X_train.shape)
    print("Training labels:", y_train.shape)

    print("Testing images:", X_test.shape)
    print("Testing labels:", y_test.shape)

    print("\nPixel data type:", X_train.dtype)

    print("Minimum pixel value:", X_train.min())
    print("Maximum pixel value:", X_train.max())

    print("\nFirst 10 training labels:")
    print(y_train[:10])
