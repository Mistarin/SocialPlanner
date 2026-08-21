#!/usr/bin/env python3
"""
SocialPlanner — Martin Vision (`martinvision.cz`)
Local Content Planning Board & 6-Pillar Creator Flow Engine.
"""
import sys
from pathlib import Path

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from app_gui import launch_gui

if __name__ == "__main__":
    launch_gui()
