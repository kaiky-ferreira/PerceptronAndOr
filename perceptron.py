import numpy as np
import time

class Perceptron:
    def __init__(self):
        pass

    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))

    def train(self, inputs, outputs, learning_rate, epochs):
        self.inputs = inputs
        self.outputs = outputs
        self.learning_rate = learning_rate
        self.epochs = epochs

        w1, w2, w3, bias = np.random.uniform(-1, 1), np.random.uniform(-1, 1), np.random.uniform(-1, 1), np.random.uniform(-1, 1)

        for i in range(epochs):
            for j in range(len(inputs)):

                sigmoid = self.sigmoid((inputs[j][0] * w1) + (inputs[j][1] * w2) + (inputs[j][2] * w3) + bias)
                
                w1 = w1 + (learning_rate * (outputs[j][0] - sigmoid) * inputs[j] [0])
                w2 = w2 + (learning_rate * (outputs[j][0] - sigmoid) * inputs[j] [1])
                w3 = w3 + (learning_rate * (outputs[j][0] - sigmoid) * inputs[j] [2])
                bias = bias + (learning_rate * (outputs[j][0] - sigmoid))
        return w1, w2, w3, bias

    def predict(self, weights, x1, x2, x3):
            return 1 if self.sigmoid((x1 * weights[0]) + (x2 * weights[1]) + (x3 * weights[2]) + weights[3]) > 0.5 else 0


if __name__ == '__main__':
    inputs = [
        [0,0,0], [0,0,1], [0,1,0], [0,1,1],
        [1,0,0], [1,0,1], [1,1,0], [1,1,1]
    ]
    outputs = [[0], [0], [0], [0], [0], [0], [0], [1]]

    print(' ')
    for i in range(len(inputs)):
        print(inputs[i][0], inputs[i][1], inputs[i][2], '->', outputs[i][0])


    print( ' ')

    for i in range(len(inputs)):
        for j in range(len(inputs[i])):
            print(inputs[i][j], end=', ')
        print(' ')

    start = time.time() 

    perceptron = Perceptron()

    training = perceptron.train(inputs = inputs,
                               outputs = outputs,
                               learning_rate=0.05,
                               epochs=500)

    prediction = perceptron.predict(training, 1, 1, 1)

    end = time.time()

    print('OUTPUT ', prediction)
    print(f"Tempo de execução: {end - start:.4f} segundos")
