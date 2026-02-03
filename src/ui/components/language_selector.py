"""
Language selector widget.
"""

from PyQt6.QtWidgets import QComboBox
from PyQt6.QtCore import pyqtSignal
from src.i18n import get_language, set_language


class LanguageSelector(QComboBox):
    """Language selector with flags."""
    
    language_changed = pyqtSignal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
        self._connect_signals()
        
    def _setup_ui(self):
        """Configures the selector UI."""
        self.addItem("🇪🇸 Español", "es")
        self.addItem("🇺🇸 English", "en")
        
        current_lang = get_language()
        index = self.findData(current_lang)
        if index >= 0:
            self.setCurrentIndex(index)
        
        self.setStyleSheet("""
            QComboBox {
                padding: 5px 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                background: white;
                min-width: 150px;
                font-size: 11pt;
            }
            QComboBox:hover {
                border-color: #3498db;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #666;
                margin-right: 5px;
            }
        """)
    
    def _connect_signals(self):
        """Connects signals."""
        self.currentIndexChanged.connect(self._on_language_changed)
    
    def _on_language_changed(self, index):
        """Handles language change."""
        lang_code = self.itemData(index)
        if lang_code:
            set_language(lang_code)
            self.language_changed.emit(lang_code)
