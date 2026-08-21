"""
Vector Icon Generator for SocialPlanner.
Draws crisp, resolution-independent Apple-style monochrome vector icons.
"""
from PyQt6.QtGui import QIcon, QPixmap, QPainter, QColor, QPen, QBrush, QPainterPath
from PyQt6.QtCore import Qt, QRectF, QPointF

def get_vector_icon(name: str, color_hex: str = "#A7A8AE", size: int = 32) -> QIcon:
    """Generates a high-DPI QIcon by drawing vector paths on a transparent pixmap."""
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)

    color = QColor(color_hex)
    pen = QPen(color, 1.75, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
    painter.setPen(pen)
    painter.setBrush(Qt.BrushStyle.NoBrush)

    scale = size / 24.0
    painter.scale(scale, scale)

    if name == "board":
        # 3 Kanban columns
        painter.drawRoundedRect(QRectF(3, 4, 5, 16), 1.5, 1.5)
        painter.drawRoundedRect(QRectF(9.5, 4, 5, 16), 1.5, 1.5)
        painter.drawRoundedRect(QRectF(16, 4, 5, 16), 1.5, 1.5)

    elif name == "brain":
        # Neural node network
        painter.drawEllipse(QPointF(6, 8), 2.5, 2.5)
        painter.drawEllipse(QPointF(18, 8), 2.5, 2.5)
        painter.drawEllipse(QPointF(12, 17), 2.5, 2.5)
        painter.drawLine(QPointF(8.5, 8), QPointF(15.5, 8))
        painter.drawLine(QPointF(7.5, 10.2), QPointF(10.5, 15))
        painter.drawLine(QPointF(16.5, 10.2), QPointF(13.5, 15))

    elif name == "formula":
        # Mathematical / drafting ruler
        path = QPainterPath()
        path.moveTo(4, 20)
        path.lineTo(20, 20)
        path.lineTo(4, 4)
        path.closeSubpath()
        painter.drawPath(path)
        painter.drawLine(QPointF(4, 15), QPointF(7, 15))
        painter.drawLine(QPointF(4, 10), QPointF(6, 10))

    elif name == "hook":
        # Anchor / quote hook
        path = QPainterPath()
        path.moveTo(8, 6)
        path.quadTo(16, 6, 16, 13)
        path.quadTo(16, 19, 10, 19)
        path.lineTo(7, 16)
        painter.drawPath(path)
        painter.drawEllipse(QPointF(8, 6), 1.5, 1.5)

    elif name == "connections":
        # Interconnection nodes
        painter.drawEllipse(QPointF(6, 12), 3, 3)
        painter.drawEllipse(QPointF(18, 6), 3, 3)
        painter.drawEllipse(QPointF(18, 18), 3, 3)
        painter.drawLine(QPointF(9, 12), QPointF(15, 7.5))
        painter.drawLine(QPointF(9, 12), QPointF(15, 16.5))

    elif name == "studio":
        # Spark / Prompt command icon
        path = QPainterPath()
        path.moveTo(13, 3)
        path.lineTo(6, 13)
        path.lineTo(12, 13)
        path.lineTo(11, 21)
        path.lineTo(18, 11)
        path.lineTo(12, 11)
        path.closeSubpath()
        painter.drawPath(path)

    elif name == "plus":
        painter.drawLine(QPointF(12, 5), QPointF(12, 19))
        painter.drawLine(QPointF(5, 12), QPointF(19, 12))

    elif name == "copy":
        painter.drawRoundedRect(QRectF(7, 7, 12, 13), 2, 2)
        path = QPainterPath()
        path.moveTo(5, 16)
        path.lineTo(5, 5)
        path.lineTo(16, 5)
        painter.drawPath(path)

    elif name == "search":
        painter.drawEllipse(QPointF(10.5, 10.5), 5.5, 5.5)
        painter.drawLine(QPointF(14.5, 14.5), QPointF(19.5, 19.5))

    elif name == "moon":
        path = QPainterPath()
        path.moveTo(18, 14.5)
        path.arcTo(QRectF(4, 4, 16, 16), -30, 260)
        path.arcTo(QRectF(8, 4, 12, 16), 180, -180)
        painter.drawPath(path)

    elif name == "sun":
        painter.drawEllipse(QPointF(12, 12), 4.5, 4.5)
        painter.drawLine(QPointF(12, 2), QPointF(12, 4.5))
        painter.drawLine(QPointF(12, 19.5), QPointF(12, 22))
        painter.drawLine(QPointF(2, 12), QPointF(4.5, 12))
        painter.drawLine(QPointF(19.5, 12), QPointF(22, 12))
        painter.drawLine(QPointF(5, 5), QPointF(7, 7))
        painter.drawLine(QPointF(17, 17), QPointF(19, 19))
        painter.drawLine(QPointF(5, 19), QPointF(7, 17))
        painter.drawLine(QPointF(17, 7), QPointF(19, 5))

    elif name == "trash":
        painter.drawLine(QPointF(4, 6), QPointF(20, 6))
        painter.drawLine(QPointF(9, 6), QPointF(9, 4))
        painter.drawLine(QPointF(15, 6), QPointF(15, 4))
        painter.drawLine(QPointF(9, 4), QPointF(15, 4))
        painter.drawRoundedRect(QRectF(6, 6, 12, 14), 1.5, 1.5)
        painter.drawLine(QPointF(9.5, 9.5), QPointF(9.5, 16.5))
        painter.drawLine(QPointF(14.5, 9.5), QPointF(14.5, 16.5))

    elif name == "save":
        painter.drawRoundedRect(QRectF(4, 4, 16, 16), 2, 2)
        painter.drawRect(QRectF(8, 4, 8, 5))
        painter.drawRect(QRectF(7, 13, 10, 7))

    elif name == "file":
        path = QPainterPath()
        path.moveTo(6, 4)
        path.lineTo(14, 4)
        path.lineTo(18, 8)
        path.lineTo(18, 20)
        path.lineTo(6, 20)
        path.closeSubpath()
        painter.drawPath(path)
        painter.drawLine(QPointF(14, 4), QPointF(14, 8))
        painter.drawLine(QPointF(14, 8), QPointF(18, 8))

    elif name == "calendar":
        painter.drawRoundedRect(QRectF(4, 5, 16, 15), 2, 2)
        painter.drawLine(QPointF(4, 9.5), QPointF(20, 9.5))
        painter.drawLine(QPointF(8, 3), QPointF(8, 6))
        painter.drawLine(QPointF(16, 3), QPointF(16, 6))

    elif name == "app_logo":
        # Modern geometric monogram/shield badge
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(QColor("#4F7CFF")))
        painter.drawRoundedRect(QRectF(2, 2, 20, 20), 5, 5)
        
        painter.setPen(QPen(QColor("#FFFFFF"), 1.75, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        path = QPainterPath()
        path.moveTo(7, 16)
        path.lineTo(11, 8)
        path.lineTo(13, 14)
        path.lineTo(17, 8)
        painter.drawPath(path)

    else:
        # Default dot indicator
        painter.drawEllipse(QPointF(12, 12), 4, 4)

    painter.end()
    return QIcon(pixmap)
