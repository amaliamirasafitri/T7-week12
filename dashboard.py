import pandas as pd

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QComboBox,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QFileDialog,
)

from chart.chart_widget import ChartWidget

class DashboardWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Dashboard Visualisasi Data")
        self.resize(1200, 700)

        # Load CSV
        self.df = pd.read_csv("data/supermarket_sales.csv")

        # Data filter awal
        self.filtered_df = self.df

        # Init UI
        self.init_ui()

        # Load tabel
        self.load_table(self.filtered_df)

        # Update chart
        self.update_chart()

    def init_ui(self):
        layout = QVBoxLayout()

        top_layout = QHBoxLayout()

        # Filter kota
        self.filter_combo = QComboBox()
        self.filter_combo.addItem("Semua")

        cities = self.df["City"].unique()

        for city in cities:
            self.filter_combo.addItem(city)

        self.filter_combo.currentTextChanged.connect(self.filter_data)

        # Tombol refresh
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.refresh_data)

        # Tombol export
        export_btn = QPushButton("Export Chart")
        export_btn.clicked.connect(self.export_chart)

        top_layout.addWidget(QLabel("Filter Kota:"))
        top_layout.addWidget(self.filter_combo)
        top_layout.addWidget(refresh_btn)
        top_layout.addWidget(export_btn)

        # Table
        self.table = QTableWidget()

        # Charts
        self.chart1 = ChartWidget()
        self.chart2 = ChartWidget()

        chart_layout = QHBoxLayout()

        chart_layout.addWidget(self.chart1)
        chart_layout.addWidget(self.chart2)

        layout.addLayout(top_layout)
        layout.addWidget(self.table)
        layout.addLayout(chart_layout)

        self.setLayout(layout)

    def load_table(self, data):
        self.table.setRowCount(len(data))
        self.table.setColumnCount(len(data.columns))

        self.table.setHorizontalHeaderLabels(data.columns)

        for row in range(len(data)):
            for col in range(len(data.columns)):
                item = QTableWidgetItem(str(data.iloc[row, col]))
                self.table.setItem(row, col, item)

    def update_chart(self):
        # Chart bar
        sales_data = self.filtered_df.groupby("Product line")["Quantity"].sum()
        
        # Chart pie
        payment_data = self.filtered_df["Payment"].value_counts()

        self.chart1.plot_bar(sales_data)

        self.chart2.plot_pie(payment_data)

    def filter_data(self):
        city = self.filter_combo.currentText()

        if city == "Semua":
            self.filtered_df = self.df
        else:
            self.filtered_df = self.df[self.df["City"] == city]

        self.load_table(self.filtered_df)

        self.update_chart()

    def refresh_data(self):
        self.df = pd.read_csv("data/supermarket_sales.csv")

        self.filtered_df = self.df

        self.load_table(self.filtered_df)

        self.update_chart()

    def export_chart(self):
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Chart",
            "",
            "PNG Files (*.png)"
        )

        if path:
            self.chart1.figure.savefig(path)