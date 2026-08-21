"""
SocialPlanner — Dynamic Markdown-Driven Content Planning OS.
Native PyQt6 Apple-style workspace with 6-Pillar Creator Flow,
Sidebar Navigation, Interconnection Graph, and 1-Click AI Context Studio.
"""
import sys
import os
import json
import re
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any, List

from PyQt6.QtCore import Qt, pyqtSignal, QSize, QDate, QTimer
from PyQt6.QtGui import QFont, QIcon, QColor, QPalette, QClipboard, QAction, QKeySequence
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QLabel, QPushButton, QLineEdit, QTextEdit, QComboBox,
    QScrollArea, QFrame, QDialog, QMessageBox, QSplitter, QProgressBar,
    QDateEdit, QMenu, QGraphicsDropShadowEffect, QSizePolicy, QStackedWidget,
    QTabWidget, QListWidget, QListWidgetItem, QCheckBox
)

from engine.db import Database
from engine.storage import StorageEngine
from engine.ai_context import AIContextEngine
from engine.pipeline import (
    ContentPipeline, EMOTION_TYPES, VISUAL_PROOF_TYPES, WEB_TRANSITION_STYLES
)

# Apple-Style Semantic Tokens & Styling (Dark / Light)
DARK_THEME = """
QWidget {
    background-color: #18191B;
    color: #F2F2F3;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Inter", "Segoe UI", Roboto, sans-serif;
    font-size: 13px;
    selection-background-color: #4F7CFF;
    selection-color: #FFFFFF;
}

QMainWindow, QDialog {
    background-color: #18191B;
}

/* SIDEBAR */
QFrame#sidebar {
    background-color: #1E1F22;
    border-right: 1px solid #2C2D32;
}

QPushButton.nav-btn {
    background-color: transparent;
    border: none;
    border-radius: 8px;
    padding: 10px 14px;
    text-align: left;
    font-weight: 500;
    font-size: 13px;
    color: #A7A8AE;
}

QPushButton.nav-btn:hover {
    background-color: #26272B;
    color: #F2F2F3;
}

QPushButton.nav-btn[active="true"] {
    background-color: #2A2B2F;
    color: #FFFFFF;
    font-weight: 600;
}

/* CARDS & PANELS */
QFrame.apple-card {
    background-color: #222326;
    border: 1px solid #303136;
    border-radius: 12px;
}

QFrame.board-column {
    background-color: #1E1F22;
    border: 1px solid #2C2D32;
    border-radius: 12px;
}

QFrame.post-card {
    background-color: #26272B;
    border: 1px solid #36373D;
    border-radius: 10px;
}

QFrame.post-card:hover {
    border: 1px solid #4F7CFF;
    background-color: #2C2D33;
}

QLabel {
    background: transparent;
}

QLabel.header-title {
    font-size: 18px;
    font-weight: 700;
    color: #F2F2F3;
    letter-spacing: -0.01em;
}

QLabel.header-subtitle {
    font-size: 12px;
    color: #8E8F96;
}

QLabel.column-title {
    font-size: 13px;
    font-weight: 600;
    color: #D6D7DC;
}

QLabel.card-title {
    font-size: 13px;
    font-weight: 600;
    color: #F2F2F3;
}

QLabel.card-hook {
    font-size: 12px;
    color: #B5B6BC;
    background-color: #1E1F22;
    padding: 6px 8px;
    border-radius: 6px;
}

QLabel.pill-badge {
    font-size: 11px;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 6px;
    background-color: #2A2B30;
    color: #8E9099;
    border: 1px solid #383940;
}

QLabel.pill-badge-active {
    font-size: 11px;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 6px;
    background-color: #1D2A46;
    color: #6B91FF;
    border: 1px solid #2D3F69;
}

QLineEdit, QTextEdit, QComboBox, QDateEdit {
    background-color: #1E1F22;
    border: 1px solid #34353B;
    border-radius: 8px;
    padding: 8px 12px;
    color: #F2F2F3;
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QDateEdit:focus {
    border: 1px solid #4F7CFF;
    background-color: #222326;
}

QPushButton {
    background-color: #26272B;
    border: 1px solid #36373D;
    border-radius: 8px;
    padding: 7px 14px;
    font-weight: 500;
    color: #F2F2F3;
}

QPushButton:hover {
    background-color: #303136;
    border-color: #4A4B52;
}

QPushButton.primary-btn {
    background-color: #4F7CFF;
    border: 1px solid #4F7CFF;
    color: #FFFFFF;
    font-weight: 600;
}

QPushButton.primary-btn:hover {
    background-color: #638CFF;
}

QPushButton.secondary-btn {
    background-color: #222326;
    border: 1px solid #34353B;
    color: #D6D7DC;
}

QPushButton.danger-btn {
    background-color: #381414;
    border: 1px solid #5C2323;
    color: #F87171;
}

QPushButton.danger-btn:hover {
    background-color: #4A1A1A;
}

QScrollBar:vertical {
    border: none;
    background: transparent;
    width: 6px;
}

QScrollBar::handle:vertical {
    background: #3A3B40;
    border-radius: 3px;
    min-height: 20px;
}

QScrollBar::handle:vertical:hover {
    background: #55565C;
}

QProgressBar {
    border: none;
    background-color: #1E1F22;
    border-radius: 4px;
    text-align: center;
    height: 8px;
}

QProgressBar::chunk {
    background-color: #4F7CFF;
    border-radius: 4px;
}
"""

