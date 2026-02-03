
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
