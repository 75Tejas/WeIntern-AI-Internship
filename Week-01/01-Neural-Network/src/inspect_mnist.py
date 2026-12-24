
import matplotlib.pyplot as plt
from pathlib import Path

from data_loader import load_mnist


# Load the dataset
X_train, y_train, X_test, y_test = load_mnist()


# Display the first 10 training images
fig, axes = plt.subplots(2, 5, figsize=(10, 5))

for ax, image, label in zip(
    axes.flat, X_train[:10], y_train[:10]
):

    ax.imshow(image, cmap="gray")

    ax.set_title(f"Label: {int(label)}")

    ax.axis("off")


plt.tight_layout()

# Save our visualization
output_folder = Path("outputs")
output_folder.mkdir(exist_ok=True)

plt.savefig(output_folder / "mnist_samples.png")

plt.show()

print("Image visualization saved successfully!")
