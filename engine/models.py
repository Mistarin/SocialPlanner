"""
Data models and structure definitions for SocialPlanner.
"""
from dataclasses import dataclass, field, asdict
from typing import List, Optional, Dict, Any
from datetime import datetime

@dataclass
class Post:
    id: str
    title: str
    formula_id: str
    category: str # "story_70", "knowhow_20", "promo_10"
    status: str   # "draft", "planned", "ready", "published"
    target_date: Optional[str] = None
    hook: str = ""
    story_body: str = ""
    photo_description: str = ""
    web_cta: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

@dataclass
class Formula:
    id: str
    number: int
    name: str
    subtitle: str
    description: str
    structure: List[str]
    hook_examples: List[str]
    best_for: str
    sample_post: str
    cta_style: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

@dataclass
class BrandPillar:
    id: str
    title: str
    category: str
    content: str
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
