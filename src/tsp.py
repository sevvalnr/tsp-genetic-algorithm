import numpy as np
import pandas as pd

class TSP:
    def __init__(self, filepath):
        self.cities = pd.read_csv(filepath).values

    def distance(self, path):
        dist = 0
        for i in range(len(path)):
            city1 = self.cities[path[i % len(path)]]
            city2 = self.cities[path[(i + 1) % len(path)]]
            dist += np.linalg.norm(city1 - city2)
        return dist
