# Handwritten Digit Recognition Using Neural Network from Scratch

## Project Overview

This project implements a basic Artificial Neural Network from scratch using Python and NumPy to recognize handwritten digits from 0 to 9.

The project uses the MNIST dataset, which contains grayscale images of handwritten digits. Each image has a resolution of 28 × 28 pixels.

The objective is to understand and implement the fundamental concepts of neural networks, including forward propagation, activation functions, loss calculation, backpropagation, and gradient descent without using machine learning frameworks such as TensorFlow or PyTorch.

## Project Objectives

- Understand the fundamentals of artificial neural networks.
- Implement a neural network using NumPy.
- Perform forward propagation and backpropagation.
- Implement ReLU and Softmax activation functions.
- Calculate categorical cross-entropy loss.
- Train the model using mini-batch gradient descent.
- Evaluate performance using accuracy, precision, recall, F1-score, and a confusion matrix.
- Visualize training progress and predictions.

## Neural Network Architecture

The implemented neural network consists of:

**Input Layer:** 784 neurons (28 × 28 pixels)

**Hidden Layer:** 64 neurons with ReLU activation.

**Output Layer:** 10 neurons with Softmax activation, representing digits 0–9.

Architecture:

`784 → 64 (ReLU) → 10 (Softmax)`

## Technologies Used

- Python
- NumPy
- Matplotlib
- MNIST Dataset

The core neural network calculations and training algorithm are implemented using NumPy without TensorFlow, PyTorch, Keras, or Scikit-learn.

## Dataset

The project uses the MNIST handwritten digit dataset.

- Training images: 60,000
- Testing images: 10,000
- Image dimensions: 28 × 28
- Number of classes: 10 (digits 0–9)

The dataset is downloaded automatically when the data loader runs.

## Project Structure

```text
digit-recognition-numpy/
│
├── data/
│   └── raw/
├── src/
│   ├── data_loader.py
│   ├── inspect_mnist.py
│   ├── preprocess.py
│   ├── model.py
│   ├── test_model.py
│   ├── train.py
│   └── evaluate.py
│
├── outputs/
├── requirements.txt
├── README.md
└── .gitignore
```

## Model Training

The network is trained using:

- Epochs: 5
- Batch size: 128
- Learning rate: 0.1
- Loss function: Categorical Cross-Entropy
- Optimization: Mini-Batch Gradient Descent

## Model Performance

The model achieved the following results in the recorded training run:

| Evaluation Metric | Result |
|---|---:|
| Test Accuracy | 95.15% |
| Macro Precision | 95.13% |
| Macro Recall | 95.09% |
| Macro F1-score | 95.10% |

### Training Loss

The training loss decreased over five epochs:

| Epoch | Training Loss |
|---|---:|
| 1 | 0.5141 |
| 2 | 0.2843 |
| 3 | 0.2355 |
| 4 | 0.2026 |
| 5 | 0.1790 |

## Visualizations

The project generates the following visualizations:

- `training_loss.png` – Training loss over epochs.
- `confusion_matrix.png` – Actual versus predicted digit classifications.
- `predictions.png` – Sample handwritten digit predictions.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/digit-recognition-numpy.git
```

### 2. Open the project directory

```bash
cd digit-recognition-numpy
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Train the neural network

```bash
python src/train.py
```

### 7. Evaluate the trained model

```bash
python src/evaluate.py
```

The training and evaluation visualizations will be saved in the `outputs` directory.

## Learning Outcomes

Through this project, I developed an understanding of:

- How images are represented numerically.
- How neural network layers process input data.
- Matrix multiplication in neural networks.
- Activation functions and probability distributions.
- Loss calculation and backpropagation.
- Gradient descent and model optimization.
- Classification evaluation metrics.

## Conclusion

This project provided practical experience in implementing an artificial neural network from scratch using NumPy.

It helped develop a foundation in deep learning by implementing the mathematical operations involved in training and evaluating a neural network for handwritten digit classification.

## Author

MCA Student | Artificial Intelligence and Machine Learning

**Project:** AI Internship – Week 1

**Organization:** WEINTERN
