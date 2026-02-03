
import sys
from PyQt6.QtWidgets import QApplication, QStyleFactory
from src.ui.main_window import ExcelProcessorApp

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle(QStyleFactory.create('Fusion'))
    window = ExcelProcessorApp()
    window.show()
    sys.exit(app.exec())
