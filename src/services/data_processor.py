
import pandas as pd

class DataProcessor:
    def __init__(self):
        self.df = None
        self.file_path = None

    def load_data(self, file_path, sheet_name):
        """Loads data from selected sheet"""
        self.file_path = file_path
        try:
            self.df = pd.read_excel(file_path, sheet_name=sheet_name)
            return True, f"Sheet loaded: {sheet_name} - {len(self.df)} rows"
        except Exception as e:
            return False, str(e)

    def get_columns(self):
        if self.df is not None:
            return self.df.columns.tolist()
        return []

    def get_preview_head(self, n=10):
        if self.df is not None:
            return self.df.head(n)
        return pd.DataFrame()

    def calculate_frequency(self, col):
        """Calculates frequency for a single column"""
        if self.df is None or col not in self.df.columns:
            return None
            
        counts = self.df[col].dropna().value_counts()
        if counts.empty:
            return []
            
        total = counts.sum()
        table_data = []
        for category, count in counts.items():
            pct = round((count / total) * 100, 1)
            table_data.append([category, count, pct])
        table_data.append(["Total", total, 100.0])
        
        headers = ["Category", "Total", "Percentage"]
        return [headers] + table_data

    def calculate_cross_tab(self, col1, col2):
        """Calculates cross-tabulation of two columns"""
        if self.df is None:
            return None
            
        ct = pd.crosstab(self.df[col1], self.df[col2], margins=True, margins_name="Suma")
        ct_pct = round(ct.div(ct["Suma"], axis=0) * 100, 1)
        row_names = list(ct_pct.index)
        col_names = list(ct_pct.columns)
        
        header = [col1] + col_names + ["Base"]
        table_data = [header]
        
        for row_name in row_names:
            row = [row_name]
            for c in col_names:
                row.append(ct_pct.loc[row_name, c])
            base_val = ct.loc[row_name, "Suma"]
            row.append(f"Base: {base_val}")
            table_data.append(row)
            
        return table_data
