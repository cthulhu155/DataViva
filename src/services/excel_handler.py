
import os
import pandas as pd
import xlwings as xw

class ExcelHandler:
    @staticmethod
    @staticmethod
    def get_sheet_names(file_path):
        """Gets the list of sheets in an Excel file"""
        try:
            app_xl = xw.App(visible=False)
            wb = xw.Book(file_path)
            sheets = [sheet.name for sheet in wb.sheets]
            wb.close()
            app_xl.quit()
            return sheets
        except Exception as e:
            raise e

    @staticmethod
    def export_to_excel(file_path, data, options, chart_options):
        """
        Exports table and configurations to Excel.
        options: dict with keys 'new_file', 'sheet_name', 'output_path'
        chart_options: dict with chart config
        """
        app_xl = xw.App(visible=False)
        wb = None
        try:
            if options.get('new_file'):
                wb = xw.Book()
                output_path = options.get('output_path')
            else:
                wb = xw.Book(file_path)
            
            # Get/create sheet
            sheet_name = options.get('sheet_name', f"Analysis_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}")
            
            # If new document, use first sheet, rename
            if options.get('new_file'):
                ws = wb.sheets[0]
                ws.name = sheet_name
            else:
                try:
                    ws = wb.sheets[sheet_name]
                except:
                    # Insert at end to maintain visual order
                    target_index = len(wb.sheets) - 1
                    ws = wb.sheets.add(sheet_name, after=wb.sheets[target_index])

            # Writing logic
            ExcelHandler._write_data_and_charts(ws, data, chart_options)

            # Save
            if options.get('new_file'):
                output_path = options.get('output_path')
                if os.path.exists(output_path):
                    os.remove(output_path)
                wb.save(output_path)
                return f"File saved as: {output_path}"
            else:
                wb.save()
                return f"Analysis saved in sheet: {ws.name}"

        except Exception as e:
            raise e
        finally:
            if wb:
                wb.close()
            app_xl.quit()

    @staticmethod
    def _to_excel_color(color):
        """Converts hex string or int to Excel Color Integer (RGB)"""
        if color is None: return None
        original_color = color
        
        try:
            # If hex string "#RRGGBB" or "#AARRGGBB"
            if isinstance(color, str):
                color = color.lstrip('#')
                # If Alpha (8 chars), remove first 2
                if len(color) == 8:
                    color = color[2:]
                    
                if len(color) == 6:
                    r = int(color[0:2], 16)
                    g = int(color[2:4], 16)
                    b = int(color[4:6], 16)
                    
                    # Excel uses Little-Endian RGB integers (basically BGR)
                    # Value = R + (G * 256) + (B * 65536)
                    converted = r + (g * 256) + (b * 65536)
                    return converted
        except Exception as e:
            pass
            
        return color

    @staticmethod
    def _write_table_data(ws, data):
        """Writes data and applies basic formatting to table"""
        # Write table data starting at A1
        ws.range("A1").value = data
        
        num_rows = len(data)
        num_cols = len(data[0])
        
        # Basic table style
        ws.range((1, 1), (1, num_cols)).api.Font.Bold = True
        ws.range((1, 1), (1, num_cols)).api.HorizontalAlignment = xw.constants.HAlign.xlHAlignCenter
        
        # Borders
        try:
            table_range = ws.range((1, 1), (num_rows, num_cols))
            for border_id in [7, 8, 9, 10, 11, 12]:
                table_range.api.Borders(border_id).Weight = 2
        except:
            pass
            
        ws.range((1, 1), (num_rows, num_cols)).column_width = 15
        return num_rows, num_cols

    @staticmethod
    def _setup_total_formulas(ws, data, num_rows, num_cols):
        """Configures total formulas and detects total row"""
        # 1. Analyze rows (exclude TOTAL row if exists at end)
        try:
            has_total_row = str(data[-1][0]).lower() == "total" or str(data[-1][0]).lower() == "suma"
        except:
            has_total_row = False
            
        last_data_row = num_rows - 1 if has_total_row else num_rows
        
        if last_data_row < 2: return has_total_row, last_data_row # Headers only

        # CONVERT TOTAL ROW TO DYNAMIC FORMULA
        if has_total_row:
            try:
                # Total row is num_rows (because Excel is 1-based)
                total_row_idx = num_rows
                
                # Sum Formula for Column B (Total): =SUM(B2:B{last_data_row})
                ws.range((total_row_idx, 2)).formula = f"=SUM(B2:B{last_data_row})"
                
                # Sum Formula for Column C (Percentage): =SUM(C2:C{last_data_row})
                if num_cols >= 3:
                     ws.range((total_row_idx, 3)).formula = f"=SUM(C2:C{last_data_row})"
                     ws.range((total_row_idx, 3)).number_format = "0.0"
            except: pass
            
        return has_total_row, last_data_row

    @staticmethod
    def _write_data_and_charts(ws, data, chart_opts):
        """Internal method to write data and generate charts"""
        # Unpack options
        chk_graph = chart_opts.get('include_column_chart', False)
        chk_pie = chart_opts.get('include_pie_chart', False)
        chk_bar_h = chart_opts.get('include_bar_h_chart', False)
        
        chk_both = chart_opts.get('show_both', False)
        chk_total = chart_opts.get('show_total', False)
        chk_pct = chart_opts.get('show_percentage', False)
        
        individual_colors = chart_opts.get('individual_colors', False)
        category_colors = chart_opts.get('category_colors', {})
        chart_color = chart_opts.get('chart_color') # int or None
        
        num_rows, num_cols = ExcelHandler._write_table_data(ws, data)
        has_total_row, last_data_row = ExcelHandler._setup_total_formulas(ws, data, num_rows, num_cols)

        # If no charts requested, exit
        if not (chk_graph or chk_pie or chk_bar_h):
            return
            
        if last_data_row < 2: 
            return # Headers only

        # 2. Detect table type: Frequency or Cross-tab?
        is_freq_table = (num_cols == 3 and str(data[0][1]) == "Total")
        
        # 3. Validate columns for Cross-tab
        last_col_idx = num_cols
        if not is_freq_table and num_cols > 2:
            last_header = str(data[0][-1]).lower()
            if "total" in last_header or "suma" in last_header or "base" in last_header:
                last_col_idx = num_cols - 1
            
        try:
            chart_types = []
            if chk_graph: chart_types.append("column_clustered")
            if chk_pie: chart_types.append("pie")
            if chk_bar_h: chart_types.append("bar_clustered")

            for i, c_type in enumerate(chart_types):
                # Create chart
                chart = ws.charts.add()
                
                # Robust positioning using native xlwings properties
                # Note: xlwings uses points, not cells, for top/left
                chart.left = 400  # Right offset to not cover table
                chart.top = 10 + (i * 220)
                chart.width = 350
                chart.height = 210
                
                chart.chart_type = c_type
                
                chart_inner = chart.api[0]
                chart_com = chart_inner.Chart if hasattr(chart_inner, 'Chart') else chart_inner
                
                # --- Data Logic ---
                if is_freq_table:
                    # ---------------------------------------------------------
                    # PREVIOUS STEP: Convert Percentage column to DYNAMIC FORMULA
                    # so if user edits Total, % recalculates.
                    # ---------------------------------------------------------
                    # Assume Col B=Total (2), Col C=Percentage (3)
                    # Do only once (first chart) to avoid repetition
                    if i == 0 and num_cols >= 3 and is_freq_table:
                        try:
                            # Formula: =B2/SUM($B$2:$B$Last)*100
                            # Use R1C1 or A1 syntax of xlwings
                            # Data range: 2 to last_data_row
                            for r in range(2, last_data_row + 1):
                                # Write formula in Column 3 (C)
                                # =B{r} / SUM($B$2:$B${last_data_row}) * 100
                                formula = f"=B{r}/SUM($B$2:$B${last_data_row})*100"
                                ws.range((r, 3)).formula = formula
                                ws.range((r, 3)).number_format = "0.0" # Visual format 1 decimal
                        except: pass

                    if c_type == "pie":
                        chart.set_source_data(ws.range((1, 1), (last_data_row, 2))) # Source: Category and Total
                        try:
                            series = chart_com.SeriesCollection(1)
                            
                            # --- NATIVE DYNAMIC LABELS ---
                            # In Pie, Excel calculates % automatically if we activate ShowPercentage
                            series.ApplyDataLabels()
                            dlabels = series.DataLabels()
                            
                            show_val = bool(chk_total or chk_both)
                            show_pct = bool(chk_pct or chk_both)
                            
                            # If user didn't choose anything specific but activated labels, show both by default or config
                            if not show_val and not show_pct:
                                show_val = True
                                show_pct = True

                            dlabels.ShowValue = show_val
                            dlabels.ShowPercentage = show_pct
                            dlabels.ShowCategoryName = False # Already in legend
                            
                            if show_val and show_pct:
                                dlabels.Separator = "\n" # Line break between Value and %
                            
                            # Reset label format
                            try: dlabels.Format.TextFrame2.TextRange.Font.Fill.ForeColor.RGB = 0 # Black
                            except: pass

                            # Individual Chart Colors (Pie)
                            if individual_colors or True:
                                try:
                                    cats = ws.range((2, 1), (last_data_row, 1)).value
                                    if not isinstance(cats, list): cats = [cats]
                                    points = series.Points()
                                    default_colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6', '#1abc9c', '#34495e', '#e67e22', '#95a5a6', '#d35400']
                                    for idx_c, cat in enumerate(cats):
                                        col = category_colors.get(str(cat), default_colors[idx_c % len(default_colors)])
                                        try:
                                            pt = points(idx_c+1)
                                            pt.Format.Fill.Solid()
                                            pt.Format.Fill.ForeColor.RGB = ExcelHandler._to_excel_color(col)
                                            try: pt.Format.Fill.ForeColor.TintAndShade = 0
                                            except: pass
                                        except: pass
                                except: pass
                        except Exception as e:
                            pass

                    else: # Column or Bar (Frequency)
                        # Clear
                        try:
                            while chart_com.SeriesCollection().Count > 0:
                                chart_com.SeriesCollection(1).Delete()
                        except: pass
                        
                        # Decide which column to use for chart values
                        val_col_idx = 2  # Default Total
                        
                        # If ONLY percentage, use percentage column (C = 3)
                        if chk_pct and not chk_total and not chk_both:
                            val_col_idx = 3  # Use Percentage column directly
                        
                        try:
                            series = chart_com.SeriesCollection().NewSeries()
                            series.Values = ws.range((2, val_col_idx), (last_data_row, val_col_idx)).api
                            series.XValues = ws.range((2, 1), (last_data_row, 1)).api
                            series.ApplyDataLabels()
                            
                            # Re-get dlabels to avoid invalid COM references
                            dlabels = None
                            try:
                                dlabels = series.DataLabels()
                            except:
                                try:
                                    dlabels = chart_com.SeriesCollection(1).DataLabels()
                                except:
                                    pass
                            
                            # --- ADVANCED DYNAMIC LABELS ---
                            # Only configure if dlabels is available AND valid
                            if dlabels is not None:
                                # Verify validity
                                try:
                                    _ = dlabels.ShowValue
                                except:
                                    dlabels = None
                            
                            if dlabels is not None:
                                try:
                                    # NOTE: "Both" (value + %) for bars/columns requires auxiliary columns with formulas
                                    # which is fragile with COM. Simplified: if "Both" requested, show value.
                                    
                                    # Label configuration based on chart type and options
                                    
                                    # CASE 1: Pie Chart supports native %
                                    if c_type == "pie" and (chk_both or chk_pct):
                                        try:
                                            fresh_dlabels = series.DataLabels()
                                            fresh_dlabels.ShowValue = True # Always show value if both or total
                                            if chk_pct or chk_both:
                                                fresh_dlabels.ShowPercentage = True
                                        except: pass
                                    
                                    # CASE 2: Bars/Columns - "Both" requires auxiliary column
                                    elif (c_type != "pie") and (chk_both or (chk_total and chk_pct)):
                                        try:
                                            # MANUAL DYNAMIC METHOD: 
                                            # Create auxiliary column and link each label individually to its cell.
                                            
                                            # 1. Create auxiliary column with Excel formulas
                                            aux_col = num_cols + 2
                                            for r in range(2, last_data_row + 1):
                                                # Excel Formula: =B2 & " (" & TEXT(C2, "0.0") & "%)"
                                                # This ensures calculation is dynamic in Excel
                                                ws.range((r, aux_col)).formula = f'=B{r} & " (" & TEXT(C{r}, "0.0") & "%)"'
                                            
                                            # Visually hide auxiliary column
                                            try: ws.range((1, aux_col)).api.EntireColumn.Hidden = True
                                            except: pass
                                            
                                            fresh_dlabels = series.DataLabels()
                                            fresh_dlabels.ShowValue = True 
                                            
                                            # 2. Assign formulas to points FIXING INDICES
                                            points = series.Points()
                                            count = points.Count
                                            
                                            # Excel COM Points are 1-based (1, 2, 3...)
                                            # Data rows start at 2.
                                            # Point 1 -> Row 2
                                            # Point i -> Row i + 1
                                            
                                            for i in range(1, count + 1):
                                                try:
                                                    target_row = i + 1
                                                    # Verify we don't exceed data rows
                                                    if target_row > last_data_row: break
                                                    
                                                    cell_address = ws.range((target_row, aux_col)).get_address(row_absolute=True, column_absolute=True, include_sheetname=True)
                                                    points(i).DataLabel.Formula = f"={cell_address}"
                                                except: pass
                                                
                                        except:
                                            # Fallback: Show value only
                                            try: series.DataLabels().ShowValue = True
                                            except: pass
                                    
                                    # CASE 3: Total Only or Percentage Only (Simple)
                                    else:
                                        try: 
                                            fresh_dlabels = series.DataLabels()
                                            
                                            if chk_pct and not chk_total:
                                                # Data are 0-100 values, use literal format that doesn't multiply
                                                fresh_dlabels.ShowValue = True
                                                # Format: % between quotes does not multiply by 100
                                                fresh_dlabels.NumberFormat = "0.0\"%\""
                                            else:
                                                # Total Only
                                                fresh_dlabels.ShowValue = True
                                                fresh_dlabels.NumberFormat = "General"
                                                
                                        except: pass
                                except: pass

                            # Bar Colors
                            if individual_colors:
                                try:
                                    # Crucial for Excel to allow different colors per point in bars
                                    try: chart_com.ChartGroups(1).VaryByCategories = True
                                    except: pass

                                    cats = ws.range((2, 1), (last_data_row, 1)).value
                                    if not isinstance(cats, list): cats = [cats]
                                    points = series.Points()
                                    
                                    default_colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6', '#1abc9c', '#34495e', '#e67e22', '#95a5a6', '#d35400']
                                    for idx_c, cat in enumerate(cats):
                                        col = category_colors.get(str(cat), default_colors[idx_c % len(default_colors)])
                                        try:
                                            pt = points(idx_c+1)
                                            pt.Format.Fill.Solid()
                                            rgb_val = ExcelHandler._to_excel_color(col)
                                            pt.Format.Fill.ForeColor.RGB = rgb_val
                                            try: pt.Format.Fill.ForeColor.TintAndShade = 0
                                            except: pass
                                        except: pass
                                except: pass
                            elif chart_color:
                                try:
                                    series.Format.Fill.Solid()
                                    series.Format.Fill.ForeColor.RGB = ExcelHandler._to_excel_color(chart_color)
                                    try: series.Format.Fill.ForeColor.TintAndShade = 0
                                    except: pass
                                except: pass
                                
                        except Exception as e:
                            # Critical error in Chart Bar/Col
                            pass

                else: # Cross-tab
                    try:
                        while chart_com.SeriesCollection().Count > 0:
                            chart_com.SeriesCollection(1).Delete()
                        
                        headers = data[0]
                        for idx, h in enumerate(headers):
                            if idx == 0: continue
                            if "total" in str(h).lower(): continue
                            try:
                                series = chart_com.SeriesCollection().NewSeries()
                                series.Name = str(h)
                                series.Values = ws.range((2, idx+1), (last_data_row, idx+1)).api
                                series.XValues = ws.range((2, 1), (last_data_row, 1)).api
                            except: pass

                    except:
                        pass

        except Exception as e:
            # Warning: Error generating charts
            pass