LIGHT_THEME = """
QWidget {
    background-color: #F7F7F8;
    color: #17181A;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Inter", "Segoe UI", Roboto, sans-serif;
    font-size: 13px;
    selection-background-color: #2563EB;
    selection-color: #FFFFFF;
}

QMainWindow, QDialog {
    background-color: #F7F7F8;
}

/* SIDEBAR */
QFrame#sidebar {
    background-color: #FFFFFF;
    border-right: 1px solid #E5E5E8;
}

QPushButton.nav-btn {
    background-color: transparent;
    border: none;
    border-radius: 8px;
    padding: 10px 14px;
    text-align: left;
    font-weight: 500;
    font-size: 13px;
    color: #5F6066;
}

QPushButton.nav-btn:hover {
    background-color: #F0F0F2;
    color: #17181A;
}

QPushButton.nav-btn[active="true"] {
    background-color: #E8EBF0;
    color: #0F172A;
    font-weight: 600;
}

/* CARDS & PANELS */
QFrame.apple-card {
    background-color: #FFFFFF;
    border: 1px solid #E2E2E6;
    border-radius: 12px;
}

QFrame.board-column {
    background-color: #F0F0F3;
    border: 1px solid #E2E2E6;
    border-radius: 12px;
}

QFrame.post-card {
    background-color: #FFFFFF;
    border: 1px solid #E2E2E6;
    border-radius: 10px;
}

QFrame.post-card:hover {
    border: 1px solid #2563EB;
    background-color: #FAFAFC;
}

QLabel {
    background: transparent;
}

QLabel.header-title {
    font-size: 18px;
    font-weight: 700;
    color: #17181A;
    letter-spacing: -0.01em;
}

QLabel.header-subtitle {
    font-size: 12px;
    color: #5F6066;
}

QLabel.column-title {
    font-size: 13px;
    font-weight: 600;
    color: #334155;
}

QLabel.card-title {
    font-size: 13px;
    font-weight: 600;
    color: #17181A;
}

QLabel.card-hook {
    font-size: 12px;
    color: #475569;
    background-color: #F1F5F9;
    padding: 6px 8px;
    border-radius: 6px;
}

QLabel.pill-badge {
    font-size: 11px;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 6px;
    background-color: #F1F5F9;
    color: #64748B;
    border: 1px solid #E2E8F0;
}

QLabel.pill-badge-active {
    font-size: 11px;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 6px;
    background-color: #EFF6FF;
    color: #2563EB;
    border: 1px solid #BFDBFE;
}

QLineEdit, QTextEdit, QComboBox, QDateEdit {
    background-color: #FFFFFF;
    border: 1px solid #D1D1D6;
    border-radius: 8px;
    padding: 8px 12px;
    color: #17181A;
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QDateEdit:focus {
    border: 1px solid #2563EB;
    background-color: #FFFFFF;
}

QPushButton {
    background-color: #FFFFFF;
    border: 1px solid #D1D1D6;
    border-radius: 8px;
    padding: 7px 14px;
    font-weight: 500;
    color: #17181A;
}

QPushButton:hover {
    background-color: #F5F5F7;
    border-color: #B5B5BA;
}

QPushButton.primary-btn {
    background-color: #2563EB;
    border: 1px solid #2563EB;
    color: #FFFFFF;
    font-weight: 600;
}

QPushButton.primary-btn:hover {
    background-color: #1D4ED8;
}

QPushButton.secondary-btn {
    background-color: #F1F5F9;
    border: 1px solid #E2E8F0;
    color: #334155;
}

QPushButton.danger-btn {
    background-color: #FEE2E2;
    border: 1px solid #FCA5A5;
    color: #DC2626;
}

QPushButton.danger-btn:hover {
    background-color: #FECACA;
}

QScrollBar:vertical {
    border: none;
    background: transparent;
    width: 6px;
}

QScrollBar::handle:vertical {
    background: #CBD5E1;
    border-radius: 3px;
    min-height: 20px;
}

QProgressBar {
    border: none;
    background-color: #E2E8F0;
    border-radius: 4px;
    text-align: center;
    height: 8px;
}

QProgressBar::chunk {
    background-color: #2563EB;
    border-radius: 4px;
}
"""

def add_apple_shadow(widget: QWidget, blur: int = 16, y_offset: int = 4, alpha: int = 40):
    """Applies a soft Apple drop shadow effect to a widget."""
    shadow = QGraphicsDropShadowEffect(widget)
    shadow.setBlurRadius(blur)
    shadow.setOffset(0, y_offset)
    shadow.setColor(QColor(0, 0, 0, alpha))
    widget.setGraphicsEffect(shadow)


