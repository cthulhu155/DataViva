"""
Centralized imports for the main window logic.
"""
import os
import sys
import ctypes
import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO

# PyQt6
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGroupBox,
    QPushButton, QFileDialog, QLabel, QListWidget, QListWidgetItem, QCheckBox,
    QColorDialog, QSplitter, QTableWidget, QTableWidgetItem, QTabWidget,
    QComboBox, QFrame, QScrollArea, QLineEdit, QProgressDialog, QApplication
)
from PyQt6.QtGui import QIcon, QFont, QPixmap, QCursor
from PyQt6.QtCore import Qt, QTimer

# Local
from src.ui.styles import ModernStyle
from src.services.data_processor import DataProcessor
from src.services.excel_handler import ExcelHandler
from src.utils.helpers import convert_color
from src.models.analysis_state import AnalysisState
from src.ui.components.notification_widget import NotificationWidget
from src.ui.components.ui_builder import UIBuilder
from src.ui.components.chart_preview import ChartPreviewGenerator
from src.ui.components.language_selector import LanguageSelector
from src.ui.components.session_manager import SessionManager
from src.ui.components.data_panel import DataPanel
from src.i18n import _, add_language_observer

# Define __all__ to force export of "_" which is otherwise hidden
__all__ = [name for name in globals().keys() if not name.startswith("_") or name == "_"]
