"""
Internationalization system for DataViva.
"""

# Translation dictionary
TRANSLATIONS = {
    'es': {
        # Main window
        'app_title': 'DataViva - Procesador de Excel',
        
        # Groups/Sections
        'import_data': 'Importar Datos',
        'available_columns': 'Columnas disponibles',
        'colors_by_category': 'Colores por categoría',
        'analysis_options': 'Opciones de Análisis',
        'export_options': 'Opciones de Exportación',
        'visualizations': 'Visualizaciones',
        'show_values_as': 'Mostrar valores como',
        'visual_style': 'Estilo visual',
        'work_sessions': 'Sesiones de Trabajo',
        
        # Actions
        'load_excel': 'Cargar Excel',
        'new_session': 'Nueva Sesión',
        'process': 'Procesar',
        'select_color': 'Seleccionar Color',
        'select_all': 'Seleccionar Todo',
        'clear_all': 'Limpiar Todo',
        
        # Labels
        'sheet': 'Hoja',
        'filter': 'Filtrar',
        'sheet_name_label': 'Nombre de la Pestaña',
        'file_name_label': 'Nombre del Archivo',
        'search_columns': 'Buscar columnas...',
        'columns': 'Columnas',
        'chart_options': 'Opciones de Gráfico',
        'chart_type': 'Tipo de Gráfico',
        'chart_color': 'Color de Gráfico',
        'data_labels': 'Etiquetas de Datos',
        'preview': 'Vista Previa',
        'data_table': 'Tabla de Datos',
        
        # Chart types
        'column_chart': 'Gráfico de Columnas',
        'pie_chart': 'Gráfico Circular',
        'horizontal_bar': 'Barras Horizontales',
        
        # Label options
        'show_total': 'Mostrar Total',
        'show_percentage': 'Mostrar Porcentaje',
        'show_both': 'Mostrar Ambos',
        
        # Color options
        'individual_colors': 'Colores Individuales por Categoría',
        
        # Export options (checkboxes)
        'cross_2_columns': 'Cruce (seleccionar 2 columnas)',
        'save_new_sheet': 'Guardar en nueva hoja (en archivo actual)',
        'create_new_file': 'Crear nuevo documento (.xlsx)',
        'export_all_tabs': 'Exportar todas las pestañas',
        'process_all': 'Procesar Todas las Sesiones',
        'batch_processing_info': 'Se creará un solo archivo conteniendo todas las pestañas abiertas.',
        'note': 'Nota',
        
        # Tabs
        'preview_tab': '📋 Vista Previa',
        'data_tab': '📊 Tabla de Datos',
        'column_chart_tab': '📈 Columnas',
        'bar_chart_tab': '📊 Barras',
        'pie_chart_tab': '🥧 Pastel',
        
        # Dialogs
        'save_file_dialog': 'Guardar Reporte',
        'excel_files': 'Archivos de Excel',
        
        # Progress dialog
        'processing_title': 'Procesando Datos',
        'exporting_start': 'Iniciando exportación...',
        'processing_sheet': "Procesando hoja {} de {}: '{}'...",
        'cancel_button': 'Cancelar',
        
        # Messages
        'no_file': 'Ningún archivo seleccionado',
        'success': 'Éxito',
        'error': 'Error',
        'exported_success': 'Archivo exportado correctamente',
        'export_location': 'Ubicación',
        'no_columns_selected': 'Debe seleccionar al menos una columna',
        'session_required': 'Debe haber al menos una sesión abierta',
        'no_data': 'Sin datos',
        'no_chart_selected': 'No hay gráfico visual seleccionado',
        'no_chart_data': 'Sin datos para graficar',
        'processing': 'Procesando...',
        'file_loaded': 'Archivo cargado',
        'excel_exported': 'Excel exportado exitosamente',
        'ready_to_import': 'Listo para importar datos',
        
        # Analysis names
        'analysis': 'Análisis',
        'total': 'Total',
        'percentage': 'Porcentaje',
        'sum': 'Suma',
        'base': 'Base',
        
        # Others
        'language': 'Idioma',
        'distribution': 'Distribución',
        'values': 'Valores',
        'language_changed_es': 'Idioma cambiado a Español',
    },
    
    'en': {
        # Main window
        'app_title': 'DataViva - Excel Processor',
        
        # Groups/Sections
        'import_data': 'Import Data',
        'available_columns': 'Available columns',
        'colors_by_category': 'Colors by category',
        'analysis_options': 'Analysis Options',
        'export_options': 'Export Options',
        'visualizations': 'Visualizations',
        'show_values_as': 'Show values as',
        'visual_style': 'Visual style',
        'work_sessions': 'Work Sessions',
        
        # Actions
        'load_excel': 'Load Excel',
        'new_session': 'New Session',
        'process': 'Process',
        'select_color': 'Select Color',
        'select_all': 'Select All',
        'clear_all': 'Clear All',
        
        # Labels
        'sheet': 'Sheet',
        'filter': 'Filter',
        'sheet_name_label': 'Sheet Name',
        'file_name_label': 'File Name',
        'search_columns': 'Search columns...',
        'columns': 'Columns',
        'chart_options': 'Chart Options',
        'chart_type': 'Chart Type',
        'chart_color': 'Chart Color',
        'data_labels': 'Data Labels',
        'preview': 'Preview',
        'data_table': 'Data Table',
        
        # Chart types
        'column_chart': 'Column Chart',
        'pie_chart': 'Pie Chart',
        'horizontal_bar': 'Horizontal Bars',
        
        # Label options
        'show_total': 'Show Total',
        'show_percentage': 'Show Percentage',
        'show_both': 'Show Both',
        
        # Color options
        'individual_colors': 'Individual Colors per Category',
        
        # Export options (checkboxes)
        'cross_2_columns': 'Cross (select 2 columns)',
        'save_new_sheet': 'Save in new sheet (in current file)',
        'create_new_file': 'Create new document (.xlsx)',
        'export_all_tabs': 'Export all tabs',
        'process_all': 'Process All Sessions',
        'batch_processing_info': 'A single file will be created containing all open tabs.',
        'note': 'Note',
        
        # Tabs
        'preview_tab': '📋 Preview',
        'data_tab': '📊 Data Table',
        'column_chart_tab': '📈 Columns',
        'bar_chart_tab': '📊 Bars',
        'pie_chart_tab': '🥧 Pie',
        
        # Dialogs
        'save_file_dialog': 'Save Report',
        'excel_files': 'Excel Files',
        
        # Progress dialog
        'processing_title': 'Processing Data',
        'exporting_start': 'Starting export...',
        'processing_sheet': "Processing sheet {} of {}: '{}'...",
        'cancel_button': 'Cancel',
        
        # Messages
        'no_file': 'No file selected',
        'success': 'Success',
        'error': 'Error',
        'exported_success': 'File exported successfully',
        'export_location': 'Location',
        'no_columns_selected': 'You must select at least one column',
        'session_required': 'At least one session must be open',
        'no_data': 'No data',
        'no_chart_selected': 'No chart type selected',
        'no_chart_data': 'No data to chart',
        'processing': 'Processing...',
        'file_loaded': 'File loaded',
        'excel_exported': 'Excel exported successfully',
        'ready_to_import': 'Ready to import data',
        
        # Analysis names
        'analysis': 'Analysis',
        'total': 'Total',
        'percentage': 'Percentage',
        'sum': 'Sum',
        'base': 'Base',
        
        # Others
        'language': 'Language',
        'distribution': 'Distribution',
        'values': 'Values',
        'language_changed_en': 'Language changed to English',
    }
}


def get_text(key, language='es'):
    """
    Retrieves the translated text for a given key.
    
    Args:
        key: Translation key
        language: Language code ('es' or 'en')
    
    Returns:
        Translated text or key if not found
    """
    return TRANSLATIONS.get(language, TRANSLATIONS['es']).get(key, key)
