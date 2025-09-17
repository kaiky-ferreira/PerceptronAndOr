import numpy as np
import time

class Perceptron:
    def __init__(self):
        pass

    def step(self, x):
        return 1 if x >= 0 else 0

    def train(self, inputs, outputs, learning_rate, epochs):
        self.inputs = inputs
        self.outputs = outputs
        self.learning_rate = learning_rate
        self.epochs = epochs

        w1, w2, bias, = np.random.uniform(-1, 1), np.random.uniform(-1, 1), np.random.uniform(-1, 1)

        for i in range(epochs):
            for j in range(len(inputs)):
                step = self.step((inputs[j][0] * w1) + (inputs[j][1] * w2) + bias)

                w1 = w1 + (learning_rate * (outputs[j][0] - step) * inputs[j] [0])
                w2 = w2 + (learning_rate * (outputs[j][0] - step) * inputs[j][1])
                bias = bias + (learning_rate * (outputs[j][0] - step))
        return w1, w2, bias

    def predict(self, weights, x1, x2):
            
            return self.step((x1 * weights[0]) + (x2 * weights[1]) + weights[2])


if __name__ == '__main__':

    inputs = [[0,0], [0,1], [1,0], [1,1]]
    outputs = [[0], [0], [0], [1]]

    print(' ')
    for i in range(len(inputs)):
        print(inputs[i][0], inputs[i][1], '->', outputs[i][0])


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

    prediction = perceptron.predict(training, 1, 1)

    end = time.time()

    print('OUTPUT ', prediction)
    print(f"Tempo de execução: {end - start:.4f} segundos")
