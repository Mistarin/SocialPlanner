"""
Markdown & YAML storage engine for SocialPlanner.
Handles structured file persistence in transparent .md format with interconnection support.
"""
import os
import re
import yaml
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime

class StorageEngine:
    def __init__(self, data_dir: Optional[str] = None):
        if data_dir is None:
            base_dir = Path(__file__).resolve().parent.parent
            self.data_dir = base_dir / "data"
        else:
            self.data_dir = Path(data_dir)
        
        self.brand_dir = self.data_dir / "brand"
        self.formulas_dir = self.data_dir / "formulas"
        self.hooks_dir = self.data_dir / "hooks"
        self.posts_dir = self.data_dir / "posts"
        
        self.ensure_directories()

    def ensure_directories(self):
        """Ensure all required data directories exist."""
        for d in [self.brand_dir, self.formulas_dir, self.hooks_dir, self.posts_dir]:
            d.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def parse_markdown_with_frontmatter(content: str) -> tuple[Dict[str, Any], str]:
        """Parses a markdown string containing YAML frontmatter."""
        pattern = r"^---\s*\n(.*?)\n---\s*\n(.*)$"
        match = re.match(pattern, content, re.DOTALL)
        if match:
            yaml_content, markdown_body = match.groups()
            try:
                metadata = yaml.safe_load(yaml_content) or {}
            except Exception:
                metadata = {}
            return metadata, markdown_body.strip()
        else:
            return {}, content.strip()

    @staticmethod
    def dump_markdown_with_frontmatter(metadata: Dict[str, Any], body: str) -> str:
        """Serializes metadata into YAML frontmatter and appends markdown body."""
        yaml_str = yaml.dump(metadata, sort_keys=False, allow_unicode=True).strip()
        return f"---\n{yaml_str}\n---\n\n{body}\n"

    # ================= Posts CRUD =================

    def list_posts(self) -> List[Dict[str, Any]]:
        """Returns all posts sorted by target_date or updated_at."""
        posts = []
        for file_path in self.posts_dir.glob("*.md"):
            try:
                content = file_path.read_text(encoding="utf-8")
                meta, body = self.parse_markdown_with_frontmatter(content)
                meta["id"] = meta.get("id", file_path.stem)
                meta["filename"] = file_path.name
                meta["story_body"] = body
                if "links" not in meta or not isinstance(meta["links"], list):
                    meta["links"] = []
                posts.append(meta)
            except Exception as e:
                print(f"Error reading post file {file_path}: {e}")
        
        # Sort by updated_at or target_date descending
        posts.sort(key=lambda p: p.get("updated_at", p.get("created_at", "")), reverse=True)
        return posts

    def get_post(self, post_id: str) -> Optional[Dict[str, Any]]:
        """Retrieves a single post by id."""
        for file_path in self.posts_dir.glob("*.md"):
            if file_path.stem == post_id:
                content = file_path.read_text(encoding="utf-8")
                meta, body = self.parse_markdown_with_frontmatter(content)
                meta["id"] = post_id
                meta["filename"] = file_path.name
                meta["story_body"] = body
                if "links" not in meta or not isinstance(meta["links"], list):
                    meta["links"] = []
                return meta
        return None

    def save_post(self, post_data: Dict[str, Any]) -> Dict[str, Any]:
        """Creates or updates a post markdown file."""
        post_id = post_data.get("id")
        now = datetime.now().isoformat()
        
        if not post_id:
            title_slug = re.sub(r'[^a-zA-Z0-9]+', '-', post_data.get("title", "post").lower()).strip('-')
            date_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            post_id = f"{date_str}_{title_slug[:30]}"
            post_data["id"] = post_id
            post_data["created_at"] = now

        post_data["updated_at"] = now
        
        body = post_data.pop("story_body", "")
        # Remove volatile fields from YAML frontmatter
        meta_to_save = {k: v for k, v in post_data.items() if k not in ["filename"]}
        
        file_path = self.posts_dir / f"{post_id}.md"
        content = self.dump_markdown_with_frontmatter(meta_to_save, body)
        file_path.write_text(content, encoding="utf-8")
        
        meta_to_save["story_body"] = body
        meta_to_save["filename"] = file_path.name
        return meta_to_save

    def delete_post(self, post_id: str) -> bool:
        """Deletes a post markdown file."""
        file_path = self.posts_dir / f"{post_id}.md"
        if file_path.exists():
            file_path.unlink()
            return True
        return False

    # ================= Formulas CRUD =================

    def list_formulas(self) -> List[Dict[str, Any]]:
        """Returns all core storytelling formulas."""
        formulas = []
        for file_path in sorted(self.formulas_dir.glob("*.md")):
            try:
                content = file_path.read_text(encoding="utf-8")
                meta, body = self.parse_markdown_with_frontmatter(content)
                meta["id"] = meta.get("id", file_path.stem)
                meta["content"] = body
                formulas.append(meta)
            except Exception as e:
                print(f"Error reading formula {file_path}: {e}")
        
        formulas.sort(key=lambda f: f.get("number", 99))
        return formulas

    def get_formula(self, formula_id: str) -> Optional[Dict[str, Any]]:
        for f in self.list_formulas():
            if f.get("id") == formula_id or str(f.get("number")) == str(formula_id):
                return f
        return None

    def save_formula(self, formula_data: Dict[str, Any]) -> bool:
        """Creates or updates a formula markdown file."""
        formula_id = formula_data.get("id")
        if not formula_id:
            num = formula_data.get("number", len(self.list_formulas()) + 1)
            name_slug = re.sub(r'[^a-zA-Z0-9]+', '_', formula_data.get("name", "formula").lower()).strip('_')
            formula_id = f"{num}_{name_slug}"
            formula_data["id"] = formula_id

        body = formula_data.pop("content", "")
        meta = {k: v for k, v in formula_data.items() if k not in ["content"]}
        file_path = self.formulas_dir / f"{formula_id}.md"
        content = self.dump_markdown_with_frontmatter(meta, body)
        file_path.write_text(content, encoding="utf-8")
        return True

    # ================= Brand Knowledge =================

    def get_brand_knowledge(self) -> Dict[str, Any]:
        """Returns all brand files loaded as structured knowledge."""
        brand_data = {}
        for file_path in self.brand_dir.glob("*.md"):
            try:
                content = file_path.read_text(encoding="utf-8")
                meta, body = self.parse_markdown_with_frontmatter(content)
                brand_data[file_path.stem] = {
                    "meta": meta,
                    "content": body,
                    "filename": file_path.name
                }
            except Exception as e:
                print(f"Error reading brand file {file_path}: {e}")
        return brand_data

    def save_brand_file(self, file_stem: str, metadata: Dict[str, Any], body: str) -> bool:
        """Saves a brand knowledge markdown file."""
        file_path = self.brand_dir / f"{file_stem}.md"
        content = self.dump_markdown_with_frontmatter(metadata, body)
        file_path.write_text(content, encoding="utf-8")
        return True

    # ================= Hooks Swipe File =================

    def get_hooks_vault(self) -> Dict[str, Any]:
        """Returns the hook swipe file."""
        hook_file = self.hooks_dir / "hooks_vault.md"
        if hook_file.exists():
            content = hook_file.read_text(encoding="utf-8")
            meta, body = self.parse_markdown_with_frontmatter(content)
            return {"meta": meta, "content": body}
        return {"meta": {}, "content": ""}

    def save_hooks_vault(self, meta: Dict[str, Any], body: str) -> bool:
        hook_file = self.hooks_dir / "hooks_vault.md"
        content = self.dump_markdown_with_frontmatter(meta, body)
        hook_file.write_text(content, encoding="utf-8")
        return True

    # ================= Interconnections =================

    def get_interconnections(self) -> List[Dict[str, Any]]:
        """
        Builds a map of all relations between posts, formulas, and hooks.
        """
        posts = self.list_posts()
        formulas = {f["id"]: f.get("name", f["id"]) for f in self.list_formulas()}
        connections = []

        for p in posts:
            post_id = p.get("id", "")
            title = p.get("title", "Bez názvu")
            formula_id = p.get("formula_id", "")
            links = p.get("links", [])
            category = p.get("category", "")
            status = p.get("status", "")

            connections.append({
                "post_id": post_id,
                "title": title,
                "status": status,
                "category": category,
                "formula_id": formula_id,
                "formula_name": formulas.get(formula_id, formula_id),
                "links": links,
                "tags": p.get("tags", [])
            })
        return connections

