"""
SocialPlanner — Martin Vision Desktop Planning Board.
Native PyQt6 Apple-style workspace with SQLite database and 6-Pillar Creator Flow.
"""
import sys
import os
import json
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any, List

from PyQt6.QtCore import Qt, pyqtSignal, QSize, QDate
from PyQt6.QtGui import QFont, QIcon, QColor, QPalette, QClipboard, QAction, QKeySequence
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QLabel, QPushButton, QLineEdit, QTextEdit, QComboBox,
    QScrollArea, QFrame, QDialog, QMessageBox, QSplitter, QProgressBar,
    QDateEdit, QMenu, QGraphicsDropShadowEffect, QSizePolicy
)

from engine.db import Database
from engine.pipeline import (
    ContentPipeline, EMOTION_TYPES, VISUAL_PROOF_TYPES, WEB_TRANSITION_STYLES
)

# Apple-style Theme Stylesheets
DARK_THEME = """
QWidget {
    background-color: #18191B;
    color: #F2F2F3;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, sans-serif;
    font-size: 13px;
    selection-background-color: #4F7CFF;
    selection-color: #FFFFFF;
}

QMainWindow, QDialog {
    background-color: #18191B;
}

QFrame.board-column {
    background-color: #222326;
    border: 1px solid #3A3B40;
    border-radius: 12px;
}

QFrame.post-card {
    background-color: #2A2B2F;
    border: 1px solid #3A3B40;
    border-radius: 10px;
}

QFrame.post-card:hover {
    border: 1px solid #4F7CFF;
    background-color: #303136;
}

QLabel {
    background: transparent;
}

QLabel.header-title {
    font-size: 16px;
    font-weight: 700;
    color: #F2F2F3;
}

QLabel.header-subtitle {
    font-size: 12px;
    color: #A7A8AE;
}

QLabel.column-title {
    font-size: 14px;
    font-weight: 600;
    color: #F2F2F3;
}

QLabel.card-title {
    font-size: 13px;
    font-weight: 600;
    color: #F2F2F3;
}

QLabel.card-hook {
    font-size: 12px;
    color: #A7A8AE;
    font-style: italic;
    background-color: #222326;
    padding: 6px 8px;
    border-radius: 6px;
}

QLabel.badge {
    font-size: 11px;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 10px;
    background-color: #1D2A46;
    color: #4F7CFF;
    border: 1px solid #2D3F69;
}

QLineEdit, QTextEdit, QComboBox, QDateEdit {
    background-color: #222326;
    border: 1px solid #3A3B40;
    border-radius: 8px;
    padding: 8px 12px;
    color: #F2F2F3;
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QDateEdit:focus {
    border: 1px solid #4F7CFF;
}

QPushButton {
    background-color: #2A2B2F;
    border: 1px solid #3A3B40;
    border-radius: 8px;
    padding: 7px 14px;
    font-weight: 500;
    color: #F2F2F3;
}

QPushButton:hover {
    background-color: #35363B;
    border-color: #4A4B52;
}

QPushButton:pressed {
    background-color: #1E1F22;
}

QPushButton.primary-btn {
    background-color: #4F7CFF;
    border: 1px solid #4F7CFF;
    color: #FFFFFF;
    font-weight: 600;
}

QPushButton.primary-btn:hover {
    background-color: #6B91FF;
    border-color: #6B91FF;
}

QPushButton.primary-btn:pressed {
    background-color: #3B68E8;
}

QPushButton.danger-btn {
    background-color: #381414;
    border: 1px solid #5C2323;
    color: #EF4444;
}

QPushButton.danger-btn:hover {
    background-color: #4D1A1A;
}

QScrollArea {
    background: transparent;
    border: none;
}

QScrollBar:vertical {
    border: none;
    background: #18191B;
    width: 6px;
    margin: 0;
}

QScrollBar::handle:vertical {
    background: #3A3B40;
    min-height: 20px;
    border-radius: 3px;
}

QScrollBar::handle:vertical:hover {
    background: #4A4B52;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QMenu {
    background-color: #2A2B2F;
    border: 1px solid #3A3B40;
    border-radius: 8px;
    padding: 4px;
}

QMenu::item {
    padding: 6px 20px;
    border-radius: 4px;
}

QMenu::item:selected {
    background-color: #4F7CFF;
    color: #FFFFFF;
}
"""

