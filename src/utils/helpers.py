
def convert_color(color):
    """Converts a color (RGB int or hex string) to normalized (r, g, b) tuple 0-1"""
    if color is None:
        return (135/255, 206/255, 235/255)  # default skyblueish
    
    # If hex string (e.g., "#3498db")
    if isinstance(color, str):
        color = color.lstrip('#')
        if len(color) == 6:
            r = int(color[0:2], 16)
            g = int(color[2:4], 16)
            b = int(color[4:6], 16)
            return (r/255, g/255, b/255)
        else:
            return (135/255, 206/255, 235/255)  # default if invalid format
    
    # If integer (original format)
    r = (color >> 16) & 0xFF
    g = (color >> 8) & 0xFF
    b = color & 0xFF
    return (r/255, g/255, b/255)
