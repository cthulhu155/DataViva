"""
Chart preview generator using Matplotlib.
"""

import matplotlib.pyplot as plt
from io import BytesIO
from PyQt6.QtGui import QPixmap
from src.utils.helpers import convert_color


class ChartPreviewGenerator:
    """Generates matplotlib chart previews for UI display."""
    
    @staticmethod
    def generate_preview(table_data, chart_options, target_widget):
        """
        Generates chart preview using matplotlib.
        
        Args:
            table_data: Table data [headers, ...rows]
            chart_options: Dict with chart options:
                - chart_type: 'column', 'pie', 'barh'
                - show_total: bool
                - show_percentage: bool
                - show_both: bool
                - individual_colors: bool
                - base_color: Base color if not individual
            target_widget: QLabel where to show the pixmap
        """
        try:
            headers = table_data[0]
            data = table_data[1:]
            if not data:
                target_widget.setText("Sin datos")
                return
            
            if str(data[-1][0]).lower() in ["total", "suma"]:
                data = data[:-1]
            
            if not data:
                target_widget.setText("Sin datos")
                return
                
            categories = [str(r[0]) for r in data]
            num_cols = len(headers)
            
            is_freq = (num_cols == 3 and str(headers[1]) == "Total")
            
            chart_type = chart_options.get('chart_type')
            if not chart_type:
                target_widget.setText("No hay gráfico visual seleccionado")
                return

            fig, ax = plt.subplots(figsize=(6, 4))
            ax.grid(False)
            
            if is_freq:
                ChartPreviewGenerator._render_frequency_chart(
                    ax, data, categories, chart_type, chart_options
                )
            else:
                ChartPreviewGenerator._render_crossdata_chart(
                    ax, headers, data, categories, chart_type
                )
            
            plt.tight_layout()
            
            # Render QPixmap
            buf = BytesIO()
            fig.savefig(buf, format="png", dpi=80)
            buf.seek(0)
            pixmap = QPixmap()
            pixmap.loadFromData(buf.getvalue())
            target_widget.setPixmap(pixmap)
            plt.close(fig)
            
        except Exception as e:
            print(f"Error generating preview: {e}")
            target_widget.setText(f"Error: {str(e)}")
    
    @staticmethod
    def _render_frequency_chart(ax, data, categories, chart_type, options):
        """Renders simple frequency chart."""
        totals = [r[1] for r in data]
        percentages = [r[2] for r in data]
        
        chk_total = options.get('show_total', True)
        chk_pct = options.get('show_percentage', False)
        chk_both = options.get('show_both', False)
        
        if chk_pct and not chk_total and not chk_both:
            numeric_data = percentages
        else:
            numeric_data = totals
        
        colors = ChartPreviewGenerator._get_colors(
            len(categories),
            options.get('individual_colors', False),
            options.get('base_color')
        )
        
        if chart_type == "column":
            ax.bar(categories, numeric_data, color=colors)
            ax.yaxis.set_visible(False)
            
            for i in range(len(categories)):
                label = ChartPreviewGenerator._format_label(
                    totals[i], percentages[i], chk_total, chk_pct, chk_both
                )
                ax.text(i, numeric_data[i], label, ha='center', va='bottom', fontsize=8)
                
        elif chart_type == "barh":
            ax.barh(categories, numeric_data, color=colors)
            ax.invert_yaxis()
            ax.xaxis.set_visible(False)
            
            for i in range(len(categories)):
                label = ChartPreviewGenerator._format_label(
                    totals[i], percentages[i], chk_total, chk_pct, chk_both
                )
                ax.text(numeric_data[i], i, label, ha='left', va='center', fontsize=8)
            
        elif chart_type == "pie":
            if chk_both or (chk_total and chk_pct):
                labels_custom = [f"{cat}\n({int(totals[i])})" for i, cat in enumerate(categories)]
                ax.pie(numeric_data, labels=labels_custom, autopct='%1.1f%%',
                       colors=colors if len(colors) > 1 else None)
            elif chk_total:
                labels_custom = [f"{cat}\n({int(totals[i])})" for i, cat in enumerate(categories)]
                ax.pie(numeric_data, labels=labels_custom,
                       colors=colors if len(colors) > 1 else None)
            else:
                ax.pie(numeric_data, labels=categories, autopct='%1.1f%%',
                       colors=colors if len(colors) > 1 else None)
    
    @staticmethod
    def _render_crossdata_chart(ax, headers, data, categories, chart_type):
        """Renders cross-data chart."""
        data_col_indices = []
        for idx, h in enumerate(headers[1:], start=1):
            h_lower = str(h).lower()
            if not ("suma" in h_lower or "total" in h_lower or "base" in h_lower):
                data_col_indices.append(idx)
        
        if not data_col_indices:
            return
        
        series_names = [headers[i] for i in data_col_indices]
        series_data = [[r[i] for r in data] for i in data_col_indices]
        
        if chart_type == "pie":
            if data:
                first_row_values = [data[0][i] for i in data_col_indices]
                ax.pie(first_row_values, labels=series_names, autopct='%1.1f%%')
                ax.set_title(f"Distribución: {categories[0]}")
        else:
            x = range(len(categories))
            width = 0.8 / len(series_data)
            
            for i, (name, values) in enumerate(zip(series_names, series_data)):
                offset = (i - len(series_data)/2) * width + width/2
                
                if chart_type == "column":
                    positions = [xi + offset for xi in x]
                    ax.bar(positions, values, width, label=name)
                elif chart_type == "barh":
                    positions = [xi + offset for xi in x]
                    ax.barh(positions, values, width, label=name)
            
            if chart_type == "column":
                ax.set_xticks(x)
                ax.set_xticklabels(categories, rotation=45, ha='right')
                ax.yaxis.set_visible(False)
            elif chart_type == "barh":
                ax.set_yticks(x)
                ax.set_yticklabels(categories)
                ax.invert_yaxis()
                ax.xaxis.set_visible(False)
            
            ax.legend(loc='best', fontsize=8)
    
    @staticmethod
    def _get_colors(count, individual, base_color=None):
        """Gets color list for the chart."""
        if individual:
            cmap = plt.cm.get_cmap('tab10')
            return [cmap(i % 10) for i in range(count)]
        else:
            c = convert_color(base_color) if base_color else (0.2, 0.4, 0.6)
            return [c] * count
    
    @staticmethod
    def _format_label(total, percentage, show_total, show_pct, show_both):
        """Formats label according to options."""
        t = int(total)
        p = percentage
        
        if show_both or (show_total and show_pct):
            return f"{t} ({p:.1f}%)"
        elif show_total:
            return str(t)
        elif show_pct:
            return f"{p:.1f}%"
        else:
            return str(t)
