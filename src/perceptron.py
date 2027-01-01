
import numpy as np


class Perceptron:

    def __init__(self, learning_rate=1, max_epochs=100):
        self.learning_rate = learning_rate
        self.max_epochs = max_epochs

        self.w = None
        self.b = None

        self.history_ = {}

    def decision_function(self, X):
        pass


    def predict(self, X):
        pass


    def fit(self, X, y):
        pass
