
import sys
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

#Display installed versions
print("Python Version:", sys.version.split()[0])
print("NumPy Version:", np.__version__)
print("Matplotlib Version:", matplotlib.__version__)

#Three input features (imagine three pixel values)
inputs = np.array([0.2, 0.5, 0.9])

#Weights connecting 3 inputs to 2 neurons
weights = np.ones((3, 2))

#Bias for the two neurons
bias = np.zeros(2)

#Basic neural network calculation
output = inputs @ weights + bias

print("\nNeural Network Output:", output)
print("Output Shape:", output.shape)

#Test Matplotlib
plt.plot([1, 2, 3, 4], [1, 4, 9, 16])
plt.title("My First Python Graph")
plt.xlabel("Input")
plt.ylabel("Output")
plt.savefig("setup_test.png")
plt.close()



print("\nGraph successfully saved!")