# ==============================================================================
# 6-PILLAR POST BUILDER & INTERCONNECTION MODAL DIALOG
# ==============================================================================
class PostEditorDialog(QDialog):
    def __init__(self, parent=None, post_data: Optional[Dict[str, Any]] = None, db: Optional[Database] = None, storage: Optional[StorageEngine] = None):
        super().__init__(parent)
        self.db = db or Database()
        self.storage = storage or StorageEngine()
        self.post_data = post_data or {}
        self.setWindowTitle("Editace příspěvku (6-Pillar Flow)" if post_data else "Nový příspěvek (6-Pillar Flow)")
        self.resize(1050, 780)
        self.setModal(True)
        self.init_ui()
        self.load_data()
        self.update_live_preview()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 20, 24, 24)
        main_layout.setSpacing(16)

        # Header bar
        header_layout = QHBoxLayout()
        title_box = QVBoxLayout()
        title_box.setSpacing(2)
        
        self.header_title = QLabel("Struktura příspěvku (80 % Hodnota / 20 % Brand)")
        self.header_title.setProperty("class", "header-title")
        self.header_subtitle = QLabel("Příběh → Emoce/Konflikt → Myšlenka → Vizuál → Propojení se značkou → Web")
        self.header_subtitle.setProperty("class", "header-subtitle")
        title_box.addWidget(self.header_title)
        title_box.addWidget(self.header_subtitle)
        header_layout.addLayout(title_box)
        header_layout.addStretch()

        self.btn_ai_fill = QPushButton("⚡ Vygenerovat z osnovy")
        self.btn_ai_fill.clicked.connect(self.generate_from_pillars)
        header_layout.addWidget(self.btn_ai_fill)

        main_layout.addLayout(header_layout)

        # Content Splitter (Left: Inputs & Links, Right: Live Preview & Inspector)
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.setChildrenCollapsible(False)

        # --- LEFT SIDE: 6 Pillars Form ---
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 12, 0)
        left_layout.setSpacing(12)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        
        form_container = QWidget()
        form_layout = QVBoxLayout(form_container)
        form_layout.setSpacing(12)
        form_layout.setContentsMargins(0, 0, 8, 0)

        # Meta Row: Title, Status, Category, Target Date
        meta_grid = QGridLayout()
        meta_grid.setSpacing(10)

        meta_grid.addWidget(QLabel("Název konceptu:"), 0, 0)
        self.input_title = QLineEdit()
        self.input_title.setPlaceholderText("např. Paměť starých fotografií vs technika")
        meta_grid.addWidget(self.input_title, 0, 1)

        meta_grid.addWidget(QLabel("Stav:"), 0, 2)
        self.combo_status = QComboBox()
        self.combo_status.addItems(["backlog", "draft", "ready", "published"])
        meta_grid.addWidget(self.combo_status, 0, 3)

        meta_grid.addWidget(QLabel("Kategorie:"), 1, 0)
        self.combo_category = QComboBox()
        self.combo_category.addItems(["story (70%)", "knowhow (20%)", "brand (10%)"])
        meta_grid.addWidget(self.combo_category, 1, 1)

        meta_grid.addWidget(QLabel("Datum plánu:"), 1, 2)
        self.input_date = QDateEdit()
        self.input_date.setCalendarPopup(True)
        self.input_date.setDate(QDate.currentDate().addDays(2))
        meta_grid.addWidget(self.input_date, 1, 3)

        form_layout.addLayout(meta_grid)

        # Interconnection Picker: Linked Formula & Linked Hook
        link_frame = QFrame()
        link_frame.setProperty("class", "apple-card")
        link_layout = QGridLayout(link_frame)
        link_layout.setContentsMargins(12, 10, 12, 10)
        link_layout.setSpacing(8)

        link_layout.addWidget(QLabel("🔗 Propojená formule:"), 0, 0)
        self.combo_formula = QComboBox()
        formulas = self.storage.list_formulas()
        self.formula_ids = []
        for f in formulas:
            self.combo_formula.addItem(f"{f.get('number', '')}. {f.get('name', '')}")
            self.formula_ids.append(f.get("id"))
        link_layout.addWidget(self.combo_formula, 0, 1)

        link_layout.addWidget(QLabel("🔗 Propojený Hook:"), 1, 0)
        self.combo_hook = QComboBox()
        self.combo_hook.addItem("-- Vyber nebo zadej vlastní --")
        hooks_data = self.storage.get_hooks_vault()
        hook_lines = [l.strip() for l in hooks_data.get("content", "").split("\n") if l.strip().startswith(("1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9.", "10.", "11.", "12.", "13.", "14.", "15.", "16.", "17.", "18.", "19.", "20."))]
        for hl in hook_lines:
            clean = re.sub(r'^\d+\.\s*', '', hl).strip('„“" ')
            self.combo_hook.addItem(clean[:65] + ("..." if len(clean) > 65 else ""))
        self.combo_hook.currentIndexChanged.connect(self.on_hook_selected)
        link_layout.addWidget(self.combo_hook, 1, 1)

        form_layout.addWidget(link_frame)

        # 1. PILLAR: Story / Hook
        form_layout.addWidget(QLabel("1. PŘÍBĚH (Hook & kontext chvíle):"))
        self.txt_story = QTextEdit()
        self.txt_story.setPlaceholderText("Včera jsem procházel staré snímky a všiml si zajímavého rozdílu...")
        self.txt_story.setMaximumHeight(80)
        self.txt_story.textChanged.connect(self.update_live_preview)
        form_layout.addWidget(self.txt_story)

        # 2. PILLAR: Emotion / Conflict
        form_layout.addWidget(QLabel("2. EMOCE / PŘEKÁŽKA (Reálné okolnosti, překvapení, chyba):"))
        self.txt_emotion = QTextEdit()
        self.txt_emotion.setPlaceholderText("Dnes mám lepší techniku i čistší barvy, ale tyhle staré fotky mají v sobě přesnou atmosféru onoho dne...")
        self.txt_emotion.setMaximumHeight(80)
        self.txt_emotion.textChanged.connect(self.update_live_preview)
        form_layout.addWidget(self.txt_emotion)

        # 3. PILLAR: Insight / Takeaway
        form_layout.addWidget(QLabel("3. MYŠLENKA (Vhled pro čtenáře bez poučování):"))
        self.txt_insight = QTextEdit()
        self.txt_insight.setPlaceholderText("Fotografie má fungovat jako paměť – vrátit člověku za deset let autentický pocit z konkrétního momentu...")
        self.txt_insight.setMaximumHeight(80)
        self.txt_insight.textChanged.connect(self.update_live_preview)
        form_layout.addWidget(self.txt_insight)

        # 4. PILLAR: Visual Context
        form_layout.addWidget(QLabel("4. VIZUÁL (Popis doprovodné fotografie / momentky):"))
        self.txt_visual = QLineEdit()
        self.txt_visual.setPlaceholderText("Černobílý zrnitý portrét ve večerním protisvětle...")
        form_layout.addWidget(self.txt_visual)

        # 5. PILLAR: Brand Connection
        form_layout.addWidget(QLabel("5. PROPOJENÍ SE ZNAČKOU (Přirozená návaznost na vizi):"))
        self.txt_brand = QTextEdit()
        self.txt_brand.setPlaceholderText("Přesně z toho vycházím při své každodenní tvorbě...")
        self.txt_brand.setMaximumHeight(70)
        self.txt_brand.textChanged.connect(self.update_live_preview)
        form_layout.addWidget(self.txt_brand)

        # 6. PILLAR: Web CTA
        form_layout.addWidget(QLabel("6. PŘECHOD NA WEB (Nenásilný závěr / odkaz):"))
        self.combo_web_cta = QComboBox()
        self.combo_web_cta.setEditable(True)
        self.combo_web_cta.addItems(WEB_TRANSITION_STYLES)
        self.combo_web_cta.currentTextChanged.connect(self.update_live_preview)
        form_layout.addWidget(self.combo_web_cta)

        scroll_area.setWidget(form_container)
        left_layout.addWidget(scroll_area)
        splitter.addWidget(left_widget)

        # --- RIGHT SIDE: Live Threads Preview & Inspector ---
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(12, 0, 0, 0)
        right_layout.setSpacing(12)

        preview_card = QFrame()
        preview_card.setProperty("class", "apple-card")
        preview_layout = QVBoxLayout(preview_card)
        preview_layout.setContentsMargins(16, 16, 16, 16)
        preview_layout.setSpacing(10)

        p_header = QHBoxLayout()
        p_title = QLabel("Live Náhled (Threads Sazba)")
        p_title.setProperty("class", "card-title")
        p_header.addWidget(p_title)
        p_header.addStretch()
        
        self.lbl_char_count = QLabel("0 / 500 znaků")
        self.lbl_char_count.setProperty("class", "header-subtitle")
        p_header.addWidget(self.lbl_char_count)
        preview_layout.addLayout(p_header)

        # Live assembled post text editor
        self.txt_assembled = QTextEdit()
        self.txt_assembled.setPlaceholderText("Zde se automaticky skládá finální text příspěvku...")
        preview_layout.addWidget(self.txt_assembled)

        # 80/20 Ratio Inspector
        ratio_box = QVBoxLayout()
        ratio_box.setSpacing(4)
        
        r_header = QHBoxLayout()
        r_title = QLabel("Poměr obsahu (Cíl: 80 % Příběh / 20 % Brand):")
        r_title.setProperty("class", "header-subtitle")
        self.lbl_ratio = QLabel("80 % / 20 %")
        self.lbl_ratio.setProperty("class", "pill-badge-active")
        r_header.addWidget(r_title)
        r_header.addStretch()
        r_header.addWidget(self.lbl_ratio)
        ratio_box.addLayout(r_header)

        self.ratio_progress = QProgressBar()
        self.ratio_progress.setValue(80)
        ratio_box.addWidget(self.ratio_progress)
        preview_layout.addLayout(ratio_box)

        # Quick Actions
        btn_box = QHBoxLayout()
        self.btn_copy = QPushButton("📋 Kopírovat text")
        self.btn_copy.clicked.connect(self.copy_post_to_clipboard)
        btn_box.addWidget(self.btn_copy)
        preview_layout.addLayout(btn_box)

        right_layout.addWidget(preview_card)
        splitter.addWidget(right_widget)
        splitter.setStretchFactor(0, 3)
        splitter.setStretchFactor(1, 2)
        main_layout.addWidget(splitter)

        # Bottom Action Bar
        bottom_bar = QHBoxLayout()
        if self.post_data.get("id"):
            self.btn_delete = QPushButton("Smazat příspěvek")
            self.btn_delete.setProperty("class", "danger-btn")
            self.btn_delete.clicked.connect(self.delete_post)
            bottom_bar.addWidget(self.btn_delete)

        bottom_bar.addStretch()

        self.btn_cancel = QPushButton("Zrušit")
        self.btn_cancel.clicked.connect(self.reject)
        bottom_bar.addWidget(self.btn_cancel)

        self.btn_save = QPushButton("Uložit příspěvek")
        self.btn_save.setProperty("class", "primary-btn")
        self.btn_save.clicked.connect(self.save_post)
        bottom_bar.addWidget(self.btn_save)

        main_layout.addLayout(bottom_bar)

    def on_hook_selected(self, index: int):
        if index > 0:
            hook_text = self.combo_hook.currentText()
            if not self.txt_story.toPlainText().strip():
                self.txt_story.setPlainText(hook_text)

    def load_data(self):
        if not self.post_data:
            return
        self.input_title.setText(self.post_data.get("title", ""))
        self.combo_status.setCurrentText(self.post_data.get("status", "draft"))
        cat = self.post_data.get("category", "story")
        for i in range(self.combo_category.count()):
            if cat in self.combo_category.itemText(i):
                self.combo_category.setCurrentIndex(i)

        if self.post_data.get("target_date"):
            try:
                d = QDate.fromString(self.post_data["target_date"], "yyyy-MM-dd")
                if d.isValid():
                    self.input_date.setDate(d)
            except Exception:
                pass

        self.txt_story.setPlainText(self.post_data.get("pillar_story", ""))
        self.txt_emotion.setPlainText(self.post_data.get("pillar_emotion", ""))
        self.txt_insight.setPlainText(self.post_data.get("pillar_insight", ""))
        self.txt_visual.setText(self.post_data.get("pillar_visual", ""))
        self.txt_brand.setPlainText(self.post_data.get("pillar_brand", ""))
        self.combo_web_cta.setCurrentText(self.post_data.get("pillar_web", ""))
        
        # Load links if present
        links = self.post_data.get("links", [])
        if isinstance(links, str):
            try: links = json.loads(links)
            except Exception: links = []
        
        for fid in links:
            if fid in self.formula_ids:
                idx = self.formula_ids.index(fid)
                self.combo_formula.setCurrentIndex(idx)

    def update_live_preview(self):
        story = self.txt_story.toPlainText()
        emotion = self.txt_emotion.toPlainText()
        insight = self.txt_insight.toPlainText()
        brand = self.txt_brand.toPlainText()
        web = self.combo_web_cta.currentText()

        full_text = ContentPipeline.assemble_post(story, emotion, insight, brand, web)
        self.txt_assembled.setPlainText(full_text)
        self.lbl_char_count.setText(f"{len(full_text)} / 500 znaků")

        val_part = f"{story} {emotion} {insight}"
        brand_part = f"{brand} {web}"
        p_val, p_brand = ContentPipeline.calculate_balance_ratio(val_part, brand_part)
        self.lbl_ratio.setText(f"{p_val} % Hodnota / {p_brand} % Brand")
        self.ratio_progress.setValue(p_val)

    def generate_from_pillars(self):
        topic = self.input_title.text().strip() or "Autentický příběh z praxe"
        b_meta = AIContextEngine(self.storage).get_brand_metadata()
        prompt = ContentPipeline.generate_ai_creator_prompt(
            topic=topic,
            story_hook=self.txt_story.toPlainText().strip(),
            emotion_type="Kontrast / Nečekaná situace",
            insight_idea=self.txt_insight.toPlainText().strip(),
            visual_type=self.txt_visual.text().strip(),
            web_style=self.combo_web_cta.currentText(),
            brand_name=b_meta["name"],
            brand_url=b_meta["website"]
        )
        clipboard = QApplication.clipboard()
        clipboard.setText(prompt)
        QMessageBox.information(self, "AI Prompt vygenerován", "Vyladěný prompt byl zkopírován do schránky!\nVložte jej do Claude / ChatGPT a odpověď vložte zpět.")

    def copy_post_to_clipboard(self):
        text = self.txt_assembled.toPlainText()
        QApplication.clipboard().setText(text)
        QMessageBox.information(self, "Zkopírováno", "Finální text byl zkopírován do schránky.")

    def save_post(self):
        title = self.input_title.text().strip() or "Bez názvu"
        status = self.combo_status.currentText()
        cat_raw = self.combo_category.currentText().split()[0]
        t_date = self.input_date.date().toString("yyyy-MM-dd")

        curr_formula_idx = self.combo_formula.currentIndex()
        formula_id = self.formula_ids[curr_formula_idx] if curr_formula_idx < len(self.formula_ids) else "1_jedna_fotografie"

        links = [formula_id]
        if self.combo_hook.currentIndex() > 0:
            links.append(f"hook_{self.combo_hook.currentIndex()}")

        data = {
            "id": self.post_data.get("id"),
            "title": title,
            "status": status,
            "category": cat_raw,
            "target_date": t_date,
            "formula_id": formula_id,
            "pillar_story": self.txt_story.toPlainText().strip(),
            "pillar_emotion": self.txt_emotion.toPlainText().strip(),
            "pillar_insight": self.txt_insight.toPlainText().strip(),
            "pillar_visual": self.txt_visual.text().strip(),
            "pillar_brand": self.txt_brand.toPlainText().strip(),
            "pillar_web": self.combo_web_cta.currentText().strip(),
            "full_post_text": self.txt_assembled.toPlainText().strip(),
            "links": links
        }

        # Save to SQLite
        self.db.save_post(data)

        # Also save to Markdown file for transparency
        self.storage.save_post({
            "id": self.post_data.get("filename", "").replace(".md", "") if self.post_data.get("filename") else None,
            "title": title,
            "status": status,
            "category": cat_raw,
            "target_date": t_date,
            "formula_id": formula_id,
            "hook": self.txt_story.toPlainText().strip()[:100],
            "photo_description": self.txt_visual.text().strip(),
            "web_cta": self.combo_web_cta.currentText().strip(),
            "links": links,
            "story_body": self.txt_assembled.toPlainText().strip()
        })

        self.accept()

    def delete_post(self):
        post_id = self.post_data.get("id")
        if post_id:
            reply = QMessageBox.question(self, "Smazat", "Opravdu chcete tento příspěvek smazat?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if reply == QMessageBox.StandardButton.Yes:
                self.db.delete_post(post_id)
                self.accept()


# ==============================================================================
# TAB 1: KANBAN PLANNING BOARD
# ==============================================================================
class BoardTab(QWidget):
    post_updated = pyqtSignal()

    def __init__(self, db: Database, storage: StorageEngine, parent=None):
        super().__init__(parent)
        self.db = db
        self.storage = storage
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

        # Top Action Bar
        top_bar = QHBoxLayout()
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Hledat v příspěvcích...")
        self.search_input.setFixedWidth(260)
        self.search_input.textChanged.connect(self.refresh_board)
        top_bar.addWidget(self.search_input)

        self.filter_category = QComboBox()
        self.filter_category.addItems(["Všechny kategorie", "Story (70%)", "Know-how (20%)", "Brand (10%)"])
        self.filter_category.currentIndexChanged.connect(self.refresh_board)
        top_bar.addWidget(self.filter_category)

        top_bar.addStretch()

        self.btn_new_post = QPushButton("+ Nový příspěvek")
        self.btn_new_post.setProperty("class", "primary-btn")
        self.btn_new_post.clicked.connect(self.open_new_post_dialog)
        top_bar.addWidget(self.btn_new_post)

        layout.addLayout(top_bar)

        # Columns container
        self.columns_layout = QHBoxLayout()
        self.columns_layout.setSpacing(14)

        self.col_widgets = {}
        for status_key, label_text in [("backlog", "💡 Nápady (Backlog)"), ("draft", "✍️ Rozpracováno"), ("ready", "✨ Připraveno"), ("published", "🚀 Publikováno")]:
            col_frame = QFrame()
            col_frame.setProperty("class", "board-column")
            add_apple_shadow(col_frame, blur=12, y_offset=2, alpha=20)
            
            c_layout = QVBoxLayout(col_frame)
            c_layout.setContentsMargins(12, 12, 12, 12)
            c_layout.setSpacing(10)

            c_head = QHBoxLayout()
            c_title = QLabel(label_text)
            c_title.setProperty("class", "column-title")
            c_count = QLabel("0")
            c_count.setProperty("class", "pill-badge")
            c_head.addWidget(c_title)
            c_head.addStretch()
            c_head.addWidget(c_count)
            c_layout.addLayout(c_head)

            # Scroll Area for cards
            s_area = QScrollArea()
            s_area.setWidgetResizable(True)
            s_area.setFrameShape(QFrame.Shape.NoFrame)
            s_content = QWidget()
            s_cards = QVBoxLayout(s_content)
            s_cards.setContentsMargins(0, 0, 0, 0)
            s_cards.setSpacing(10)
            s_cards.addStretch()
            s_area.setWidget(s_content)

            c_layout.addWidget(s_area)
            self.columns_layout.addWidget(col_frame)
            self.col_widgets[status_key] = {"layout": s_cards, "count_label": c_count}

        layout.addLayout(self.columns_layout)

    def refresh_board(self):
        # Clear existing cards
        for col in self.col_widgets.values():
            l = col["layout"]
            while l.count() > 1:
                item = l.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()
            col["count_label"].setText("0")

        query = self.search_input.text().strip().lower()
        cat_filter = self.filter_category.currentIndex()

        posts = self.db.get_all_posts()
        counts = {"backlog": 0, "draft": 0, "ready": 0, "published": 0}

        for post in posts:
            status = post.get("status", "draft")
            if status not in self.col_widgets:
                status = "draft"

            # Filter
            title = post.get("title", "").lower()
            text = post.get("full_post_text", "").lower()
            if query and query not in title and query not in text:
                continue

            cat = post.get("category", "story")
            if cat_filter == 1 and cat != "story": continue
            if cat_filter == 2 and cat != "knowhow": continue
            if cat_filter == 3 and cat != "brand": continue

            card = self.create_post_card(post)
            self.col_widgets[status]["layout"].insertWidget(self.col_widgets[status]["layout"].count() - 1, card)
            counts[status] += 1

        for k, v in counts.items():
            self.col_widgets[k]["count_label"].setText(str(v))

    def create_post_card(self, post: Dict[str, Any]) -> QWidget:
        card = QFrame()
        card.setProperty("class", "post-card")
        card.setCursor(Qt.CursorShape.PointingHandCursor)
        add_apple_shadow(card, blur=8, y_offset=2, alpha=25)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        # Top row: title & date
        t_row = QHBoxLayout()
        lbl_title = QLabel(post.get("title", "Bez názvu"))
        lbl_title.setProperty("class", "card-title")
        lbl_title.setWordWrap(True)
        t_row.addWidget(lbl_title)
        layout.addLayout(t_row)

        # Hook / story preview
        hook_text = post.get("pillar_story") or post.get("full_post_text", "")
        if hook_text:
            lbl_hook = QLabel(hook_text[:90] + ("..." if len(hook_text) > 90 else ""))
            lbl_hook.setProperty("class", "card-hook")
            lbl_hook.setWordWrap(True)
            layout.addWidget(lbl_hook)

        # Tags & Info row
        info_row = QHBoxLayout()
        cat = post.get("category", "story")
        lbl_cat = QLabel(cat)
        lbl_cat.setProperty("class", "pill-badge")
        info_row.addWidget(lbl_cat)

        # Check links
        links = post.get("links", "[]")
        if isinstance(links, str):
            try: links = json.loads(links)
            except Exception: links = []
        if links:
            lbl_link = QLabel(f"🔗 {len(links)}")
            lbl_link.setProperty("class", "pill-badge-active")
            info_row.addWidget(lbl_link)

        info_row.addStretch()

        if post.get("target_date"):
            lbl_date = QLabel(post["target_date"])
            lbl_date.setProperty("class", "header-subtitle")
            info_row.addWidget(lbl_date)

        layout.addLayout(info_row)

        # Card Click & Context Menu
        card.mousePressEvent = lambda event: self.on_card_clicked(event, post)
        return card

    def on_card_clicked(self, event, post: Dict[str, Any]):
        if event.button() == Qt.MouseButton.LeftButton:
            self.open_edit_post_dialog(post)
        elif event.button() == Qt.MouseButton.RightButton:
            self.show_card_context_menu(event.globalPosition().toPoint(), post)

    def show_card_context_menu(self, pos, post: Dict[str, Any]):
        menu = QMenu(self)
        p_id = post["id"]
        curr_status = post.get("status", "draft")

        for s_key, s_label in [("backlog", "💡 Přesunout do Nápadů"), ("draft", "✍️ Přesunout do Rozpracováno"), ("ready", "✨ Přesunout do Připraveno"), ("published", "🚀 Označit jako Publikováno")]:
            if s_key != curr_status:
                action = menu.addAction(s_label)
                action.triggered.connect(lambda checked, sid=p_id, st=s_key: self.move_post(sid, st))

        menu.addSeparator()
        action_copy = menu.addAction("📋 Kopírovat text postu")
        action_copy.triggered.connect(lambda: QApplication.clipboard().setText(post.get("full_post_text", "")))

        action_del = menu.addAction("🗑️ Smazat příspěvek")
        action_del.triggered.connect(lambda: self.delete_post(p_id))

        menu.exec(pos)

    def move_post(self, post_id: int, new_status: str):
        self.db.update_post_status(post_id, new_status)
        self.refresh_board()
        self.post_updated.emit()

    def delete_post(self, post_id: int):
        self.db.delete_post(post_id)
        self.refresh_board()
        self.post_updated.emit()

    def open_new_post_dialog(self):
        dlg = PostEditorDialog(self, db=self.db, storage=self.storage)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            self.refresh_board()
            self.post_updated.emit()

    def open_edit_post_dialog(self, post: Dict[str, Any]):
        dlg = PostEditorDialog(self, post_data=post, db=self.db, storage=self.storage)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            self.refresh_board()
            self.post_updated.emit()


# ==============================================================================
# TAB 2: BRAND BRAIN MARKDOWN EDITOR
# ==============================================================================
class BrandBrainTab(QWidget):
    brand_saved = pyqtSignal()

    def __init__(self, storage: StorageEngine, parent=None):
        super().__init__(parent)
        self.storage = storage
        self.init_ui()
        self.load_brand_files()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 24)
        layout.setSpacing(16)

        # Header
        h_box = QHBoxLayout()
        title_box = QVBoxLayout()
        lbl_title = QLabel("🧠 Brand Brain & Tón komunikace")
        lbl_title.setProperty("class", "header-title")
        lbl_desc = QLabel("Základní filozofie, hlas značky a funnel pravidla. Vše uloženo transparentně v .md souborech.")
        lbl_desc.setProperty("class", "header-subtitle")
        title_box.addWidget(lbl_title)
        title_box.addWidget(lbl_desc)
        h_box.addLayout(title_box)
        h_box.addStretch()

        self.btn_save = QPushButton("💾 Uložit změny do .md")
        self.btn_save.setProperty("class", "primary-btn")
        self.btn_save.clicked.connect(self.save_current_brand_file)
        h_box.addWidget(self.btn_save)

        layout.addLayout(h_box)

        # Splitter: Left file list, Right Markdown editor
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.setChildrenCollapsible(False)

        # File list
        left_panel = QFrame()
        left_panel.setProperty("class", "apple-card")
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(12, 12, 12, 12)
        left_layout.setSpacing(8)

        lbl_files = QLabel("Sekce Brand Brain:")
        lbl_files.setProperty("class", "column-title")
        left_layout.addWidget(lbl_files)

        self.file_list = QListWidget()
        self.file_list.currentRowChanged.connect(self.on_file_selected)
        left_layout.addWidget(self.file_list)

        splitter.addWidget(left_panel)

        # Right Editor Panel
        right_panel = QFrame()
        right_panel.setProperty("class", "apple-card")
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(16, 16, 16, 16)
        right_layout.setSpacing(12)

        self.lbl_editing_file = QLabel("Upravit soubor")
        self.lbl_editing_file.setProperty("class", "card-title")
        right_layout.addWidget(self.lbl_editing_file)

        self.txt_markdown = QTextEdit()
        self.txt_markdown.setPlaceholderText("Obsah markdown souboru...")
        right_layout.addWidget(self.txt_markdown)

        splitter.addWidget(right_panel)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 3)
        layout.addWidget(splitter)

    def load_brand_files(self):
        self.file_list.clear()
        self.brand_files = self.storage.get_brand_knowledge()
        for stem in sorted(self.brand_files.keys()):
            item = QListWidgetItem(f"📄 {stem}.md")
            item.setData(Qt.ItemDataRole.UserRole, stem)
            self.file_list.addItem(item)
        if self.file_list.count() > 0:
            self.file_list.setCurrentRow(0)

    def on_file_selected(self, row: int):
        if row < 0: return
        item = self.file_list.item(row)
        stem = item.data(Qt.ItemDataRole.UserRole)
        data = self.brand_files.get(stem, {})
        
        file_path = self.storage.brand_dir / f"{stem}.md"
        if file_path.exists():
            content = file_path.read_text(encoding="utf-8")
        else:
            content = StorageEngine.dump_markdown_with_frontmatter(data.get("meta", {}), data.get("content", ""))

        self.lbl_editing_file.setText(f"Editace: data/brand/{stem}.md")
        self.txt_markdown.setPlainText(content)

    def save_current_brand_file(self):
        row = self.file_list.currentRow()
        if row < 0: return
        stem = self.file_list.item(row).data(Qt.ItemDataRole.UserRole)
        content = self.txt_markdown.toPlainText()
        
        file_path = self.storage.brand_dir / f"{stem}.md"
        file_path.write_text(content, encoding="utf-8")
        
        self.brand_files = self.storage.get_brand_knowledge()
        QMessageBox.information(self, "Uloženo", f"Soubor data/brand/{stem}.md byl úspěšně uložen.")
        self.brand_saved.emit()


