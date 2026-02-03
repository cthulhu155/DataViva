"""
Modern temporary notification widget.
"""

from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt, QTimer
from src.ui.styles import ModernStyle


class NotificationWidget:
    """Manages temporary toast-like notifications."""
    
    @staticmethod
    def show(parent, title, message, is_error=False, duration=3000):
        """
        Shows a modern temporary notification.
        
        Args:
            parent: Parent widget
            title: Notification title
            message: Message to show
            is_error: If True, shows as error (red), else success (green)
            duration: Duration in ms (default 3000)
        """
        dialog = QMainWindow(parent)
        dialog.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Popup)
        dialog.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        dialog.setGeometry(0, 0, 450, 140)
        
        # Center on main window
        x = parent.x() + (parent.width() - dialog.width()) // 2
        y = parent.y() + 80  # Closer to top
        dialog.move(x, y)
        
        content = QWidget(dialog)
        bg_color = ModernStyle.DANGER if is_error else ModernStyle.SUCCESS
        icon = "❌" if is_error else "✅"
        
        content.setStyleSheet(f"""
            background: {bg_color};
            border-radius: {ModernStyle.BORDER_RADIUS};
            border: 3px solid white;
        """)
        dialog.setCentralWidget(content)
        
        layout = QVBoxLayout(content)
        layout.setContentsMargins(25, 20, 25, 20)
        layout.setSpacing(10)
        
        # Title with icon
        title_label = QLabel(f"{icon} {title}")
        title_label.setStyleSheet("""
            color: white; 
            font-size: 15pt; 
            font-weight: 700;
            background: transparent;
        """)
        layout.addWidget(title_label)
        
        # Message
        msg_label = QLabel(message)
        msg_label.setStyleSheet("""
            color: white; 
            font-size: 11pt;
            background: transparent;
        """)
        msg_label.setWordWrap(True)
        msg_label.setMinimumHeight(40)
        layout.addWidget(msg_label)
        
        dialog.show()
        QTimer.singleShot(duration, dialog.close)
        
        return dialog
