"""
Data models and structure definitions for SocialPlanner.
Modular, markdown-driven, multi-pillar creator architecture.
"""
from dataclasses import dataclass, field, asdict
from typing import List, Optional, Dict, Any
from datetime import datetime

@dataclass
class Post:
    id: str
    title: str
    formula_id: str = "1_jedna_fotografie"
    category: str = "story_70" # "story_70", "knowhow_20", "promo_10"
    status: str = "draft"      # "backlog", "draft", "ready", "published"
    target_date: Optional[str] = None
    hook: str = ""
    story_body: str = ""
    photo_description: str = ""
    web_cta: str = ""
    tags: List[str] = field(default_factory=list)
    links: List[str] = field(default_factory=list) # Interconnected post IDs, hook IDs, formula IDs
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
class BrandProfile:
    name: str
    website: str
    core_message: str
    identity: str
    voice_rules: str
    funnel: str
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