# ==============================================================================
# TAB 3: FORMULAS CATALOG
# ==============================================================================
class FormulasTab(QWidget):
    def __init__(self, storage: StorageEngine, parent=None):
        super().__init__(parent)
        self.storage = storage
        self.init_ui()
        self.load_formulas()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 24)
        layout.setSpacing(16)

        # Header
        h_box = QHBoxLayout()
        t_box = QVBoxLayout()
        t_title = QLabel("📐 6 Obsahových Formulí")
        t_title.setProperty("class", "header-title")
        t_desc = QLabel("Ověřené struktury příspěvků pro poutavý storytelling a budování autority.")
        t_desc.setProperty("class", "header-subtitle")
        t_box.addWidget(t_title)
        t_box.addWidget(t_desc)
        h_box.addLayout(t_box)
        h_box.addStretch()
        layout.addLayout(h_box)

        # Splitter: List on left, Full Formula Details on right
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.setChildrenCollapsible(False)

        left_card = QFrame()
        left_card.setProperty("class", "apple-card")
        left_layout = QVBoxLayout(left_card)
        left_layout.setContentsMargins(12, 12, 12, 12)

        self.list_formulas = QListWidget()
        self.list_formulas.currentRowChanged.connect(self.on_formula_selected)
        left_layout.addWidget(self.list_formulas)
        splitter.addWidget(left_card)

        # Details
        right_card = QFrame()
        right_card.setProperty("class", "apple-card")
        right_layout = QVBoxLayout(right_card)
        right_layout.setContentsMargins(20, 20, 20, 20)
        right_layout.setSpacing(12)

        self.lbl_f_title = QLabel("Vyberte formuli")
        self.lbl_f_title.setProperty("class", "header-title")
        right_layout.addWidget(self.lbl_f_title)

        self.lbl_f_subtitle = QLabel("")
        self.lbl_f_subtitle.setProperty("class", "header-subtitle")
        right_layout.addWidget(self.lbl_f_subtitle)

        self.txt_f_body = QTextEdit()
        self.txt_f_body.setReadOnly(True)
        right_layout.addWidget(self.txt_f_body)

        splitter.addWidget(right_card)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 2)
        layout.addWidget(splitter)

    def load_formulas(self):
        self.list_formulas.clear()
        self.formulas = self.storage.list_formulas()
        for f in self.formulas:
            num = f.get("number", "")
            name = f.get("name", "")
            item = QListWidgetItem(f"Formule {num}: {name}")
            self.list_formulas.addItem(item)
        if self.list_formulas.count() > 0:
            self.list_formulas.setCurrentRow(0)

    def on_formula_selected(self, row: int):
        if row < 0 or row >= len(self.formulas): return
        f = self.formulas[row]
        self.lbl_f_title.setText(f"{f.get('number', '')}. {f.get('name', '')}")
        self.lbl_f_subtitle.setText(f.get("subtitle", ""))

        doc = [f.get("content", "")]
        if f.get("structure"):
            doc.append("\n### Doporučená struktura:")
            for s in f.get("structure", []):
                doc.append(f"- {s}")
        if f.get("hook_examples"):
            doc.append("\n### Příklady úvodních hooků:")
            for h in f.get("hook_examples", []):
                doc.append(f"- {h}")

        self.txt_f_body.setPlainText("\n".join(doc))


