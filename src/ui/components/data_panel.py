"""
Data Panel Component

Manages the left panel of the application including:
- Excel file import
- Sheet selection
- Column filtering and selection
- Category color management
"""

import os
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGroupBox, QPushButton,
    QLabel, QListWidget, QListWidgetItem, QComboBox, QLineEdit
)
from PyQt6.QtCore import Qt
from src.ui.styles import ModernStyle
from src.i18n import _


class DataPanel:
    """Manages the data import and column selection panel."""
    
    def __init__(self, parent):
        """
        Initialize DataPanel.
        
        Args:
            parent: Reference to main window (ExcelProcessorApp)
        """
        self.parent = parent
        self.list_widget = None
        self.filter_input = None
        self.sheet_selector = None
        self.category_color_list = None
        
    def setup_panel(self, layout):
        """
        Setup the complete left panel UI.
        
        Args:
            layout: QVBoxLayout to add widgets to
        """
        # 1. Import Data Section
        self._setup_import_section(layout)
        
        # 2. Columns Section
        self._setup_columns_section(layout)
        
        # 3. Colors by Category Section
        self._setup_colors_section(layout)
    
    def _setup_import_section(self, layout):
        """Setup the import data section."""
        import_box = self.parent.create_group_box(_('import_data'))
        import_box.setObjectName("importBox")
        import_layout = QVBoxLayout()
        
        # Sheet selector
        sheet_layout = QHBoxLayout()
        self.parent.label_sheet = QLabel(f"{_('sheet')}:")
        sheet_layout.addWidget(self.parent.label_sheet)
        
        self.sheet_selector = QComboBox()
        self.sheet_selector.setEditable(True)
        self.sheet_selector.setInsertPolicy(QComboBox.InsertPolicy.NoInsert)
        self.sheet_selector.lineEdit().setReadOnly(True)
        self.sheet_selector.setEnabled(False)
        
        # Add arrow icon
        arrow_path = os.path.join(self.parent.base_dir, "assets", "arrow_down.svg")
        self.sheet_selector.setStyleSheet(f"""
            QComboBox::drop-down {{
                width: 35px;
                border-left: 1px solid {ModernStyle.BORDER};
            }}
            QComboBox::down-arrow {{
                image: url({arrow_path.replace(chr(92), '/')});
                width: 16px;
                height: 16px;
            }}
        """)
        
        sheet_layout.addWidget(self.sheet_selector)
        import_layout.addLayout(sheet_layout)
        
        # Load Excel button
        btn_open = self.parent.create_button(_('load_excel'), self.parent.load_excel)
        import_layout.addWidget(btn_open)
        
        import_box.setLayout(import_layout)
        layout.addWidget(import_box)
    
    def _setup_columns_section(self, layout):
        """Setup the columns selection section."""
        cols_box = self.parent.create_group_box(_('available_columns'))
        cols_box.setObjectName("colsBox")
        cols_layout = QVBoxLayout()
        
        # Filter input
        filter_layout = QHBoxLayout()
        self.filter_input = QComboBox()
        self.filter_input.setEditable(True)
        self.filter_input.setInsertPolicy(QComboBox.InsertPolicy.NoInsert)
        self.filter_input.lineEdit().setPlaceholderText(_('search_columns'))
        self.filter_input.currentTextChanged.connect(self.filter_columns)
        
        # Add arrow icon
        arrow_path = os.path.join(self.parent.base_dir, "assets", "arrow_down.svg")
        self.filter_input.setStyleSheet(f"""
            QComboBox::drop-down {{
                width: 35px;
                border-left: 1px solid {ModernStyle.BORDER};
            }}
            QComboBox::down-arrow {{
                image: url({arrow_path.replace(chr(92), '/')});
                width: 16px;
                height: 16px;
            }}
        """)
        
        self.parent.label_filter = QLabel(f"{_('filter')}:")
        filter_layout.addWidget(self.parent.label_filter)
        filter_layout.addWidget(self.filter_input)
        cols_layout.addLayout(filter_layout)
        
        # Column list
        self.list_widget = QListWidget()
        self.list_widget.setAlternatingRowColors(True)
        self.list_widget.setSelectionMode(QListWidget.SelectionMode.ExtendedSelection)
        self.list_widget.itemChanged.connect(self.parent.update_preview_real_time)
        self.list_widget.setMinimumHeight(200)
        self.list_widget.setStyleSheet("background-color: white;")
        cols_layout.addWidget(self.list_widget)
        
        # Select/Clear buttons
        sel_layout = QHBoxLayout()
        btn_select_all = QPushButton(_('select_all'))
        btn_select_all.clicked.connect(self.select_all_columns)
        btn_clear_all = QPushButton(_('clear_all'))
        btn_clear_all.clicked.connect(self.clear_all_columns)
        sel_layout.addWidget(btn_select_all)
        sel_layout.addWidget(btn_clear_all)
        cols_layout.addLayout(sel_layout)
        
        cols_box.setLayout(cols_layout)
        layout.addWidget(cols_box)
    
    def _setup_colors_section(self, layout):
        """Setup the colors by category section."""
        colors_box = self.parent.create_group_box(_('colors_by_category'))
        colors_box.setObjectName("colorsBox")
        colors_layout = QVBoxLayout()
        
        self.category_color_list = QListWidget()
        self.category_color_list.setAlternatingRowColors(True)
        self.category_color_list.itemDoubleClicked.connect(
            lambda item: self.parent.select_color_for_category(item.text())
        )
        colors_layout.addWidget(self.category_color_list)
        
        colors_box.setLayout(colors_layout)
        layout.addWidget(colors_box)
    
    def load_sheet_data(self, sheet_name):
        """
        Load data from a specific sheet.
        
        Args:
            sheet_name: Name of the sheet to load
        """
        success, msg = self.parent.processor.load_data(self.parent.file_path, sheet_name)
        
        if success:
            self.list_widget.clear()
            self.filter_input.clear()
            
            for col in self.parent.processor.get_columns():
                item = QListWidgetItem(col)
                item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
                item.setCheckState(Qt.CheckState.Unchecked)
                self.list_widget.addItem(item)
                self.filter_input.addItem(col)
            
            # Show initial preview in active session
            tabs = self.parent.get_active_internal_tabs()
            if tabs:
                preview_widget = tabs.widget(0)
                if hasattr(preview_widget, 'setRowCount'):  # Is QTableWidget
                    self.parent.update_table_preview_from_df_to_widget(
                        self.parent.processor.get_preview_head(),
                        preview_widget
                    )
            
            self.parent.btn_process.setEnabled(True)
            self.parent.statusBar().showMessage(msg)
        else:
            self.parent.show_notification("Error", msg, is_error=True)
    
    def filter_columns(self, text):
        """
        Filter columns based on search text.
        
        Args:
            text: Search text to filter by
        """
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            item.setHidden(not (text.lower() in item.text().lower() or not text))
    
    def select_all_columns(self):
        """Select all visible columns."""
        for i in range(self.list_widget.count()):
            if not self.list_widget.item(i).isHidden():
                self.list_widget.item(i).setCheckState(Qt.CheckState.Checked)
    
    def clear_all_columns(self):
        """Clear all column selections."""
        for i in range(self.list_widget.count()):
            self.list_widget.item(i).setCheckState(Qt.CheckState.Unchecked)
    
    def get_selected_columns(self):
        """
        Get list of selected column names.
        
        Returns:
            List of selected column names
        """
        selected = []
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            if item.checkState() == Qt.CheckState.Checked:
                selected.append(item.text())
        return selected
    
    def restore_column_selection(self, columns):
        """
        Restore column selection from a list.
        
        Args:
            columns: List of column names to select
        """
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            if item.text() in columns:
                item.setCheckState(Qt.CheckState.Checked)
            else:
                item.setCheckState(Qt.CheckState.Unchecked)
