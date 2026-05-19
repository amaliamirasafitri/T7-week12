from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class ChartWidget(FigureCanvas):
    def __init__(self):
        self.figure = Figure(figsize=(5, 4))
        super().__init__(self.figure)

    def plot_bar(self, data):
        self.figure.clear()

        ax = self.figure.add_subplot(111)

        data.plot(kind='bar', ax=ax)

        ax.set_title("Total Penjualan per Product Line")
        ax.set_ylabel("Total Sales")

        self.draw()

    def plot_pie(self, data):
        self.figure.clear()

        ax = self.figure.add_subplot(111)

        data.plot(kind='pie', autopct='%1.1f%%', ax=ax)

        ax.set_title("Metode Pembayaran")

        self.draw()