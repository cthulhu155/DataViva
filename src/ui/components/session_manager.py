"""
Session Manager Component

Manages analysis sessions including creation, deletion, state persistence,
and UI synchronization.
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QTabWidget, QTableWidget
from src.models.analysis_state import AnalysisState
from src.i18n import _


class SessionManager:
    """Manages analysis sessions and their state."""
    
    def __init__(self, parent):
        """
        Initialize SessionManager.
        
        Args:
            parent: Reference to main window (ExcelProcessorApp)
        """
        self.parent = parent
        self.sessions = []
        self.active_session_index = -1
        
    def create_new_session(self):
        """Create a new analysis tab and its associated state."""
        # 1. Create State
        new_state = AnalysisState(name=f"{_('analysis')} {len(self.sessions) + 1}")
        self.sessions.append(new_state)
        
        # 2. Create UI for this session (Internal QTabWidget for Table/Charts)
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Internal tabs (Preview, Data Table, Charts)
        internal_tabs = QTabWidget()
        layout.addWidget(internal_tabs)
        
        # Add to main tab widget
        index = self.parent.sessions_tab_widget.addTab(container, new_state.name)
        self.parent.sessions_tab_widget.setCurrentIndex(index)
        
        # Initialize basic content
        # Tab 0: Preview
        preview_table = QTableWidget()
        internal_tabs.addTab(preview_table, _('preview_tab'))
        
        # Tab 1: Data Table
        analysis_table = QTableWidget()
        internal_tabs.addTab(analysis_table, _('data_tab'))
        
        # If data is already loaded, show preview
        if self.parent.processor.df is not None:
            self.parent.update_table_preview_from_df_to_widget(
                self.parent.processor.get_preview_head(), 
                preview_table
            )
    
    def close_session(self, index):
        """
        Close a session tab.
        
        Args:
            index: Index of the session to close
        """
        if self.parent.sessions_tab_widget.count() > 1:
            # Control active_session_index before deleting to avoid autosave errors
            if index == self.active_session_index:
                self.active_session_index = -1  # Invalidate to prevent save on change
            elif index < self.active_session_index:
                self.active_session_index -= 1  # Adjust index for shift
            
            self.parent.sessions_tab_widget.removeTab(index)
            self.sessions.pop(index)
        else:
            self.parent.show_notification(_("error"), _('session_required'))
    
    def on_session_changed(self, index):
        """
        Synchronize left panel with selected session state.
        
        Args:
            index: Index of the newly selected session
        """
        # 1. Save state of PREVIOUS session (if valid)
        if self.active_session_index >= 0 and self.active_session_index < len(self.sessions):
            self.save_current_ui_to_state(self.active_session_index)
        
        # 2. Update active index
        self.active_session_index = index
        
        # 3. Restore state of NEW session
        if index < 0 or index >= len(self.sessions):
            return
            
        state = self.sessions[index]
        self.restore_ui_from_state(state)
        
        # Ensure visual synchronization: Input must match tab name
        tab_name = self.parent.sessions_tab_widget.tabText(index)
        if self.parent.sheet_name_input.text() != tab_name:
            self.parent.sheet_name_input.blockSignals(True)
            self.parent.sheet_name_input.setText(tab_name)
            self.parent.sheet_name_input.blockSignals(False)
    
    def save_current_ui_to_state(self, index=None):
        """
        Save current UI configuration to session state.
        
        Args:
            index: Session index to save to (defaults to current)
        """
        idx = index if index is not None else self.parent.sessions_tab_widget.currentIndex()
        if idx < 0 or idx >= len(self.sessions):
            return
        
        state = self.sessions[idx]
        
        # Save session name
        current_name = self.parent.sheet_name_input.text().strip()
        if current_name:
            state.name = current_name
            state.sheet_name = current_name
        
        # Save UI state
        state.selected_columns = self.parent.get_selected_columns()
        state.is_cruce = self.parent.chk_cruce.isChecked()
        state.include_column = self.parent.chk_graph.isChecked()
        state.include_pie = self.parent.chk_pie.isChecked()
        state.include_bar_h = self.parent.chk_bar_horizontal.isChecked()
        state.show_total = self.parent.chk_total.isChecked()
        state.show_percentage = self.parent.chk_percentage.isChecked()
        state.show_both = self.parent.chk_both.isChecked()
        state.individual_colors = self.parent.chk_individual_bar.isChecked()
        state.category_colors = self.parent.category_colors.copy()
    
    def restore_ui_from_state(self, state: AnalysisState):
        """
        Restore left UI panel based on state.
        
        Args:
            state: AnalysisState to restore from
        """
        # Block signals to avoid recursive updates
        self.parent.block_signals_ui(True)
        
        self.parent.restore_column_selection(state.selected_columns)
        self.parent.chk_cruce.setChecked(state.is_cruce)
        self.parent.chk_graph.setChecked(state.include_column)
        self.parent.chk_pie.setChecked(state.include_pie)
        self.parent.chk_bar_horizontal.setChecked(state.include_bar_h)
        self.parent.chk_total.setChecked(state.show_total)
        self.parent.chk_percentage.setChecked(state.show_percentage)
        self.parent.chk_both.setChecked(state.show_both)
        self.parent.chk_individual_bar.setChecked(state.individual_colors)
        self.parent.sheet_name_input.setText(state.name)
        
        # Restore colors
        self.parent.category_colors = state.category_colors.copy()
        
        self.parent.block_signals_ui(False)
