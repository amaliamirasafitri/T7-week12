import sys
from PySide6.QtWidgets import QApplication
from ui.dashboard import DashboardWindow

app = QApplication(sys.argv)

window = DashboardWindow()
window.show()

sys.exit(app.exec())