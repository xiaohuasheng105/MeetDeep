import numpy as np
import matplotlib.pylab as plt

def step_function(x):
    return np.array(x > 0, dtype=np.int64)

def sigmoid(x):
    return 1 / (1+ np.exp(-x))


def relu(x):
    return np.maximum(0,x)

a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
print(np.dot(a,b))