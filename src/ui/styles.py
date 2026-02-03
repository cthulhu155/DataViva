
class ModernStyle:
    # Modern and professional color palette
    PRIMARY = "#1e3a8a"      # Deep Blue
    PRIMARY_LIGHT = "#3b82f6" # Bright Blue
    SECONDARY = "#8b5cf6"    # Purple
    ACCENT = "#ec4899"       # Vibrant Pink
    SUCCESS = "#10b981"      # Emerald Green
    WARNING = "#f59e0b"      # Amber
    DANGER = "#ef4444"       # Red
    LIGHT_BG = "#f8fafc"     # Very Light Gray
    CARD_BG = "#ffffff"      # White
    DARK_TEXT = "#1e293b"    # Dark Gray
    LIGHT_TEXT = "#ffffff"   # White
    MUTED_TEXT = "#64748b"   # Medium Gray
    BORDER = "#e2e8f0"       # Light Gray
    BORDER_RADIUS = "8px"
    
    @staticmethod
    def get_stylesheet():
        return f"""
        /* === GLOBAL === */
        QWidget {{
            font-family: 'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            font-size: 10pt;
            color: {ModernStyle.DARK_TEXT};
        }}
        
        QMainWindow, QWidget#centralWidget {{
            background-color: {ModernStyle.LIGHT_BG};
        }}
        
        /* === GROUPBOX === */
        QGroupBox {{
            border: 1px solid {ModernStyle.BORDER};
            border-radius: {ModernStyle.BORDER_RADIUS};
            background-color: {ModernStyle.CARD_BG};
            margin-top: 2.5ex;
            margin-bottom: 12px;
            padding-top: 12px;
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            subcontrol-position: top left;
            left: 15px;
            padding: 6px 14px;
            color: {ModernStyle.LIGHT_TEXT};
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {ModernStyle.PRIMARY}, stop:1 {ModernStyle.PRIMARY_LIGHT});
            border-radius: 6px;
            font-size: 11pt;
            font-weight: 600;
            margin-top: -8px;
        }}
        
        /* Custom section titles */
        QGroupBox#importBox::title {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #1e3a8a, stop:1 #3b82f6);
        }}
        
        QGroupBox#colsBox::title {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #ea580c, stop:1 #fb923c);
        }}
        
        QGroupBox#analysisBox::title {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #059669, stop:1 #34d399);
        }}
        
        QGroupBox#vizBox::title {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #7c3aed, stop:1 #a78bfa);
        }}
        
        QGroupBox#valuesBox::title {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #c026d3, stop:1 #e879f9);
        }}
        
        QGroupBox#visualBox::title {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #0284c7, stop:1 #38bdf8);
        }}
        
        QGroupBox#colorsBox::title {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #475569, stop:1 #94a3b8);
        }}
        
        /* === BUTTONS === */
        QPushButton {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {ModernStyle.PRIMARY_LIGHT}, stop:1 {ModernStyle.PRIMARY});
            color: {ModernStyle.LIGHT_TEXT};
            border: none;
            border-radius: {ModernStyle.BORDER_RADIUS};
            padding: 10px 16px;
            font-weight: 600;
            font-size: 10pt;
        }}
        
        QPushButton:hover {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #60a5fa, stop:1 #2563eb);
        }}
        
        QPushButton:pressed {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #2563eb, stop:1 #1e40af);
        }}
        
        QPushButton:disabled {{
            background: #e2e8f0;
            color: #94a3b8;
        }}
        
        QPushButton#importantButton {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #f43f5e, stop:1 #e11d48);
            font-size: 11pt;
            padding: 12px 20px;
            font-weight: 700;
        }}
        
        QPushButton#importantButton:hover {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #fb7185, stop:1 #f43f5e);
        }}
        
        /* === LIST & TABLE === */
        QListWidget {{
            background-color: {ModernStyle.CARD_BG};
            border: 1px solid {ModernStyle.BORDER};
            border-radius: {ModernStyle.BORDER_RADIUS};
            padding: 4px;
            alternate-background-color: #f8fafc;
        }}
        
        QListWidget::item {{
            border-radius: 4px;
            padding: 6px 8px;
            margin: 2px 0px;
        }}
        
        QListWidget::item:hover {{
            background-color: #f1f5f9;
        }}
        
        QListWidget::item:selected {{
            background-color: {ModernStyle.PRIMARY_LIGHT};
            color: {ModernStyle.LIGHT_TEXT};
            font-weight: 600;
        }}
        
        QTableWidget {{
            background-color: {ModernStyle.CARD_BG};
            border: 1px solid {ModernStyle.BORDER};
            border-radius: {ModernStyle.BORDER_RADIUS};
            gridline-color: {ModernStyle.BORDER};
            selection-background-color: {ModernStyle.PRIMARY_LIGHT};
        }}
        
        QTableWidget::item {{
            padding: 6px;
        }}
        
        QTableWidget::item:selected {{
            background-color: {ModernStyle.PRIMARY_LIGHT};
            color: {ModernStyle.LIGHT_TEXT};
        }}
        
        QHeaderView::section {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {ModernStyle.PRIMARY}, stop:1 {ModernStyle.PRIMARY_LIGHT});
            color: {ModernStyle.LIGHT_TEXT};
            padding: 8px;
            border: none;
            font-weight: 600;
        }}
        
        /* === COMBOBOX === */
        QComboBox {{
            background-color: {ModernStyle.CARD_BG};
            border: 1px solid {ModernStyle.BORDER};
            border-radius: {ModernStyle.BORDER_RADIUS};
            padding: 8px 12px;
            min-height: 20px;
            color: {ModernStyle.DARK_TEXT};
            selection-background-color: {ModernStyle.PRIMARY_LIGHT};
            selection-color: {ModernStyle.LIGHT_TEXT};
        }}
        
        QComboBox:hover {{
            border-color: {ModernStyle.PRIMARY_LIGHT};
        }}
        
        QComboBox:focus {{
            border: 2px solid {ModernStyle.PRIMARY_LIGHT};
        }}
        
        QComboBox::drop-down {{
            subcontrol-origin: padding;
            subcontrol-position: center right;
            width: 35px;
            border-left: 1px solid {ModernStyle.BORDER};
            background-color: transparent;
        }}
        
        QComboBox::drop-down:hover {{
            background-color: #f1f5f9;
        }}
        
        QComboBox::down-arrow {{
            image: none;
        }}
        
        QComboBox::down-arrow:on {{
            top: 1px;
        }}
        
        QComboBox QAbstractItemView {{
            background-color: {ModernStyle.CARD_BG};
            border: 1px solid {ModernStyle.BORDER};
            border-radius: {ModernStyle.BORDER_RADIUS};
            selection-background-color: {ModernStyle.PRIMARY_LIGHT};
            selection-color: {ModernStyle.LIGHT_TEXT};
            padding: 4px;
            outline: none;
        }}
        
        QComboBox QAbstractItemView::item {{
            padding: 6px 12px;
            border-radius: 4px;
            color: {ModernStyle.DARK_TEXT};
        }}
        
        QComboBox QAbstractItemView::item:selected {{
            background-color: {ModernStyle.PRIMARY_LIGHT};
            color: {ModernStyle.LIGHT_TEXT};
        }}
        
        QComboBox QAbstractItemView::item:hover {{
            background-color: #e0f2fe;
            color: {ModernStyle.DARK_TEXT};
        }}
        
        /* === LINEEDIT === */
        QLineEdit {{
            background-color: {ModernStyle.CARD_BG};
            border: 1px solid {ModernStyle.BORDER};
            border-radius: {ModernStyle.BORDER_RADIUS};
            padding: 8px 12px;
            color: {ModernStyle.DARK_TEXT};
            selection-background-color: {ModernStyle.PRIMARY_LIGHT};
            selection-color: {ModernStyle.LIGHT_TEXT};
        }}
        
        QLineEdit:focus {{
            border: 2px solid {ModernStyle.PRIMARY_LIGHT};
        }}
        
        /* === CHECKBOX === */
        QCheckBox {{
            spacing: 8px;
            padding: 4px;
        }}
        
        QCheckBox::indicator {{
            width: 20px;
            height: 20px;
            border-radius: 4px;
            border: 2px solid {ModernStyle.BORDER};
            background-color: {ModernStyle.CARD_BG};
        }}
        
        QCheckBox::indicator:hover {{
            border-color: {ModernStyle.PRIMARY_LIGHT};
        }}
        
        QCheckBox::indicator:checked {{
            background-color: {ModernStyle.PRIMARY_LIGHT};
            border-color: {ModernStyle.PRIMARY_LIGHT};
        }}
        
        /* Checkboxes dentro de QListWidget */
        QListWidget::item QCheckBox::indicator:checked {{
            background-color: {ModernStyle.PRIMARY_LIGHT};
            border-color: {ModernStyle.PRIMARY_LIGHT};
        }}
        
        /* === TABS === */
        QTabWidget::pane {{
            border: 1px solid {ModernStyle.BORDER};
            border-radius: {ModernStyle.BORDER_RADIUS};
            background-color: {ModernStyle.CARD_BG};
            top: -1px;
        }}
        
        QTabBar::tab {{
            background-color: #e2e8f0;
            color: {ModernStyle.DARK_TEXT};
            border-top-left-radius: {ModernStyle.BORDER_RADIUS};
            border-top-right-radius: {ModernStyle.BORDER_RADIUS};
            min-width: 120px;
            padding: 10px 16px;
            margin-right: 4px;
            font-weight: 500;
        }}
        
        QTabBar::tab:hover {{
            background-color: #cbd5e1;
        }}
        
        QTabBar::tab:selected {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {ModernStyle.PRIMARY_LIGHT}, stop:1 {ModernStyle.PRIMARY});
            color: {ModernStyle.LIGHT_TEXT};
            font-weight: 600;
        }}
        
        /* === SCROLLBAR === */
        QScrollBar:vertical {{
            border: none;
            background: #f1f5f9;
            width: 12px;
            border-radius: 6px;
        }}
        
        QScrollBar::handle:vertical {{
            background: #cbd5e1;
            border-radius: 6px;
            min-height: 30px;
        }}
        
        QScrollBar::handle:vertical:hover {{
            background: #94a3b8;
        }}
        
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        
        QScrollBar:horizontal {{
            border: none;
            background: #f1f5f9;
            height: 12px;
            border-radius: 6px;
        }}
        
        QScrollBar::handle:horizontal {{
            background: #cbd5e1;
            border-radius: 6px;
            min-width: 30px;
        }}
        
        QScrollBar::handle:horizontal:hover {{
            background: #94a3b8;
        }}
        
        /* === SPLITTER === */
        QSplitter::handle {{
            background-color: {ModernStyle.BORDER};
            width: 3px;
        }}
        
        QSplitter::handle:hover {{
            background-color: {ModernStyle.PRIMARY_LIGHT};
        }}
        
        /* === STATUSBAR === */
        QStatusBar {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {ModernStyle.PRIMARY}, stop:1 {ModernStyle.PRIMARY_LIGHT});
            color: {ModernStyle.LIGHT_TEXT};
            font-weight: 500;
        }}
        
        /* === TOOLTIP === */
        QToolTip {{
            background-color: {ModernStyle.DARK_TEXT};
            color: {ModernStyle.LIGHT_TEXT};
            border: none;
            border-radius: 6px;
            padding: 6px 10px;
            opacity: 230;
        }}
        
        /* === PROGRESSBAR === */
        QProgressBar {{
            border: none;
            border-radius: {ModernStyle.BORDER_RADIUS};
            background-color: #e2e8f0;
            text-align: center;
            height: 24px;
            font-weight: 600;
        }}
        
        QProgressBar::chunk {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {ModernStyle.SUCCESS}, stop:1 #34d399);
            border-radius: {ModernStyle.BORDER_RADIUS};
        }}
        
        /* === LABELS === */
        QLabel {{
            color: {ModernStyle.DARK_TEXT};
        }}
        
        QLabel[heading="true"] {{
            font-size: 12pt;
            font-weight: 700;
            color: {ModernStyle.PRIMARY};
        }}
        """