# ==============================================================================
# TAB 4: HOOK VAULT
# ==============================================================================
class HookVaultTab(QWidget):
    create_post_from_hook = pyqtSignal(str)

    def __init__(self, storage: StorageEngine, parent=None):
        super().__init__(parent)
        self.storage = storage
        self.init_ui()
        self.load_hooks()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 24)
        layout.setSpacing(16)

        # Header
        h_box = QHBoxLayout()
        t_box = QVBoxLayout()
        t_title = QLabel("🪝 Trezor Úvodních Vět (Hook Vault)")
        t_title.setProperty("class", "header-title")
        t_desc = QLabel("Ověřené úvodní řádky bez marketingových klišé a binárních kontrastů.")
        t_desc.setProperty("class", "header-subtitle")
        t_box.addWidget(t_title)
        t_box.addWidget(t_desc)
        h_box.addLayout(t_box)
        h_box.addStretch()

        self.search_hooks = QLineEdit()
        self.search_hooks.setPlaceholderText("🔍 Hledat v hoocích...")
        self.search_hooks.setFixedWidth(240)
        self.search_hooks.textChanged.connect(self.filter_hooks)
        h_box.addWidget(self.search_hooks)

        layout.addLayout(h_box)

        # Hooks List
        list_card = QFrame()
        list_card.setProperty("class", "apple-card")
        l_layout = QVBoxLayout(list_card)
        l_layout.setContentsMargins(12, 12, 12, 12)

        self.hooks_list = QListWidget()
        self.hooks_list.itemDoubleClicked.connect(self.on_hook_double_clicked)
        l_layout.addWidget(self.hooks_list)

        # Actions
        btn_bar = QHBoxLayout()
        self.btn_copy_hook = QPushButton("📋 Kopírovat vybraný Hook")
        self.btn_copy_hook.clicked.connect(self.copy_selected_hook)
        btn_bar.addWidget(self.btn_copy_hook)

        self.btn_use_hook = QPushButton("✍️ Vytvořit z tohoto Hooku post")
        self.btn_use_hook.setProperty("class", "primary-btn")
        self.btn_use_hook.clicked.connect(self.use_selected_hook)
        btn_bar.addWidget(self.btn_use_hook)

        l_layout.addLayout(btn_bar)
        layout.addWidget(list_card)

    def load_hooks(self):
        vault = self.storage.get_hooks_vault()
        content = vault.get("content", "")
        self.all_hooks = []
        for line in content.split("\n"):
            line = line.strip()
            if re.match(r'^\d+\.\s*', line):
                clean = re.sub(r'^\d+\.\s*', '', line).strip()
                self.all_hooks.append(clean)
        self.filter_hooks()

    def filter_hooks(self):
        self.hooks_list.clear()
        query = self.search_hooks.text().strip().lower()
        for h in self.all_hooks:
            if not query or query in h.lower():
                item = QListWidgetItem(f"🪝 {h}")
                item.setData(Qt.ItemDataRole.UserRole, h)
                self.hooks_list.addItem(item)

    def copy_selected_hook(self):
        item = self.hooks_list.currentItem()
        if item:
            text = item.data(Qt.ItemDataRole.UserRole)
            QApplication.clipboard().setText(text)
            QMessageBox.information(self, "Zkopírováno", "Hook byl zkopírován do schránky.")

    def on_hook_double_clicked(self, item):
        self.use_selected_hook()

    def use_selected_hook(self):
        item = self.hooks_list.currentItem()
        if item:
            text = item.data(Qt.ItemDataRole.UserRole)
            self.create_post_from_hook.emit(text)


