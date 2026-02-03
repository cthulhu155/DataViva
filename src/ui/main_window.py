
from src.ui.app_imports import *

class ExcelProcessorApp(QMainWindow):
    def __init__(self):
        super().__init__()

        # Setup Taskbar Icon (Windows)
        try:
            myappid = 'dataviva.app.v1'
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
        except Exception:
            pass

        # Robust pathing for Dev and PyInstaller
        if getattr(sys, 'frozen', False):
            # Running as bundled executable
            self.base_dir = sys._MEIPASS
        else:
            # Running in dev environment (src/ui/main_window.py)
            self.base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        
        self.logo_path = os.path.join(self.base_dir, "assets", "LogoS.png")
        
        # Services
        self.processor = DataProcessor()
        
        # UI State
        self.file_path = None
        self.chart_color = None
        self.category_colors = {}
        
        # Register language change observer
        add_language_observer(self._on_language_changed)
        
        self.initUI()

    def initUI(self):
        self.setWindowTitle(_('app_title'))
        if os.path.exists(self.logo_path):
            self.setWindowIcon(QIcon(self.logo_path))
        else:
            # Fallback to current working directory if pyinstaller bundle logic differs
            fallback_path = os.path.join(os.getcwd(), "assets", "LogoS.png")
            if os.path.exists(fallback_path):
                self.setWindowIcon(QIcon(fallback_path))
        self.setGeometry(200, 35, 1600, 900)

        # Central widget
        central_widget = QWidget()
        central_widget.setObjectName("centralWidget")
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(8)

        # Title bar
        self.setup_title_bar(main_layout)

        # Main Splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left panel
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 10, 0)
        left_layout.setSpacing(10)
        
        self.setup_left_panel(left_layout)
        
        # Wrap left panel in ScrollArea
        scroll_area_left = QScrollArea()
        scroll_area_left.setWidgetResizable(True)
        scroll_area_left.setWidget(left_panel)
        splitter.addWidget(scroll_area_left)

        # Right panel
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        self.setup_right_panel(right_layout)
        splitter.addWidget(right_panel)

        splitter.setSizes([600, 600])
        main_layout.addWidget(splitter)

        self.statusBar().showMessage("Listo para importar datos")
        self.setStyleSheet(ModernStyle.get_stylesheet())

    def setup_title_bar(self, parent_layout):
        title_frame = QFrame()
        title_frame.setMaximumHeight(70)
        title_frame.setStyleSheet(f"""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {ModernStyle.PRIMARY}, stop:1 {ModernStyle.PRIMARY_LIGHT});
            border-radius: {ModernStyle.BORDER_RADIUS};
        """)
        title_layout = QHBoxLayout(title_frame)
        title_layout.setContentsMargins(20, 10, 20, 10)
        
        if os.path.exists(self.logo_path):
            logo_label = QLabel()
            logo_pixmap = QPixmap(self.logo_path)
            if not logo_pixmap.isNull():
                logo_label.setPixmap(logo_pixmap.scaled(50, 50, Qt.AspectRatioMode.KeepAspectRatio, 
                                                        Qt.TransformationMode.SmoothTransformation))
                title_layout.addWidget(logo_label)
        
        # Title (will update with language)
        self.title_label = QLabel(_('app_title'))
        self.title_label.setStyleSheet(f"""
            color: {ModernStyle.LIGHT_TEXT}; 
            font-size: 20pt; 
            font-weight: 700;
            background: transparent;
        """)
        title_layout.addWidget(self.title_label)
        title_layout.addStretch()
        
        # Language selector
        self.language_selector = LanguageSelector()
        self.language_selector.setStyleSheet(f"""
            QComboBox {{
                color: {ModernStyle.LIGHT_TEXT};
                background: rgba(255, 255, 255, 0.2);
                border: 1px solid rgba(255, 255, 255, 0.3);
                padding: 5px 10px;
                border-radius: 6px;
                min-width: 120px;
                font-size: 10pt;
            }}
            QComboBox:hover {{
                background: rgba(255, 255, 255, 0.3);
            }}
            QComboBox::drop-down {{
                border: none;
            }}
        """)
        title_layout.addWidget(self.language_selector)
        
        title_layout.addSpacing(15)
        
        # File status (will update with language)
        self.file_status = QLabel(f"📁 {_('no_file')}")
        self.file_status.setStyleSheet(f"""
            color: {ModernStyle.LIGHT_TEXT}; 
            font-size: 10pt;
            background: rgba(255, 255, 255, 0.2);
            padding: 6px 12px;
            border-radius: 6px;
            font-weight: 500;
        """)
        title_layout.addWidget(self.file_status)
        
        parent_layout.addWidget(title_frame)

    def setup_left_panel(self, layout):
        # Initialize Data Panel
        self.data_panel = DataPanel(self)
        self.data_panel.setup_panel(layout)
        
        # Expose widgets for backward compatibility
        self.list_widget = self.data_panel.list_widget
        self.filter_input = self.data_panel.filter_input
        self.sheet_selector = self.data_panel.sheet_selector
        self.category_color_list = self.data_panel.category_color_list
        
        # 4. Analysis
        analysis_box = self.create_group_box(_('analysis_options'))
        analysis_box.setObjectName("analysisBox")
        analysis_layout = QVBoxLayout()
        
        self.chk_cruce = QCheckBox(_('cross_2_columns'))
        self.chk_cruce.stateChanged.connect(self.update_preview_real_time)
        analysis_layout.addWidget(self.chk_cruce)

        # Export options (nested)
        export_box = self.create_group_box(_('export_options'))
        export_box.setObjectName("exportBox")
        export_layout = QVBoxLayout()
        
        # 1. Tab Name (Always visible and editable)
        sheet_layout = QHBoxLayout()
        self.label_sheet_name = QLabel(f"{_('sheet_name_label')}:")
        sheet_layout.addWidget(self.label_sheet_name)
        self.sheet_name_input = QLineEdit()
        self.sheet_name_input.setText(_('analysis'))
        self.sheet_name_input.textChanged.connect(self.update_session_title_from_input)
        sheet_layout.addWidget(self.sheet_name_input)
        export_layout.addLayout(sheet_layout)

        # 2. File Options
        self.chk_new_sheet = QCheckBox(_('save_new_sheet'))
        self.chk_new_sheet.setChecked(True)
        self.chk_new_sheet.stateChanged.connect(self.toggle_file_options)
        export_layout.addWidget(self.chk_new_sheet)

        self.chk_new_file = QCheckBox(_('create_new_file'))
        self.chk_new_file.setChecked(False)
        self.chk_new_file.stateChanged.connect(self.toggle_file_options)
        export_layout.addWidget(self.chk_new_file)

        # File name container (visible only if chk_new_file is active)
        self.file_name_container = QWidget()
        file_layout = QHBoxLayout(self.file_name_container)
        file_layout.setContentsMargins(0, 0, 0, 0)
        self.label_file_name = QLabel(f"{_('file_name_label')}:")
        file_layout.addWidget(self.label_file_name)
        self.file_name_input = QLineEdit()
        self.file_name_input.setText("Reporte_DataViva")
        file_layout.addWidget(self.file_name_input)
        export_layout.addWidget(self.file_name_container)
        self.file_name_container.setVisible(False)

        export_box.setLayout(export_layout)
        analysis_layout.addWidget(export_box)

        # 3. Batch Processing
        self.chk_process_all = QCheckBox(f"📦 {_('process_all')}")
        self.chk_process_all.setChecked(False)
        self.chk_process_all.stateChanged.connect(self.toggle_batch_export_options)
        analysis_layout.addWidget(self.chk_process_all)

        # Batch info note (hidden by default)
        self.lbl_batch_info = QLabel("")
        self.lbl_batch_info.setWordWrap(True)
        self.lbl_batch_info.setStyleSheet(f"color: {ModernStyle.PRIMARY}; font-size: 11px; margin-left: 20px;")
        self.lbl_batch_info.setVisible(False)
        analysis_layout.addWidget(self.lbl_batch_info)

        analysis_box.setLayout(analysis_layout)
        layout.addWidget(analysis_box)

        # 5. Visualizations
        viz_box = self.create_group_box(_('visualizations'))
        viz_box.setObjectName("vizBox")
        viz_layout = QVBoxLayout()

        self.chk_graph = QCheckBox(f"📊 {_('column_chart')}")
        self.chk_graph.setChecked(True)
        self.chk_graph.stateChanged.connect(self.update_preview_real_time)
        viz_layout.addWidget(self.chk_graph)

        self.chk_bar_horizontal = QCheckBox(f"📈 {_('bar_chart')}")
        self.chk_bar_horizontal.setChecked(False)
        self.chk_bar_horizontal.stateChanged.connect(self.update_preview_real_time)
        viz_layout.addWidget(self.chk_bar_horizontal)

        self.chk_pie = QCheckBox(f"🥧 {_('pie_chart')}")
        self.chk_pie.setChecked(False)
        self.chk_pie.stateChanged.connect(self.update_preview_real_time)
        viz_layout.addWidget(self.chk_pie)

        viz_box.setLayout(viz_layout)
        layout.addWidget(viz_box)

        # 6. Show values as
        values_box = self.create_group_box(_('show_values_as'))
        values_box.setObjectName("valuesBox")
        values_layout = QVBoxLayout()

        self.chk_total = QCheckBox(_('total'))
        self.chk_total.setChecked(True)
        self.chk_total.stateChanged.connect(self.on_val_total_changed)
        values_layout.addWidget(self.chk_total)

        self.chk_percentage = QCheckBox(_('percentage'))
        self.chk_percentage.setChecked(False)
        self.chk_percentage.stateChanged.connect(self.on_val_percentage_changed)
        values_layout.addWidget(self.chk_percentage)

        self.chk_both = QCheckBox(_('both'))
        self.chk_both.setChecked(False)
        self.chk_both.stateChanged.connect(self.on_val_both_changed)
        values_layout.addWidget(self.chk_both)

        values_box.setLayout(values_layout)
        layout.addWidget(values_box)

        # 7. Visual Style
        visual_box = self.create_group_box(_('visual_style'))
        visual_box.setObjectName("visualBox")
        visual_layout = QVBoxLayout()

        self.chk_individual_bar = QCheckBox(_('individual_colors'))
        self.chk_individual_bar.setChecked(False)
        self.chk_individual_bar.stateChanged.connect(self.update_preview_real_time)
        visual_layout.addWidget(self.chk_individual_bar)

        self.btn_select_color = QPushButton(_('select_color'))
        self.btn_select_color.clicked.connect(self.select_chart_color)
        visual_layout.addWidget(self.btn_select_color)

        visual_box.setLayout(visual_layout)
        layout.addWidget(visual_box)

        # Process Button
        self.btn_process = QPushButton(_('process'))
        self.btn_process.setObjectName("importantButton")
        self.btn_process.clicked.connect(self.process_data)
        self.btn_process.setEnabled(False)
        self.btn_process.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        layout.addWidget(self.btn_process)
        layout.addStretch()



    def setup_right_panel(self, layout):
        # Initialize Session Manager
        self.session_manager = SessionManager(self)
        
        # Session Top Bar
        session_bar = QHBoxLayout()
        self.btn_new_session = QPushButton(f"➕ {_('new_session')}")
        self.btn_new_session.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_new_session.clicked.connect(self.session_manager.create_new_session)
        self.label_work_sessions = QLabel(f"<b>{_('work_sessions')}:</b>")
        session_bar.addWidget(self.label_work_sessions)
        session_bar.addWidget(self.btn_new_session)
        session_bar.addStretch()
        layout.addLayout(session_bar)

        # Main Tab Area (Each tab is a full Analysis)
        self.sessions_tab_widget = QTabWidget()
        self.sessions_tab_widget.setTabsClosable(True)
        self.sessions_tab_widget.tabCloseRequested.connect(self.session_manager.close_session)
        self.sessions_tab_widget.currentChanged.connect(self.session_manager.on_session_changed)
        layout.addWidget(self.sessions_tab_widget)
        
        # Create default first session
        self.session_manager.create_new_session()
    
    # Proxy properties for backward compatibility
    @property
    def sessions(self):
        return self.session_manager.sessions
    
    @property
    def active_session_index(self):
        return self.session_manager.active_session_index
    
    @active_session_index.setter
    def active_session_index(self, value):
        self.session_manager.active_session_index = value

    def create_new_session(self):
        """Creates a new analysis tab and its associated state"""
        self.session_manager.create_new_session()

    def close_session(self, index):
        """Closes a session"""
        self.session_manager.close_session(index)

    def on_session_changed(self, index):
        """Synchronizes the left panel with the selected session's state"""
        self.session_manager.on_session_changed(index)
        
    def save_current_ui_to_state(self, index=None):
        """Saves current UI configuration to the active session state"""
        self.session_manager.save_current_ui_to_state(index)
        
    def restore_ui_from_state(self, state: AnalysisState):
        """Restores left UI based on state"""
        self.session_manager.restore_ui_from_state(state)

    def block_signals_ui(self, block):
        """Helper to block signals during restoration"""
        self.list_widget.blockSignals(block)
        self.chk_cruce.blockSignals(block)
        self.chk_graph.blockSignals(block)
        self.chk_pie.blockSignals(block)
        self.chk_bar_horizontal.blockSignals(block)
        self.chk_total.blockSignals(block)
        self.chk_percentage.blockSignals(block)
        self.chk_both.blockSignals(block)
        self.sheet_name_input.blockSignals(block)
    
    def restore_column_selection(self, selected_cols):
        self.data_panel.restore_column_selection(selected_cols)

    # --- Helper creators ---
    def create_group_box(self, title):
        group_box = QGroupBox(title)
        group_box.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        return group_box

    def create_button(self, text, on_click):
        btn = QPushButton(text)
        btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        btn.clicked.connect(on_click)
        return btn

    def show_notification(self, title, message, is_error=False):
        """Shows a modern temporary notification"""
        return NotificationWidget.show(self, title, message, is_error)


    # --- Actions ---
    def load_excel(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Seleccionar Archivo Excel", "", "Excel Files (*.xlsx *.xls)")
        if file_path:
            self.file_path = file_path
            self.file_status.setText(f"✅ {os.path.basename(file_path)}")
            try:
                sheets = ExcelHandler.get_sheet_names(file_path)
                self.sheet_selector.clear()
                self.sheet_selector.addItems(sheets)
                self.sheet_selector.setEnabled(True)
                
                # Disconnect only specific signal if exists
                try:
                    self.sheet_selector.currentTextChanged.disconnect()
                except TypeError:
                    pass  # No signal connected
                
                self.sheet_selector.currentTextChanged.connect(self.load_sheet_data)
                self.load_sheet_data(sheets[0])
            except Exception as e:
                self.show_notification("Error", f"Fallo al abrir Excel: {e}", is_error=True)

    def get_active_internal_tabs(self):
        """Gets the internal QTabWidget of the current analysis session"""
        current_widget = self.sessions_tab_widget.currentWidget()
        if not current_widget: return None
        return current_widget.findChild(QTabWidget)

    def load_sheet_data(self, sheet_name):
        self.data_panel.load_sheet_data(sheet_name)

    def filter_columns(self, text):
        self.data_panel.filter_columns(text)

    def select_all_columns(self):
        self.data_panel.select_all_columns()

    def clear_all_columns(self):
        self.data_panel.clear_all_columns()

    def update_preview_both_selected(self):
        if self.chk_both.isChecked():
            self.chk_total.setChecked(True)
            self.chk_percentage.setChecked(True)
        self.update_preview_real_time()

    def select_chart_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.chart_color = (color.red() << 16) | (color.green() << 8) | color.blue()
            self.color_preview.setStyleSheet(
                f"background-color: rgb({color.red()}, {color.green()}, {color.blue()}); "
                f"border-radius: 12px; border: 1px solid #bdc3c7;"
            )
            self.update_preview_real_time()

    def select_color_for_category(self, category):
        color = QColorDialog.getColor()
        if color.isValid():
            self.category_colors[category] = (color.red() << 16) | (color.green() << 8) | color.blue()
            self.update_preview_real_time()

    def toggle_export_options(self, state):
        is_new_file = state == Qt.CheckState.Checked.value
        self.chk_new_sheet.setEnabled(not is_new_file)
        self.chk_new_sheet.setChecked(not is_new_file)
        
        # Show/Hide file name field
        self.file_name_container.setVisible(is_new_file)

    def toggle_batch_export_options(self, state):
        is_batch = self.chk_process_all.isChecked()
        
        # Hide or disable irrelevant options in batch mode
        # In batch it's always new file (or current file), but not individual sheets controlled same way
        self.chk_new_sheet.setEnabled(not is_batch)
        self.sheet_name_input.setEnabled(not is_batch)
        
        if is_batch:
            self.lbl_batch_info.setText(f"💡 <b>{_('note')}:</b> {_('batch_processing_info')}")
            self.lbl_batch_info.setVisible(True)
            # Force new file to avoid conflicts
            if not self.chk_new_file.isChecked():
                self.chk_new_file.setChecked(True)
        else:
            self.lbl_batch_info.setVisible(False)

    def toggle_file_options(self, state):
        """Shows/Hides file options with mutual exclusion"""
        sender = self.sender()
        
        # Block signals temporarily to avoid infinite recursion
        self.chk_new_file.blockSignals(True)
        self.chk_new_sheet.blockSignals(True)

        if sender == self.chk_new_file:
            if self.chk_new_file.isChecked():
                self.chk_new_sheet.setChecked(False)
                self.file_name_container.setVisible(True)
            else:
                # If new file unchecked, force new sheet
                self.chk_new_sheet.setChecked(True)
                self.file_name_container.setVisible(False)
                
        elif sender == self.chk_new_sheet:
            if self.chk_new_sheet.isChecked():
                self.chk_new_file.setChecked(False)
                self.file_name_container.setVisible(False)
            else:
                # If new sheet unchecked, force new file
                self.chk_new_file.setChecked(True)
                self.file_name_container.setVisible(True)
        
        # Unlock signals
        self.chk_new_file.blockSignals(False)
        self.chk_new_sheet.blockSignals(False)

    def on_val_total_changed(self, state):
        if self.chk_total.isChecked():
            self.chk_percentage.setChecked(False)
            self.chk_both.setChecked(False)
        self.update_preview_real_time()

    def on_val_percentage_changed(self, state):
        if self.chk_percentage.isChecked():
            self.chk_total.setChecked(False)
            self.chk_both.setChecked(False)
        self.update_preview_real_time()

    def on_val_both_changed(self, state):
        if self.chk_both.isChecked():
            self.chk_total.setChecked(False)
            self.chk_percentage.setChecked(False)
        self.update_preview_real_time()

    def select_chart_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.chart_color = color.name()
            # Create a color icon for the button
            pixmap = QPixmap(16, 16)
            pixmap.fill(color)
            self.btn_select_color.setIcon(QIcon(pixmap))
            self.update_preview_real_time()

    def select_color_for_category(self, category_text):
        # category_text comes as "Category (Color)" or just "Category"
        category = category_text.split(" (")[0]
        color = QColorDialog.getColor()
        if color.isValid():
            self.category_colors[category] = color.name()
            # Update visual list
            # This is a bit hacky, ideally regenerate list from source
            self.update_preview_real_time()

    def get_selected_columns(self):
        return self.data_panel.get_selected_columns()

    def update_preview_real_time(self, *args):
        # 1. Save current state before regenerating anything
        # (This ensures that if I switch tabs and come back, it's as I left it)
        self.save_current_ui_to_state()
    
        # 2. Get internal tabs of the active session
        internal_tabs = self.get_active_internal_tabs()
        if not internal_tabs: return

        # Save current active tab of the internal tab widget (e.g., Table, Pie Chart)
        current_tab_index = internal_tabs.currentIndex()
        
        # Clear only chart tabs (keep first 2: Preview and Data Table)
        while internal_tabs.count() > 2:
            internal_tabs.removeTab(2)
        
        # Tab 0: Data Preview (raw data)
        # (Updated on load, not every time, but we can refresh if needed)
        
        # Logic for "what data to calculate" for Data Table (Tab 1)
        selected = self.get_selected_columns()
        analysis_widget = internal_tabs.widget(1)
        
        if not selected:
            # No selection: show message in Data Table
            if isinstance(analysis_widget, QTableWidget):
                analysis_widget.clear()
                analysis_widget.setRowCount(1)
                analysis_widget.setColumnCount(1)
                analysis_widget.setItem(0, 0, QTableWidgetItem("Seleccione columnas para análisis"))
            # Restore active tab
            if current_tab_index < internal_tabs.count():
                internal_tabs.setCurrentIndex(current_tab_index)
            return

        is_cruce = self.chk_cruce.isChecked()
        if is_cruce:
            if len(selected) != 2:
                # Show error message
                if isinstance(analysis_widget, QTableWidget):
                    analysis_widget.clear()
                    analysis_widget.setRowCount(1)
                    analysis_widget.setColumnCount(1)
                    analysis_widget.setItem(0, 0, QTableWidgetItem("Select exactly 2 columns for crossover"))
                # Restore active tab
                if current_tab_index < internal_tabs.count():
                    internal_tabs.setCurrentIndex(current_tab_index)
                return
            table_data = self.processor.calculate_cross_tab(selected[0], selected[1])
        else:
            table_data = self.processor.calculate_frequency(selected[0])

        if not table_data:
            # Sin datos
            if isinstance(analysis_widget, QTableWidget):
                analysis_widget.clear()
                analysis_widget.setRowCount(1)
                analysis_widget.setColumnCount(1)
                analysis_widget.setItem(0, 0, QTableWidgetItem("Sin datos"))
            # Restore active tab
            if current_tab_index < internal_tabs.count():
                internal_tabs.setCurrentIndex(current_tab_index)
            return

        # Update category list for colors
        self.category_color_list.clear() # Global (left panel), filled with active session data
        for row in table_data[1:]:  # skip header
            if row[0] != "Total":
                self.category_color_list.addItem(str(row[0]))

        # Update Data Table (second tab) with analysis
        if isinstance(analysis_widget, QTableWidget):
            self.update_table_preview_to_widget(table_data, analysis_widget)

        # Create chart tabs based on selected visualizations
        if self.chk_graph.isChecked():
            chart_label = QLabel()
            chart_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            chart_label.setMinimumHeight(300)
            self.generate_matplotlib_preview_to_label(table_data, chart_label, "column")
            internal_tabs.addTab(chart_label, _('column_chart_tab'))

        if self.chk_bar_horizontal.isChecked():
            chart_label = QLabel()
            chart_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            chart_label.setMinimumHeight(300)
            self.generate_matplotlib_preview_to_label(table_data, chart_label, "barh")
            internal_tabs.addTab(chart_label, _('bar_chart_tab'))

        if self.chk_pie.isChecked():
            chart_label = QLabel()
            chart_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            chart_label.setMinimumHeight(300)
            self.generate_matplotlib_preview_to_label(table_data, chart_label, "pie")
            internal_tabs.addTab(chart_label, _('pie_chart_tab'))

        # Restore active tab (if valid)
        if current_tab_index < internal_tabs.count():
            internal_tabs.setCurrentIndex(current_tab_index)
        else:
            # If previous tab no longer exists, go to last
            internal_tabs.setCurrentIndex(internal_tabs.count() - 1)

    def update_table_preview_from_df_to_widget(self, df, widget):
        widget.clear()
        widget.setRowCount(len(df))
        widget.setColumnCount(len(df.columns))
        widget.setHorizontalHeaderLabels(df.columns.tolist())
        for i in range(len(df)):
            for j in range(len(df.columns)):
                widget.setItem(i, j, QTableWidgetItem(str(df.iat[i, j])))

    def update_table_preview_to_widget(self, table_data, widget):
        headers = table_data[0]
        data = table_data[1:]
        widget.clear()
        widget.setRowCount(len(data))
        widget.setColumnCount(len(headers))
        widget.setHorizontalHeaderLabels(headers)
        for i, row in enumerate(data):
            for j, val in enumerate(row):
                widget.setItem(i, j, QTableWidgetItem(str(val)))

    def generate_matplotlib_preview(self, table_data):
        """Generates chart preview using matplotlib"""
        # Determine selected chart type
        chart_type = None
        if self.chk_graph.isChecked(): chart_type = "column"
        elif self.chk_pie.isChecked(): chart_type = "pie"
        elif self.chk_bar_horizontal.isChecked(): chart_type = "barh"
        
        # Prepare options
        chart_options = {
            'chart_type': chart_type,
            'show_total': self.chk_total.isChecked(),
            'show_percentage': self.chk_percentage.isChecked(),
            'show_both': self.chk_both.isChecked(),
            'individual_colors': self.chk_individual_bar.isChecked(),
            'base_color': self.chart_color
        }
        
        # Delegate to specialized component
        ChartPreviewGenerator.generate_preview(table_data, chart_options, self.chart_preview)

    def generate_matplotlib_preview_to_label(self, table_data, label_widget, chart_type):
        """Generates chart preview in a specific label with a given chart type"""
        chart_options = {
            'chart_type': chart_type,
            'show_total': self.chk_total.isChecked(),
            'show_percentage': self.chk_percentage.isChecked(),
            'show_both': self.chk_both.isChecked(),
            'individual_colors': self.chk_individual_bar.isChecked(),
            'base_color': self.chart_color
        }
        ChartPreviewGenerator.generate_preview(table_data, chart_options, label_widget)




    def on_val_total_changed(self, state):
        """Exclusivity: If Total is selected, uncheck others"""
        if self.chk_total.isChecked():
            self.chk_percentage.setChecked(False)
            self.chk_both.setChecked(False)
        self.update_preview_real_time()

    def on_val_percentage_changed(self, state):
        """Exclusivity: If Percentage is selected, uncheck others"""
        if self.chk_percentage.isChecked():
            self.chk_total.setChecked(False)
            self.chk_both.setChecked(False)
        self.update_preview_real_time()

    def on_val_both_changed(self, state):
        """Exclusivity: If Both is selected, uncheck others"""
        if self.chk_both.isChecked():
            self.chk_total.setChecked(False)
            self.chk_percentage.setChecked(False)
        self.update_preview_real_time()
    
    def _on_language_changed(self, lang_code):
        """Updates the entire UI when language changes."""
        # Window title
        self.setWindowTitle(_('app_title'))
        
        # Title label
        self.title_label.setText(_('app_title'))
        
        # File status
        if self.file_path:
            filename = os.path.basename(self.file_path)
            self.file_status.setText(f"📁 {filename}")
        else:
            self.file_status.setText(f"📁 {_('no_file')}")
        
        # Update translatable widgets if they exist
        self._update_translatable_widgets()
        
        # Show notification
        msg_key = 'language_changed_es' if lang_code == 'es' else 'language_changed_en'
        NotificationWidget.show(
            self, 
            _('language'),
            _(msg_key),
            False,
            2000
        )
    
    def _update_translatable_widgets(self):
        """Updates all widgets containing translatable text."""
        # Update buttons if they exist
        if hasattr(self, 'btn_open'):
            self.btn_open.setText(_('load_excel'))
        
        if hasattr(self, 'btn_new_session'):
            self.btn_new_session.setText(f"➕ {_('new_session')}")
        
        if hasattr(self, 'btn_process'):
            self.btn_process.setText(_('process'))
        
        if hasattr(self, 'btn_select_all'):
            self.btn_select_all.setText(_('select_all'))
        
        if hasattr(self, 'btn_clear_all'):
            self.btn_clear_all.setText(_('clear_all'))
        
        if hasattr(self, 'btn_color'):
            self.btn_color.setText(_('select_color'))
        
        # Update chart checkboxes
        if hasattr(self, 'chk_graph'):
            self.chk_graph.setText(_('column_chart'))
        
        if hasattr(self, 'chk_pie'):
            self.chk_pie.setText(_('pie_chart'))
        
        if hasattr(self, 'chk_bar_horizontal'):
            self.chk_bar_horizontal.setText(_('horizontal_bar'))
        
        # Update value checkboxes
        if hasattr(self, 'chk_total'):
            self.chk_total.setText(_('show_total'))
        
        if hasattr(self, 'chk_percentage'):
            self.chk_percentage.setText(_('show_percentage'))
        
        if hasattr(self, 'chk_both'):
            self.chk_both.setText(_('show_both'))
        
        # Update export checkboxes
        if hasattr(self, 'chk_individual_bar'):
            self.chk_individual_bar.setText(_('individual_colors'))
        
        if hasattr(self, 'chk_cruce'):
            self.chk_cruce.setText(_('cross_2_columns'))
        
        if hasattr(self, 'chk_new_sheet'):
            self.chk_new_sheet.setText(_('save_new_sheet'))
        
        if hasattr(self, 'chk_new_file'):
            self.chk_new_file.setText(_('create_new_file'))
        
        if hasattr(self, 'chk_process_all'):
            self.chk_process_all.setText(f"📦 {_('process_all')}")
        
        # Update Labels
        if hasattr(self, 'label_sheet'):
            self.label_sheet.setText(f"{_('sheet')}:")
        
        if hasattr(self, 'label_filter'):
            self.label_filter.setText(f"{_('filter')}:")
            
        if hasattr(self, 'label_sheet_name'):
            self.label_sheet_name.setText(f"{_('sheet_name_label')}:")
            
        if hasattr(self, 'label_file_name'):
            self.label_file_name.setText(f"{_('file_name_label')}:")
            
        if hasattr(self, 'lbl_batch_info') and self.lbl_batch_info.isVisible():
            self.lbl_batch_info.setText(f"💡 <b>{_('note')}:</b> {_('batch_processing_info')}")

        if hasattr(self, 'label_work_sessions'):
            self.label_work_sessions.setText(f"<b>{_('work_sessions')}:</b>")
        
        # Update placeholders
        if hasattr(self, 'filter_input') and hasattr(self.filter_input, 'lineEdit'):
            self.filter_input.lineEdit().setPlaceholderText(_('search_columns'))
        
        if hasattr(self, 'sheet_name_input') and not self.sheet_name_input.text():
            self.sheet_name_input.setText(_('analysis'))
        
        # Update GroupBoxes (searching by objectName)
        for group_box in self.findChildren(QGroupBox):
            obj_name = group_box.objectName()
            if obj_name == "importBox":
                group_box.setTitle(_('import_data'))
            elif obj_name == "colsBox":
                group_box.setTitle(_('available_columns'))
            elif obj_name == "colorsBox":
                group_box.setTitle(_('colors_by_category'))
            elif obj_name == "analysisBox":
                group_box.setTitle(_('analysis_options'))
            elif obj_name == "exportBox":
                group_box.setTitle(_('export_options'))
            elif obj_name == "vizBox":
                group_box.setTitle(_('visualizations'))
            elif obj_name == "valuesBox":
                group_box.setTitle(_('show_values_as'))
            elif obj_name == "visualBox":
                group_box.setTitle(_('visual_style'))
        
        # Update internal tabs for each session (Preview, Data Table)
        if hasattr(self, 'sessions_tab_widget'):
            for i in range(self.sessions_tab_widget.count()):
                # Get the container of each session
                container = self.sessions_tab_widget.widget(i)
                if container:
                    # Find internal QTabWidget
                    internal_tabs = container.findChild(QTabWidget)
                    if internal_tabs:
                        # Update internal tab names
                        if internal_tabs.count() >= 1:
                            internal_tabs.setTabText(0, _('preview_tab'))
                        if internal_tabs.count() >= 2:
                            internal_tabs.setTabText(1, _('data_tab'))
                        if internal_tabs.count() >= 3:
                            # Attempt to update chart tabs if they exist
                            for j in range(2, internal_tabs.count()):
                                tab_text = internal_tabs.tabText(j)
                                if "Columnas" in tab_text or "Columns" in tab_text:
                                    internal_tabs.setTabText(j, _('column_chart_tab'))
                                elif "Barras" in tab_text or "Bars" in tab_text:
                                    internal_tabs.setTabText(j, _('bar_chart_tab'))
                                elif "Pastel" in tab_text or "Pie" in tab_text:
                                    internal_tabs.setTabText(j, _('pie_chart_tab'))
                
                # Attempt to update session name if default
                current_name = self.sessions_tab_widget.tabText(i)
                if current_name.startswith("Análisis ") or current_name.startswith("Analysis "):
                    try:
                        number = current_name.split(" ")[1]
                        new_name = f"{_('analysis')} {number}"
                        self.sessions_tab_widget.setTabText(i, new_name)
                        # Also update state if matching
                        if i < len(self.sessions):
                            self.sessions[i].name = new_name
                            self.sessions[i].sheet_name = new_name
                            # If active session, update input
                            if i == self.sessions_tab_widget.currentIndex():
                                self.sheet_name_input.setText(new_name)
                    except:
                        pass # If not standard format, ignore
        
        # Update preview if necessary
        if hasattr(self, 'chart_preview'):
            current_text = self.chart_preview.text()
            if current_text == "Sin datos para graficar" or current_text == "No data to chart":
                self.chart_preview.setText(_('no_chart_data'))
            elif current_text == "No hay gráfico visual seleccionado" or current_text == "No chart type selected":
                self.chart_preview.setText(_('no_chart_selected'))

    def update_session_title_from_input(self, text):
        """Updates current tab name based on input"""
        idx = self.sessions_tab_widget.currentIndex()
        if idx >= 0 and idx < len(self.sessions):
            clean_name = text.strip() or f"{_('analysis')} {idx+1}"
            self.sessions[idx].name = clean_name
            self.sessions[idx].sheet_name = clean_name
            self.sessions_tab_widget.setTabText(idx, clean_name)

    def process_data(self):
        # 1. Ensure active session has everything saved
        self.save_current_ui_to_state()
        
        selected_sessions = []
        is_batch = self.chk_process_all.isChecked()
        
        if is_batch:
            # Process ALL sessions
            selected_sessions = self.sessions
        else:
            # Process ONLY active session
            idx = self.sessions_tab_widget.currentIndex()
            if idx >= 0: selected_sessions = [self.sessions[idx]]
            
        if not selected_sessions: return

        # --- NAME SANITIZATION ---
        # Ensure no repeated names to avoid tab collisions in Excel
        used_names = {}
        for session in selected_sessions:
            base_name = session.sheet_name.strip() or session.name
            if base_name in used_names:
                count = used_names[base_name]
                used_names[base_name] += 1
                unique_name = f"{base_name} ({count})"
                session.sheet_name = unique_name # Temporary adjustment for export
            else:
                used_names[base_name] = 1
                session.sheet_name = base_name
        # -------------------------

        # Global File Configuration
        # If new file, define ONCE for first session
        # Subsequent sessions will append to that same file.
        global_new_file_option = self.chk_new_file.isChecked()
        target_output_path = ""
        
        if global_new_file_option:
            # Ask user where to save
            default_name = self.file_name_input.text().strip() or "Reporte_DataViva"
            if not default_name.endswith(".xlsx"): default_name += ".xlsx"
            
            initial_dir = os.path.dirname(self.file_path) if self.file_path else os.path.expanduser("~")
            initial_path = os.path.join(initial_dir, default_name)
            
            target_output_path, _filter = QFileDialog.getSaveFileName(
                self, 
                _('save_file_dialog'), 
                initial_path, 
                f"{_('excel_files')} (*.xlsx)"
            )
            
            if not target_output_path:
                return # Canceled by user
        else:
             target_output_path = self.file_path # Write to original
             
        # --- PROGRESS BAR ---

        progress = QProgressDialog(_('exporting_start'), _('cancel_button'), 0, len(selected_sessions), self)
        progress.setWindowModality(Qt.WindowModality.WindowModal)
        progress.setMinimumDuration(0) # Show immediately
        progress.setWindowTitle(_('processing_title'))
        
        # Style to ensure readability (dark text on light background)
        progress.setStyleSheet(f"""
            QProgressDialog {{
                background-color: {ModernStyle.CARD_BG};
                color: {ModernStyle.DARK_TEXT};
                min-width: 400px;
            }}
            QLabel {{
                color: {ModernStyle.DARK_TEXT};
                font-weight: 500;
            }}
            QPushButton {{
                background-color: {ModernStyle.BORDER};
                color: {ModernStyle.DARK_TEXT};
                border: none;
                padding: 6px 12px;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: {ModernStyle.DANGER};
                color: white;
            }}
        """)
        progress.show()
        # -------------------------

        success_count = 0
        errors = []
        processed_count = 0

        try:
            for i, session in enumerate(selected_sessions):
                if progress.wasCanceled():
                    break
                    
                progress.setLabelText(_('processing_sheet').format(i+1, len(selected_sessions), session.sheet_name))
                progress.setValue(i)
                QApplication.processEvents() # Keep UI alive
                
                # -------------------------------------------------------------
                # 1. Configure Options from Session STATE (not direct UI)
                # -------------------------------------------------------------
                
                # For first iteration, use global "New File" option.
                # For subsequent (i > 0), ALWAYS new_file=False to append.
                current_new_file = global_new_file_option if i == 0 else False
                
                # If reusing file (append), path is target or original
                current_path = target_output_path if global_new_file_option else ""
                
                # General Options
                options = {
                    'new_file': current_new_file,
                    'output_path': current_path,
                    'sheet_name': session.name # Use session name as sheet name
                }
                
                # Chart Options (from State)
                chart_opts = {
                    'include_table': True,
                    'include_column_chart': session.include_column,
                    'include_pie_chart': session.include_pie,
                    'include_bar_h_chart': session.include_bar_h,
                    'show_both': session.show_both,
                    'show_total': session.show_total,
                    'show_percentage': session.show_percentage,
                    'individual_colors': session.individual_colors,
                    'chart_color': session.chart_color,
                    'category_colors': session.category_colors
                }

                # -------------------------------------------------------------
                # 2. Calculate Data
                # -------------------------------------------------------------
                cols = session.selected_columns
                if not cols:
                    continue # Skip empty sessions

                data = None
                if session.is_cruce:
                    if len(cols) == 2:
                        data = self.processor.calculate_cross_tab(cols[0], cols[1])
                else:
                    if len(cols) > 0:
                        data = self.processor.calculate_frequency(cols[0])
                
                if not data:
                    continue

                # -------------------------------------------------------------
                # 3. Export
                # -------------------------------------------------------------
                # Effective path for export_to_excel:
                # If new_file is False, needs existing file path to open it.
                # If it's first run and new file, it gets created.
                # If it's second run, file ALREADY EXISTS (created by 1st),
                # so we pass its path as 'original_path' for xlwings to open.
                
                export_path = self.file_path # Default source
                if global_new_file_option:
                    if i == 0:
                        export_path = self.file_path # First time reads from original
                    else:
                        export_path = target_output_path # Subsequent read from created
                else:
                     export_path = self.file_path

                ExcelHandler.export_to_excel(export_path, data, options, chart_opts)
                success_count += 1
                
                processed_count += 1
                progress.setValue(processed_count)
                
            if success_count > 0:
                final_msg = f"{_('success')}: {success_count} sessions exported."
                if global_new_file_option:
                    final_msg += f"\nFile: {os.path.basename(target_output_path)}"
                self.show_notification(_('success'), final_msg)
            else:
                self.show_notification(_('error'), _('no_data'), is_error=True)

        except Exception as e:
            self.show_notification(_('error'), str(e), is_error=True)
            print(f"DEBUG ERROR: {e}")
        
        progress.close()