LIGHT_THEME = """
QWidget {
    background-color: #F7F7F8;
    color: #17181A;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, sans-serif;
    font-size: 13px;
    selection-background-color: #2563EB;
    selection-color: #FFFFFF;
}

QMainWindow, QDialog {
    background-color: #F7F7F8;
}

QFrame.board-column {
    background-color: #FFFFFF;
    border: 1px solid #E1E1E5;
    border-radius: 12px;
}

QFrame.post-card {
    background-color: #FFFFFF;
    border: 1px solid #E1E1E5;
    border-radius: 10px;
}

QFrame.post-card:hover {
    border: 1px solid #2563EB;
    background-color: #F9FAFB;
}

QLabel {
    background: transparent;
}

QLabel.header-title {
    font-size: 16px;
    font-weight: 700;
    color: #17181A;
}

QLabel.header-subtitle {
    font-size: 12px;
    color: #5F6066;
}

QLabel.column-title {
    font-size: 14px;
    font-weight: 600;
    color: #17181A;
}

QLabel.card-title {
    font-size: 13px;
    font-weight: 600;
    color: #17181A;
}

QLabel.card-hook {
    font-size: 12px;
    color: #5F6066;
    font-style: italic;
    background-color: #F0F0F2;
    padding: 6px 8px;
    border-radius: 6px;
}

QLabel.badge {
    font-size: 11px;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 10px;
    background-color: #EFF6FF;
    color: #2563EB;
    border: 1px solid #BFDBFE;
}

QLineEdit, QTextEdit, QComboBox, QDateEdit {
    background-color: #FFFFFF;
    border: 1px solid #E1E1E5;
    border-radius: 8px;
    padding: 8px 12px;
    color: #17181A;
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QDateEdit:focus {
    border: 1px solid #2563EB;
}

QPushButton {
    background-color: #FFFFFF;
    border: 1px solid #E1E1E5;
    border-radius: 8px;
    padding: 7px 14px;
    font-weight: 500;
    color: #17181A;
}

QPushButton:hover {
    background-color: #F9FAFB;
    border-color: #CACBD1;
}

QPushButton:pressed {
    background-color: #F0F0F2;
}

QPushButton.primary-btn {
    background-color: #2563EB;
    border: 1px solid #2563EB;
    color: #FFFFFF;
    font-weight: 600;
}

QPushButton.primary-btn:hover {
    background-color: #1D4ED8;
    border-color: #1D4ED8;
}

QPushButton.primary-btn:pressed {
    background-color: #1E40AF;
}

QPushButton.danger-btn {
    background-color: #FEE2E2;
    border: 1px solid #FCA5A5;
    color: #DC2626;
}

QPushButton.danger-btn:hover {
    background-color: #FECACA;
}

QScrollArea {
    background: transparent;
    border: none;
}

QScrollBar:vertical {
    border: none;
    background: #F7F7F8;
    width: 6px;
    margin: 0;
}

QScrollBar::handle:vertical {
    background: #CACBD1;
    min-height: 20px;
    border-radius: 3px;
}

QScrollBar::handle:vertical:hover {
    background: #A7A8AE;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QMenu {
    background-color: #FFFFFF;
    border: 1px solid #E1E1E5;
    border-radius: 8px;
    padding: 4px;
}

QMenu::item {
    padding: 6px 20px;
    border-radius: 4px;
}

QMenu::item:selected {
    background-color: #2563EB;
    color: #FFFFFF;
}
"""

