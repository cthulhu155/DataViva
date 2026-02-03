
from dataclasses import dataclass, field
from typing import List, Dict, Any

@dataclass
class AnalysisState:
    """Stores complete state of an analysis tab"""
    name: str = "New Analysis"
    selected_columns: List[str] = field(default_factory=list)
    
    # Analysis Options
    is_cruce: bool = False
    
    # Visualization Options
    include_table: bool = True
    include_column: bool = False
    include_bar_h: bool = False
    include_pie: bool = False
    
    # Values Options
    show_total: bool = False
    show_percentage: bool = False
    show_both: bool = False
    
    # Style
    individual_colors: bool = False
    chart_color: Any = None
    category_colors: Dict[str, Any] = field(default_factory=dict)
    
    # Cached data (to avoid recalculating if nothing changes)
    last_calculated_data: Any = None
    
    # Export Options specific to this analysis
    sheet_name: str = ""