# ==============================================================================
# TAB 5: INTERCONNECTIONS MATRIX
# ==============================================================================
class ConnectionsTab(QWidget):
    def __init__(self, db: Database, storage: StorageEngine, parent=None):
        super().__init__(parent)
        self.db = db
        self.storage = storage
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 24)
        layout.setSpacing(16)

        # Header
        title_box = QVBoxLayout()
        lbl_title = QLabel("🔗 Matice Propojení & Vztahů")
        lbl_title.setProperty("class", "header-title")
        lbl_desc = QLabel("Přehled vazeb mezi příspěvky, použitými formulemi a hooky.")
        lbl_desc.setProperty("class", "header-subtitle")
        title_box.addWidget(lbl_title)
        title_box.addWidget(lbl_desc)
        layout.addLayout(title_box)

        # Connections Card
        card = QFrame()
        card.setProperty("class", "apple-card")
        c_layout = QVBoxLayout(card)
        c_layout.setContentsMargins(16, 16, 16, 16)
        c_layout.setSpacing(12)

        self.list_conn = QListWidget()
        c_layout.addWidget(self.list_conn)

        layout.addWidget(card)

    def refresh_connections(self):
        self.list_conn.clear()
        conns = self.storage.get_interconnections()
        for c in conns:
            p_title = c.get("title", "Bez názvu")
            f_name = c.get("formula_name", "Bez formule")
            links_count = len(c.get("links", []))
            status = c.get("status", "draft")
            
            line = f"📄 {p_title}  →  📐 {f_name}  [🔗 {links_count} vazeb] ({status})"
            self.list_conn.addItem(QListWidgetItem(line))


