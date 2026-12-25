# Handwritten Digit Recognition
### Neural Network Built From Scratch Using Python & NumPy

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/MNIST-Dataset-orange" alt="MNIST">
  <img src="https://img.shields.io/badge/Accuracy-95.15%25-success" alt="Accuracy">
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen" alt="Status">
</p>

<p align="center">
  <b>A neural network implemented from scratch to recognize handwritten digits (0–9), using NumPy without TensorFlow or PyTorch.</b>
</p>

---

## 📌 Project Navigation

[Overview](#-overview) · [Architecture](#-neural-network-architecture) · [Results](#-model-performance) · [Installation](#-installation-and-usage) · [Visualizations](#-project-visualizations) · [Testing](#-evaluation) · [Future Improvements](#-future-improvements)

---

## 🎯 Overview

This project focuses on building a basic artificial neural network from scratch to classify handwritten digits using the **MNIST dataset**.

The model receives a grayscale image of a handwritten digit, processes its pixel values through a neural network, and predicts which digit (0–9) the image represents.

Unlike projects built using high-level deep learning frameworks, this implementation uses **Python and NumPy** to demonstrate the mathematical foundations and internal working of a neural network.

### Project Highlights

| Feature | Description |
|---|---|
| Dataset | MNIST handwritten digits |
| Input Image | 28 × 28 grayscale pixels |
| Input Features | 784 |
| Hidden Layer | 64 neurons |
| Output Classes | 10 digits (0–9) |
| Activation | ReLU and Softmax |
| Loss Function | Cross-Entropy |
| Optimization | Gradient Descent |
| Training Epochs | 5 |
| Test Accuracy | **95.15%** |

---

## 🧠 Neural Network Architecture

The network uses a simple feedforward architecture:

<p align="center">
  <b>784 Input Neurons → 64 Hidden Neurons → 10 Output Neurons</b>
</p>

| Layer | Size | Function |
|---|---:|---|
| Input Layer | 784 | Receives flattened image pixels |
| Hidden Layer | 64 | Extracts useful patterns using ReLU |
| Output Layer | 10 | Predicts digit probabilities using Softmax |

### How the Model Works

1. **Image Input:** A 28 × 28 image is converted into a 784-element vector.
2. **Forward Propagation:** Pixel values pass through the network layers.
3. **ReLU Activation:** Introduces non-linearity in the hidden layer.
4. **Softmax:** Converts output scores into class probabilities.
5. **Loss Calculation:** Cross-entropy measures prediction error.
6. **Backpropagation:** Calculates gradients to update network weights.
7. **Gradient Descent:** Adjusts parameters to reduce the loss.

### Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Matrix operations and neural network calculations |
| Matplotlib | Graphs and model visualizations |
| MNIST | Handwritten digit dataset |
| Git & GitHub | Version control and project hosting |

---

## 📊 Model Performance

The model was trained for five epochs. Training loss decreased consistently throughout the process.

### Training Loss

| Epoch | Training Loss |
|---|---:|
| 1 | 0.5141 |
| 2 | 0.2843 |
| 3 | 0.2355 |
| 4 | 0.2026 |
| 5 | 0.1790 |

### Final Evaluation

<p align="center">
  <img src="https://img.shields.io/badge/Test%20Accuracy-95.15%25-brightgreen?style=for-the-badge" alt="Test Accuracy">
</p>

| Metric | Result |
|---|---:|
| Correct Predictions | 9,515 |
| Total Test Images | 10,000 |
| Test Accuracy | **95.15%** |
| Macro Precision | 95.13% |
| Macro Recall | 95.09% |
| Macro F1-Score | 95.10% |

The model achieved 95.15% accuracy on the test dataset, demonstrating that a neural network implemented with basic numerical operations can perform handwritten digit classification effectively.

---

## 🖼️ Project Visualizations

The project includes visual outputs generated during training and evaluation.

### 1. Training Loss

Shows how the model's training loss decreases across five epochs.

![Training Loss](outputs/training_loss.png)

### 2. Model Predictions

Displays sample handwritten digit images alongside the model's predictions.

![Model Predictions](outputs/predictions.png)

### 3. Confusion Matrix

Visualizes the model's classification performance across all ten digit classes.

![Confusion Matrix](outputs/confusion_matrix.png)

---

## ⚙️ Installation and Usage

### Prerequisites

- Python 3.x
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/75Tejas/WeIntern-AI-Internship.git
```

### 2. Navigate to the project directory

```powershell
cd WeIntern-AI-Internship/Week-01/01-Neural-Network
```

### 3. Create a virtual environment

```powershell
python -m venv .venv
```

### 4. Activate the environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
pip install -r requirements.txt
```

### 6. Verify the environment

```powershell
python check_setup.py
```

### 7. Run the project

Run the training script from the `src` directory. The exact command depends on the training script's filename.

---

## 📁 Project Structure

```text
01-Neural-Network/
│
├── src/
│   └── Neural network source code
│
├── outputs/
│   ├── training_loss.png
│   ├── predictions.png
│   └── confusion_matrix.png
│
├── .gitignore
├── README.md
├── check_setup.py
├── requirements.txt
└── setup_test.png
```

---

## 🔍 Evaluation

The model was evaluated on the MNIST test dataset using multiple classification metrics.

| Evaluation Metric | Purpose |
|---|---|
| Accuracy | Measures overall correct predictions |
| Precision | Measures how many predicted labels were correct |
| Recall | Measures how many actual labels were identified correctly |
| F1-Score | Balances precision and recall |
| Confusion Matrix | Shows correct and incorrect classifications |

The evaluation covered all ten digit classes, from 0 through 9.

---

## 🎓 Learning Outcomes

Working on this project helped develop practical understanding of:

- Neural network fundamentals and architecture.
- Forward propagation and backpropagation.
- Matrix multiplication and vectorized operations.
- ReLU and Softmax activation functions.
- Cross-entropy loss.
- Gradient descent and parameter optimization.
- Model training and evaluation.
- Visualizing machine learning results.

---

## 🚀 Future Improvements

- Experiment with additional hidden layers and neurons.
- Compare different learning rates and optimizers.
- Improve classification accuracy through hyperparameter tuning.
- Build an interactive interface for handwritten digit prediction.
- Allow users to upload their own handwritten digit images.

---

## 👨‍💻 Author

**Tejas Vinayak Mahajan**

AI Engineering Intern — WEINTERN

**Project:** Basic Neural Network From Scratch  
**Domain:** Artificial Intelligence & Machine Learning  
**Language:** Python  
**Core Library:** NumPy

---

<p align="center">
  <b>Built with Python, NumPy, and a curiosity to understand how neural networks work.</b>
</p>

<p align="center">
  <a href="https://github.com/75Tejas/WeIntern-AI-Internship">← Back to Main Repository</a>
</p>
