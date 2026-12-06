from matplotlib import pyplot as plt

class GraphBuilder:
    def __init__(self, x_values, y_values):
        self.x_values = x_values
        self.y_values = y_values

    def build_graph(self):
        plt.figure(figsize=(18, 5.5))
        plt.plot([i / (10 ** 6) for i in self.x_values], self.y_values)
        plt.xlabel("МГц, частота")
        plt.ylabel("ЭПР, кв. м.")
        plt.title("График зависимости ЭПР от частоты")
        plt.grid(True)
        plt.legend()
        plt.show()
