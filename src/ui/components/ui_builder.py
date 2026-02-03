"""
Utilities for building UI elements.
"""

from PyQt6.QtWidgets import QGroupBox, QPushButton
from PyQt6.QtCore import Qt


class UIBuilder:
    """Class with static methods to create common UI elements."""
    
    @staticmethod
    def create_group_box(title):
        """Creates a QGroupBox with modern style."""
        group = QGroupBox(title)
        group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
                background: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        return group

    @staticmethod
    def create_button(text, on_click=None):
        """Creates a QPushButton with modern style."""
        btn = QPushButton(text)
        if on_click:
            btn.clicked.connect(on_click)
        return btn
    
    @staticmethod
    def block_signals(widgets, block):
        """Blocks/unblocks signals for a list of widgets."""
        for widget in widgets:
            if widget:
                widget.blockSignals(block)