class PostCardWidget(QFrame):
    """Clean Apple-style Post Card on the Planning Board."""
    clicked = pyqtSignal(int)
    status_changed = pyqtSignal(int, str)
    deleted = pyqtSignal(int)

    def __init__(self, post: Dict[str, Any], parent=None):
        super().__init__(parent)
        self.post = post
        self.post_id = post["id"]
        self.setProperty("class", "post-card")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        # Top row: Title + Actions menu button
        top_row = QHBoxLayout()
        title_lbl = QLabel(self.post.get("title", "Bez názvu"))
        title_lbl.setProperty("class", "card-title")
        title_lbl.setWordWrap(True)
        top_row.addWidget(title_lbl, 1)

        menu_btn = QPushButton("•••")
        menu_btn.setFixedSize(26, 22)
        menu_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        menu_btn.clicked.connect(self.show_context_menu)
        top_row.addWidget(menu_btn)
        layout.addLayout(top_row)

        # Hook preview
        hook_text = self.post.get("pillar_story", "") or self.post.get("full_post_text", "")
        if hook_text:
            first_line = hook_text.strip().split("\n")[0]
            if len(first_line) > 90:
                first_line = first_line[:87] + "..."
            hook_lbl = QLabel(f"„{first_line}“")
            hook_lbl.setProperty("class", "card-hook")
            hook_lbl.setWordWrap(True)
            layout.addWidget(hook_lbl)

        # Bottom row: Tags / Visual / Date
        bottom_row = QHBoxLayout()
        visual_type = self.post.get("pillar_visual", "")
        if visual_type:
            vis_badge = QLabel(visual_type[:18])
            vis_badge.setProperty("class", "badge")
            bottom_row.addWidget(vis_badge)

        target_date = self.post.get("target_date")
        if target_date:
            date_lbl = QLabel(f"📅 {target_date}")
            date_lbl.setStyleSheet("font-size: 11px; color: #A7A8AE;")
            bottom_row.addWidget(date_lbl)

        bottom_row.addStretch()
        layout.addLayout(bottom_row)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit(self.post_id)
        super().mousePressEvent(event)

    def show_context_menu(self):
        menu = QMenu(self)
        edit_act = menu.addAction("✏️ Upravit v Creator Flow")
        copy_act = menu.addAction("📋 Kopírovat text postu")
        menu.addSeparator()

        move_menu = menu.addMenu("➡️ Přesunout do...")
        for status_code, status_name in [
            ("backlog", "💡 Nápady"),
            ("draft", "✍️ Rozpracováno"),
            ("ready", "✨ Připraveno"),
            ("published", "🚀 Publikováno")
        ]:
            if status_code != self.post.get("status"):
                act = move_menu.addAction(status_name)
                act.triggered.connect(lambda checked, s=status_code: self.status_changed.emit(self.post_id, s))

        menu.addSeparator()
        del_act = menu.addAction("🗑️ Smazat příspěvek")

        action = menu.exec(self.mapToGlobal(self.rect().bottomRight()))
        if action == edit_act:
            self.clicked.emit(self.post_id)
        elif action == copy_act:
            full_text = self.post.get("full_post_text", "")
            QApplication.clipboard().setText(full_text)
        elif action == del_act:
            self.deleted.emit(self.post_id)