# ==============================================================================
# TAB 6: AI PROMPT STUDIO
# ==============================================================================
class AIStudioTab(QWidget):
    def __init__(self, storage: StorageEngine, parent=None):
        super().__init__(parent)
        self.storage = storage
        self.ai_engine = AIContextEngine(storage)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 24)
        layout.setSpacing(16)

        # Header
        h_box = QHBoxLayout()
        t_box = QVBoxLayout()
        t_title = QLabel("⚡ 1-Click AI Context Studio")
        t_title.setProperty("class", "header-title")
        t_desc = QLabel("Generování kompletního kontextu pro Claude, ChatGPT a Gemini bez AI slopu.")
        t_desc.setProperty("class", "header-subtitle")
        t_box.addWidget(t_title)
        t_box.addWidget(t_desc)
        h_box.addLayout(t_box)
        h_box.addStretch()
        layout.addLayout(h_box)

        # Action Buttons Row
        btn_bar = QHBoxLayout()
        btn_bar.setSpacing(10)

        self.btn_master = QPushButton("🧠 Master System Prompt")
        self.btn_master.setProperty("class", "primary-btn")
        self.btn_master.clicked.connect(self.generate_master_prompt)
        btn_bar.addWidget(self.btn_master)

        self.btn_bundle = QPushButton("📦 Exportovat celý Context Bundle (.md)")
        self.btn_bundle.clicked.connect(self.generate_context_bundle)
        btn_bar.addWidget(self.btn_bundle)

        self.btn_plan = QPushButton("📅 30denní obsahový plán")
        self.btn_plan.clicked.connect(self.generate_30day_prompt)
        btn_bar.addWidget(self.btn_plan)

        btn_bar.addStretch()
        layout.addLayout(btn_bar)

        # Prompt Output Panel
        output_card = QFrame()
        output_card.setProperty("class", "apple-card")
        o_layout = QVBoxLayout(output_card)
        o_layout.setContentsMargins(16, 16, 16, 16)
        o_layout.setSpacing(12)

        o_head = QHBoxLayout()
        self.lbl_output_title = QLabel("Vygenerovaný prompt / kontext")
        self.lbl_output_title.setProperty("class", "card-title")
        o_head.addWidget(self.lbl_output_title)
        o_head.addStretch()

        self.lbl_stats = QLabel("0 slov / 0 znaků")
        self.lbl_stats.setProperty("class", "header-subtitle")
        o_head.addWidget(self.lbl_stats)

        self.btn_copy_all = QPushButton("📋 Zkopírovat vše")
        self.btn_copy_all.clicked.connect(self.copy_output)
        o_head.addWidget(self.btn_copy_all)

        o_layout.addLayout(o_head)

        self.txt_output = QTextEdit()
        self.txt_output.setPlaceholderText("Zvolte výše akci pro sestavení kontextu...")
        self.txt_output.textChanged.connect(self.update_stats)
        o_layout.addWidget(self.txt_output)

        layout.addWidget(output_card)

    def generate_master_prompt(self):
        prompt = self.ai_engine.generate_master_system_prompt()
        self.lbl_output_title.setText("Master Brand System Prompt (pro Claude / GPT)")
        self.txt_output.setPlainText(prompt)

    def generate_context_bundle(self):
        bundle = self.ai_engine.export_context_bundle_markdown()
        self.lbl_output_title.setText("Kompletní Brand OS Context Bundle (.md)")
        self.txt_output.setPlainText(bundle)

    def generate_30day_prompt(self):
        prompt = self.ai_engine.generate_30day_plan_prompt()
        self.lbl_output_title.setText("Prompt pro sestavení 30denního plánu")
        self.txt_output.setPlainText(prompt)

    def update_stats(self):
        text = self.txt_output.toPlainText()
        words = len(text.split())
        chars = len(text)
        self.lbl_stats.setText(f"{words} slov / {chars} znaků")

    def copy_output(self):
        text = self.txt_output.toPlainText()
        if text:
            QApplication.clipboard().setText(text)
            QMessageBox.information(self, "Zkopírováno", "Prompt byl zkopírován do schránky.")