class CreatorFlowDialog(QDialog):
    """
    The 6-Pillar Creator Flow Modal:
    PŘÍBĚH → EMOCE/KONFLIKT → MYŠLENKA → FOTOGRAFIE/DŮKAZ → MARTIN VISION → PŘECHOD NA WEB
    """
    def __init__(self, db: Database, post_id: Optional[int] = None, initial_status: str = "draft", parent=None):
        super().__init__(parent)
        self.db = db
        self.post_id = post_id
        self.initial_status = initial_status
        self.setWindowTitle("Martin Vision — 6-Pillar Content Creator Flow")
        self.resize(1100, 750)
        self.init_ui()
        self.load_data()

    def init_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)

        # Splitter between Builder Form (Left) and Live Preview (Right)
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # LEFT: 6-Pillar Input Form
        form_container = QWidget()
        form_layout = QVBoxLayout(form_container)
        form_layout.setContentsMargins(0, 0, 10, 0)
        form_layout.setSpacing(12)

        # Header Title & Date
        header_row = QHBoxLayout()
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Název postu (např. Stará fotka a paměť vs. technika)")
        header_row.addWidget(self.title_input, 2)

        self.status_combo = QComboBox()
        self.status_combo.addItems(["💡 Nápady (backlog)", "✍️ Rozpracováno (draft)", "✨ Připraveno (ready)", "🚀 Publikováno (published)"])
        header_row.addWidget(self.status_combo, 1)

        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate().addDays(2))
        header_row.addWidget(self.date_input, 1)
        form_layout.addLayout(header_row)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout(scroll_widget)
        scroll_layout.setSpacing(14)

        # --- 1. PŘÍBĚH ---
        p1_box = QVBoxLayout()
        p1_lbl = QLabel("1. PŘÍBĚH (Hook & kontext)")
        p1_lbl.setStyleSheet("font-weight: 700; color: #4F7CFF;")
        p1_desc = QLabel("Začni konkrétní situací. Žádná reklama ani nabídka služeb na začátku.")
        p1_desc.setStyleSheet("font-size: 11px; color: #A7A8AE;")
        self.story_input = QTextEdit()
        self.story_input.setPlaceholderText("„Včera jsem se díval na jednu ze svých starších fotek a uvědomil si něco zvláštního...“")
        self.story_input.setMaximumHeight(75)
        self.story_input.textChanged.connect(self.update_live_preview)
        p1_box.addWidget(p1_lbl)
        p1_box.addWidget(p1_desc)
        p1_box.addWidget(self.story_input)
        scroll_layout.addLayout(p1_box)

        # --- 2. EMOCE / KONFLIKT ---
        p2_box = QVBoxLayout()
        p2_lbl = QLabel("2. EMOCE / KONFLIKT")
        p2_lbl.setStyleSheet("font-weight: 700; color: #4F7CFF;")
        p2_top = QHBoxLayout()
        self.emotion_combo = QComboBox()
        self.emotion_combo.addItems(EMOTION_TYPES)
        self.emotion_combo.currentIndexChanged.connect(self.update_live_preview)
        p2_top.addWidget(QLabel("Typ:"), 0)
        p2_top.addWidget(self.emotion_combo, 1)
        self.emotion_input = QTextEdit()
        self.emotion_input.setPlaceholderText("Problém, překvapení, chyba, kontrast nebo nečekaný výsledek...")
        self.emotion_input.setMaximumHeight(75)
        self.emotion_input.textChanged.connect(self.update_live_preview)
        p2_box.addWidget(p2_lbl)
        p2_box.addLayout(p2_top)
        p2_box.addWidget(self.emotion_input)
        scroll_layout.addLayout(p2_box)

        # --- 3. MYŠLENKA ---
        p3_box = QVBoxLayout()
        p3_lbl = QLabel("3. MYŠLENKA (Hodnota & Aha-moment)")
        p3_lbl.setStyleSheet("font-weight: 700; color: #4F7CFF;")
        p3_desc = QLabel("Z příběhu musí vyplynout něco většího než samotná historka.")
        p3_desc.setStyleSheet("font-size: 11px; color: #A7A8AE;")
        self.insight_input = QTextEdit()
        self.insight_input.setPlaceholderText("„Časem jsem zjistil, že technicky dokonalá fotka nemusí mít paměť...“")
        self.insight_input.setMaximumHeight(75)
        self.insight_input.textChanged.connect(self.update_live_preview)
        p3_box.addWidget(p3_lbl)
        p3_box.addWidget(p3_desc)
        p3_box.addWidget(self.insight_input)
        scroll_layout.addLayout(p3_box)

        # --- 4. FOTOGRAFIE / DŮKAZ ---
        p4_box = QVBoxLayout()
        p4_lbl = QLabel("4. FOTOGRAFIE / DŮKAZ (Vizuál)")
        p4_lbl.setStyleSheet("font-weight: 700; color: #4F7CFF;")
        p4_top = QHBoxLayout()
        self.visual_combo = QComboBox()
        self.visual_combo.addItems(VISUAL_PROOF_TYPES)
        self.visual_combo.currentIndexChanged.connect(self.update_live_preview)
        p4_top.addWidget(QLabel("Důkaz:"), 0)
        p4_top.addWidget(self.visual_combo, 1)
        self.visual_input = QLineEdit()
        self.visual_input.setPlaceholderText("Popis fotografie (např. Černobílý portrét ve večerním světle)")
        self.visual_input.textChanged.connect(self.update_live_preview)
        p4_box.addWidget(p4_lbl)
        p4_box.addLayout(p4_top)
        p4_box.addWidget(self.visual_input)
        scroll_layout.addLayout(p4_box)

        # --- 5. MARTIN VISION ---
        p5_box = QVBoxLayout()
        p5_lbl = QLabel("5. MARTIN VISION (Propojení se značkou)")
        p5_lbl.setStyleSheet("font-weight: 700; color: #4F7CFF;")
        p5_desc = QLabel("Nenásilné napojení na filozofii značky.")
        p5_desc.setStyleSheet("font-size: 11px; color: #A7A8AE;")
        self.brand_input = QTextEdit()
        self.brand_input.setPlaceholderText("„A přesně proto stavím Martin Vision na zachycení skutečných momentů...“")
        self.brand_input.setMaximumHeight(65)
        self.brand_input.textChanged.connect(self.update_live_preview)
        p5_box.addWidget(p5_lbl)
        p5_box.addWidget(p5_desc)
        p5_box.addWidget(self.brand_input)
        scroll_layout.addLayout(p5_box)

        # --- 6. PŘECHOD NA WEB ---
        p6_box = QVBoxLayout()
        p6_lbl = QLabel("6. PŘECHOD NA WEB (Subtle CTA)")
        p6_lbl.setStyleSheet("font-weight: 700; color: #4F7CFF;")
        self.web_combo = QComboBox()
        self.web_combo.addItems(WEB_TRANSITION_STYLES)
        self.web_combo.currentIndexChanged.connect(self.update_live_preview)
        p6_box.addWidget(p6_lbl)
        p6_box.addWidget(self.web_combo)
        scroll_layout.addLayout(p6_box)

        scroll_area.setWidget(scroll_widget)
        form_layout.addWidget(scroll_area)

        # Action Buttons
        btn_row = QHBoxLayout()
        if self.post_id:
            self.delete_btn = QPushButton("Smazat")
            self.delete_btn.setProperty("class", "danger-btn")
            self.delete_btn.clicked.connect(self.handle_delete)
            btn_row.addWidget(self.delete_btn)

        btn_row.addStretch()
        cancel_btn = QPushButton("Zrušit")
        cancel_btn.clicked.connect(self.reject)
        btn_row.addWidget(cancel_btn)

        save_btn = QPushButton("💾 Uložit do Planneru")
        save_btn.setProperty("class", "primary-btn")
        save_btn.clicked.connect(self.handle_save)
        btn_row.addWidget(save_btn)
        form_layout.addLayout(btn_row)

        splitter.addWidget(form_container)

        # RIGHT: Live Threads Preview & 80/20 Balance Inspector
        preview_container = QWidget()
        preview_layout = QVBoxLayout(preview_container)
        preview_layout.setContentsMargins(10, 0, 0, 0)
        preview_layout.setSpacing(12)

        preview_header = QLabel("📱 Náhled Threads Postu (Live)")
        preview_header.setStyleSheet("font-weight: 700; font-size: 14px;")
        preview_layout.addWidget(preview_header)

        # 80/20 Balance Bar
        balance_box = QFrame()
        balance_box.setStyleSheet("background-color: #222326; border: 1px solid #3A3B40; border-radius: 8px; padding: 10px;")
        bal_layout = QVBoxLayout(balance_box)
        bal_layout.setSpacing(4)
        self.balance_lbl = QLabel("Pravidlo poměru: 80 % Hodnota / 20 % Martin Vision")
        self.balance_lbl.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.balance_bar = QProgressBar()
        self.balance_bar.setRange(0, 100)
        self.balance_bar.setValue(80)
        self.balance_bar.setTextVisible(False)
        self.balance_bar.setFixedHeight(8)
        self.balance_bar.setStyleSheet("QProgressBar::chunk { background-color: #4F7CFF; border-radius: 4px; }")
        bal_layout.addWidget(self.balance_lbl)
        bal_layout.addWidget(self.balance_bar)
        preview_layout.addWidget(balance_box)

        # Preview Text Box (Mobile look)
        self.preview_box = QTextEdit()
        self.preview_box.setReadOnly(False)
        self.preview_box.setStyleSheet("background-color: #222326; border: 1px solid #3A3B40; border-radius: 10px; padding: 14px; font-size: 13px; line-height: 1.5;")
        preview_layout.addWidget(self.preview_box, 1)

        # Stats & Quick Copy
        stats_row = QHBoxLayout()
        self.char_lbl = QLabel("0 znaků | ~0 slov")
        self.char_lbl.setStyleSheet("font-size: 11px; color: #A7A8AE;")
        stats_row.addWidget(self.char_lbl)
        stats_row.addStretch()

        copy_btn = QPushButton("📋 Kopírovat post")
        copy_btn.clicked.connect(self.copy_post_to_clipboard)
        stats_row.addWidget(copy_btn)

        ai_prompt_btn = QPushButton("🤖 Kopírovat AI Prompt")
        ai_prompt_btn.clicked.connect(self.copy_ai_prompt)
        stats_row.addWidget(ai_prompt_btn)

        preview_layout.addLayout(stats_row)

        splitter.addWidget(preview_container)
        splitter.setSizes([600, 500])
        main_layout.addWidget(splitter)

    def load_data(self):
        if self.post_id:
            post = self.db.get_post_by_id(self.post_id)
            if post:
                self.title_input.setText(post.get("title", ""))
                status = post.get("status", "draft")
                status_idx = {"backlog": 0, "draft": 1, "ready": 2, "published": 3}.get(status, 1)
                self.status_combo.setCurrentIndex(status_idx)

                if post.get("target_date"):
                    self.date_input.setDate(QDate.fromString(post["target_date"], "yyyy-MM-dd"))

                self.story_input.setPlainText(post.get("pillar_story", ""))
                self.emotion_input.setPlainText(post.get("pillar_emotion", ""))
                self.insight_input.setPlainText(post.get("pillar_insight", ""))
                self.visual_input.setText(post.get("pillar_visual", ""))
                self.brand_input.setPlainText(post.get("pillar_brand", ""))

                web_cta = post.get("pillar_web", "")
                idx = self.web_combo.findText(web_cta)
                if idx >= 0: self.web_combo.setCurrentIndex(idx)
        else:
            status_idx = {"backlog": 0, "draft": 1, "ready": 2, "published": 3}.get(self.initial_status, 1)
            self.status_combo.setCurrentIndex(status_idx)

        self.update_live_preview()

    def update_live_preview(self):
        story = self.story_input.toPlainText()
        emotion = self.emotion_input.toPlainText()
        insight = self.insight_input.toPlainText()
        brand = self.brand_input.toPlainText()
        web_cta = self.web_combo.currentText()

        assembled = ContentPipeline.assemble_post(story, emotion, insight, brand, web_cta)
        self.preview_box.setPlainText(assembled)

        # Update character stats
        char_count = len(assembled)
        word_count = len(assembled.split()) if assembled else 0
        self.char_lbl.setText(f"{char_count} znaků | {word_count} slov (Threads limit: 10 000)")

        # Calculate 80/20 balance
        val_part = f"{story} {emotion} {insight}"
        brand_part = f"{brand} {web_cta}"
        pct_val, pct_brand = ContentPipeline.calculate_balance_ratio(val_part, brand_part)
        self.balance_bar.setValue(pct_val)
        self.balance_lbl.setText(f"Pravidlo poměru: {pct_val} % Hodnota / {pct_brand} % Značka (Cíl: ~80/20)")

    def handle_save(self):
        title = self.title_input.text().strip()
        if not title:
            # Fallback to first line of story
            story_first = self.story_input.toPlainText().strip().split("\n")[0]
            title = story_first[:35] if story_first else "Nový příspěvek"

        status_map = {0: "backlog", 1: "draft", 2: "ready", 3: "published"}
        status = status_map.get(self.status_combo.currentIndex(), "draft")
        target_date = self.date_input.date().toString("yyyy-MM-dd")

        data = {
            "id": self.post_id,
            "title": title,
            "status": status,
            "target_date": target_date,
            "pillar_story": self.story_input.toPlainText(),
            "pillar_emotion": self.emotion_input.toPlainText(),
            "pillar_insight": self.insight_input.toPlainText(),
            "pillar_visual": f"{self.visual_combo.currentText()}: {self.visual_input.text().strip()}",
            "pillar_brand": self.brand_input.toPlainText(),
            "pillar_web": self.web_combo.currentText(),
            "full_post_text": self.preview_box.toPlainText()
        }

        self.db.save_post(data)
        self.accept()

    def handle_delete(self):
        if self.post_id:
            reply = QMessageBox.question(
                self, "Smazat příspěvek",
                "Opravdu chcete tento příspěvek smazat z databáze?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.Yes:
                self.db.delete_post(self.post_id)
                self.accept()

    def copy_post_to_clipboard(self):
        text = self.preview_box.toPlainText()
        QApplication.clipboard().setText(text)
        QMessageBox.information(self, "Zkopírováno", "Příspěvek byl zkopírován do schránky!")

    def copy_ai_prompt(self):
        prompt = ContentPipeline.generate_ai_creator_prompt(
            topic=self.title_input.text(),
            story_hook=self.story_input.toPlainText(),
            emotion_type=self.emotion_combo.currentText(),
            insight_idea=self.insight_input.toPlainText(),
            visual_type=self.visual_combo.currentText(),
            web_style=self.web_combo.currentText()
        )
        QApplication.clipboard().setText(prompt)
        QMessageBox.information(self, "AI Prompt zkopírován", "Vyladěný prompt byl zkopírován do schránky!")


class MainWindow(QMainWindow):
    """Main Planning Board Window."""
    def __init__(self, db: Database):
        super().__init__()
        self.db = db
        self.is_dark_mode = True
        self.setWindowTitle("Martin Vision — Planning Board")
        self.resize(1360, 840)
        self.apply_theme()
        self.init_ui()
        self.refresh_board()

    def apply_theme(self):
        self.setStyleSheet(DARK_THEME if self.is_dark_mode else LIGHT_THEME)

    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        self.apply_theme()

    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(24, 20, 24, 20)
        main_layout.setSpacing(18)

        # Top Navigation & Header
        top_bar = QHBoxLayout()
        
        # Left: Brand Title
        brand_layout = QVBoxLayout()
        brand_layout.setSpacing(2)
        title_lbl = QLabel("Martin Vision")
        title_lbl.setProperty("class", "header-title")
        sub_lbl = QLabel("Planning Board & Content Pipeline")
        sub_lbl.setProperty("class", "header-subtitle")
        brand_layout.addWidget(title_lbl)
        brand_layout.addWidget(sub_lbl)
        top_bar.addLayout(brand_layout)

        top_bar.addSpacing(30)

        # Center: Search & Filter
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Hledat příspěvek nebo hook...")
        self.search_input.setFixedWidth(300)
        self.search_input.textChanged.connect(self.refresh_board)
        top_bar.addWidget(self.search_input)

        top_bar.addStretch()

        # Right: Actions
        ai_btn = QPushButton("🤖 AI Prompt Studio")
        ai_btn.clicked.connect(self.open_ai_studio)
        top_bar.addWidget(ai_btn)

        theme_btn = QPushButton("🌗 Přepnout režim")
        theme_btn.clicked.connect(self.toggle_theme)
        top_bar.addWidget(theme_btn)

        new_post_btn = QPushButton("+ Nový příspěvek")
        new_post_btn.setProperty("class", "primary-btn")
        new_post_btn.clicked.connect(lambda: self.open_creator_flow())
        top_bar.addWidget(new_post_btn)

        main_layout.addLayout(top_bar)

        # KANBAN PLANNING BOARD COLUMNS
        self.board_layout = QHBoxLayout()
        self.board_layout.setSpacing(16)

        # 4 Standard Columns
        self.columns = [
            ("backlog", "💡 Nápady (Backlog)"),
            ("draft", "✍️ Rozpracováno"),
            ("ready", "✨ Připraveno"),
            ("published", "🚀 Publikováno")
        ]

        self.column_widgets = {}

        for status_code, status_title in self.columns:
            col_frame = QFrame()
            col_frame.setProperty("class", "board-column")
            col_vbox = QVBoxLayout(col_frame)
            col_vbox.setContentsMargins(14, 14, 14, 14)
            col_vbox.setSpacing(10)

            # Column Header
            col_head = QHBoxLayout()
            head_title = QLabel(status_title)
            head_title.setProperty("class", "column-title")
            col_head.addWidget(head_title)

            count_badge = QLabel("0")
            count_badge.setProperty("class", "badge")
            col_head.addWidget(count_badge)
            col_head.addStretch()

            add_btn = QPushButton("+")
            add_btn.setFixedSize(24, 24)
            add_btn.setToolTip("Přidat sem nový příspěvek")
            add_btn.clicked.connect(lambda checked, s=status_code: self.open_creator_flow(initial_status=s))
            col_head.addWidget(add_btn)
            col_vbox.addLayout(col_head)

            # Cards Scroll Container
            scroll = QScrollArea()
            scroll.setWidgetResizable(True)
            cards_container = QWidget()
            cards_layout = QVBoxLayout(cards_container)
            cards_layout.setContentsMargins(0, 4, 0, 4)
            cards_layout.setSpacing(10)
            cards_layout.addStretch()
            scroll.setWidget(cards_container)
            col_vbox.addWidget(scroll, 1)

            self.column_widgets[status_code] = {
                "count_badge": count_badge,
                "cards_layout": cards_layout,
                "container": cards_container
            }

            self.board_layout.addWidget(col_frame, 1)

        main_layout.addLayout(self.board_layout, 1)

    def refresh_board(self):
        search_query = self.search_input.text().strip().lower()
        all_posts = self.db.get_all_posts()

        # Clear existing cards in all columns
        for status_code, widgets in self.column_widgets.items():
            layout = widgets["cards_layout"]
            # Remove widgets except the stretch
            while layout.count() > 1:
                item = layout.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()

        # Group posts by status
        counts = {s[0]: 0 for s in self.columns}

        for post in all_posts:
            status = post.get("status", "draft")
            if status not in counts:
                status = "draft"

            # Filter check
            if search_query:
                title_match = search_query in (post.get("title") or "").lower()
                hook_match = search_query in (post.get("pillar_story") or "").lower()
                body_match = search_query in (post.get("full_post_text") or "").lower()
                if not (title_match or hook_match or body_match):
                    continue

            counts[status] += 1
            card = PostCardWidget(post)
            card.clicked.connect(self.open_creator_flow)
            card.status_changed.connect(self.handle_status_change)
            card.deleted.connect(self.handle_delete_post)

            # Insert before stretch
            self.column_widgets[status]["cards_layout"].insertWidget(
                self.column_widgets[status]["cards_layout"].count() - 1, card
            )

        # Update count badges
        for status_code, count in counts.items():
            self.column_widgets[status_code]["count_badge"].setText(str(count))

    def open_creator_flow(self, post_id: Optional[int] = None, initial_status: str = "draft"):
        dialog = CreatorFlowDialog(self.db, post_id=post_id, initial_status=initial_status, parent=self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.refresh_board()

    def handle_status_change(self, post_id: int, new_status: str):
        self.db.update_post_status(post_id, new_status)
        self.refresh_board()

    def handle_delete_post(self, post_id: int):
        reply = QMessageBox.question(
            self, "Smazat příspěvek",
            "Opravdu chcete tento příspěvek smazat z databáze?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.db.delete_post(post_id)
            self.refresh_board()

    def open_ai_studio(self):
        prompt = ContentPipeline.generate_ai_creator_prompt(
            topic="Paměť fotografie vs. technická dokonalost",
            story_hook="Včera jsem našel jednu ze svých prvních fotek...",
            emotion_type="Kontrast / Nostalgie",
            insight_idea="Technicky je dnes spousta fotek lepších, ale staré mají paměť.",
            visual_type="Výsledná fotografie",
            web_style="Některé z nich najdeš tady: martinvision.cz"
        )
        QApplication.clipboard().setText(prompt)
        QMessageBox.information(
            self, "AI Master Prompt",
            "Kompletní 6-pilířový prompt pro generování postů podle Martin Vision byl zkopírován do schránky!"
        )


def launch_gui():
    app = QApplication.instance() or QApplication(sys.argv)
    app.setApplicationName("SocialPlanner")
    
    db = Database()
    window = MainWindow(db)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    launch_gui()