# ==============================================================================
# MAIN WINDOW: APPLE-STYLE CONTENT OS SHELL
# ==============================================================================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.storage = StorageEngine()
        self.is_dark_theme = self.db.get_setting("theme", "dark") == "dark"

        b_meta = AIContextEngine(self.storage).get_brand_metadata()
        self.setWindowTitle(f"SocialPlanner — {b_meta['name']}")
        self.resize(1300, 850)
        self.setMinimumSize(1000, 650)

        self.init_ui()
        self.apply_theme()

        # Keyboard shortcuts
        QAction("New Post", self, shortcut=QKeySequence("Ctrl+N"), triggered=self.board_tab.open_new_post_dialog)
        QAction("Toggle Theme", self, shortcut=QKeySequence("Ctrl+T"), triggered=self.toggle_theme)

    def init_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- LEFT SIDEBAR ---
        self.sidebar = QFrame()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setFixedWidth(240)
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(16, 20, 16, 16)
        sidebar_layout.setSpacing(8)

        # App Brand Header
        brand_box = QHBoxLayout()
        self.brand_icon = QLabel("⚡")
        self.brand_icon.setStyleSheet("font-size: 20px;")
        brand_box.addWidget(self.brand_icon)

        brand_info = QVBoxLayout()
        brand_info.setSpacing(1)
        self.lbl_app_name = QLabel("SocialPlanner")
        self.lbl_app_name.setStyleSheet("font-weight: 700; font-size: 15px;")
        self.lbl_brand_name = QLabel(AIContextEngine(self.storage).get_brand_metadata()["name"])
        self.lbl_brand_name.setStyleSheet("font-size: 11px; color: #8E8F96;")
        brand_info.addWidget(self.lbl_app_name)
        brand_info.addWidget(self.lbl_brand_name)
        brand_box.addLayout(brand_info)
        brand_box.addStretch()

        sidebar_layout.addLayout(brand_box)
        sidebar_layout.addSpacing(16)

        # Navigation Buttons
        self.nav_buttons = []
        nav_items = [
            ("📋  Planning Board", 0),
            ("🧠  Brand Brain", 1),
            ("📐  Formule obsahu", 2),
            ("🪝  Hook Vault", 3),
            ("🔗  Matice vazeb", 4),
            ("⚡  AI Studio", 5)
        ]

        for label, idx in nav_items:
            btn = QPushButton(label)
            btn.setProperty("class", "nav-btn")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked, i=idx: self.switch_tab(i))
            sidebar_layout.addWidget(btn)
            self.nav_buttons.append(btn)

        sidebar_layout.addStretch()

        # Theme & Status Toggle at bottom of sidebar
        self.btn_theme = QPushButton("🌙 Tmavý režim" if self.is_dark_theme else "☀️ Světlý režim")
        self.btn_theme.clicked.connect(self.toggle_theme)
        sidebar_layout.addWidget(self.btn_theme)

        main_layout.addWidget(self.sidebar)

        # --- RIGHT CONTENT STACK ---
        self.content_stack = QStackedWidget()
        
        # Tabs instantiation
        self.board_tab = BoardTab(self.db, self.storage)
        self.brand_tab = BrandBrainTab(self.storage)
        self.formulas_tab = FormulasTab(self.storage)
        self.hooks_tab = HookVaultTab(self.storage)
        self.conn_tab = ConnectionsTab(self.db, self.storage)
        self.studio_tab = AIStudioTab(self.storage)

        # Interconnection signals
        self.hooks_tab.create_post_from_hook.connect(self.on_create_post_from_hook)
        self.brand_tab.brand_saved.connect(self.on_brand_saved)
        self.board_tab.post_updated.connect(self.conn_tab.refresh_connections)

        self.content_stack.addWidget(self.board_tab)
        self.content_stack.addWidget(self.brand_tab)
        self.content_stack.addWidget(self.formulas_tab)
        self.content_stack.addWidget(self.hooks_tab)
        self.content_stack.addWidget(self.conn_tab)
        self.content_stack.addWidget(self.studio_tab)

        main_layout.addWidget(self.content_stack)
        self.switch_tab(0)

    def switch_tab(self, index: int):
        self.content_stack.setCurrentIndex(index)
        for i, btn in enumerate(self.nav_buttons):
            btn.setProperty("active", "true" if i == index else "false")
            btn.style().unpolish(btn)
            btn.style().polish(btn)

        if index == 0:
            self.board_tab.refresh_board()
        elif index == 4:
            self.conn_tab.refresh_connections()

    def on_create_post_from_hook(self, hook_text: str):
        self.switch_tab(0)
        dlg = PostEditorDialog(self, post_data={"pillar_story": hook_text, "title": hook_text[:40]}, db=self.db, storage=self.storage)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            self.board_tab.refresh_board()
            self.conn_tab.refresh_connections()

    def on_brand_saved(self):
        b_meta = AIContextEngine(self.storage).get_brand_metadata()
        self.lbl_brand_name.setText(b_meta["name"])
        self.setWindowTitle(f"SocialPlanner — {b_meta['name']}")

    def toggle_theme(self):
        self.is_dark_theme = not self.is_dark_theme
        self.db.set_setting("theme", "dark" if self.is_dark_theme else "light")
        self.apply_theme()
        self.btn_theme.setText("🌙 Tmavý režim" if self.is_dark_theme else "☀️ Světlý režim")

    def apply_theme(self):
        theme_qss = DARK_THEME if self.is_dark_theme else LIGHT_THEME
        self.setStyleSheet(theme_qss)


def launch_gui():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    launch_gui()
