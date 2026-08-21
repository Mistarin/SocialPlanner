"""
SQLite Database Engine for SocialPlanner.
Completely local, file-backed, zero-server architecture.
"""
import sqlite3
import json
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "planner.db"

class Database:
    def __init__(self, db_path: Optional[Path] = None):
        self.db_path = db_path or DB_PATH
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.init_schema()
        self.seed_defaults()

    def get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def init_schema(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Posts table (6-Pillar Content Creator Flow)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'draft', -- 'backlog', 'draft', 'ready', 'published'
                category TEXT NOT NULL DEFAULT 'story', -- 'story', 'knowhow', 'brand'
                target_date TEXT,
                
                -- The 6 Core Pillars of Martin Vision Content Flow
                pillar_story TEXT NOT NULL DEFAULT '',       -- 1. PŘÍBĚH (Hook & Context)
                pillar_emotion TEXT NOT NULL DEFAULT '',     -- 2. EMOCE / KONFLIKT (Problem/Surprise)
                pillar_insight TEXT NOT NULL DEFAULT '',     -- 3. MYŠLENKA (Core takeaway/value)
                pillar_visual TEXT NOT NULL DEFAULT '',      -- 4. FOTOGRAFIE / DŮKAZ (Visual proof)
                pillar_brand TEXT NOT NULL DEFAULT '',       -- 5. MARTIN VISION (Brand connection)
                pillar_web TEXT NOT NULL DEFAULT '',         -- 6. PŘECHOD NA WEB (Subtle CTA)
                
                full_post_text TEXT NOT NULL DEFAULT '',     -- Assembled final post
                notes TEXT NOT NULL DEFAULT '',
                tags TEXT NOT NULL DEFAULT '[]',             -- JSON array of tags
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            """)

            # Hooks swipe file
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS hooks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                emotion_type TEXT NOT NULL,
                hook_text TEXT NOT NULL
            );
            """)

            # Brand parameters & settings
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            """)
            conn.commit()

    def seed_defaults(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM posts")
            count = cursor.fetchone()[0]
            
            if count == 0:
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                starter_posts = [
                    (
                        "Paměť vs. technická dokonalost",
                        "ready",
                        "story",
                        "2026-08-25",
                        "Včera jsem se díval na jednu ze svých starších fotek a uvědomil si něco zvláštního.",
                        "Technicky je dnes spousta mých fotek lepších – lepší skla, čistší úpravy. Ale ty staré mají něco, co technicky dokonalá fotka nemá: skutečnou paměť a syrovou emoci.",
                        "Fotografie nemá být jen hezká na obrazovce. Její hodnota je v tom, co člověku vrátí za deset let.",
                        "Černobílý zrnitý portrét ve večerním světle, mírně neostrý v pozadí.",
                        "Přesně na tom stavím Martin Vision. Nechci dělat sterilní obrázky, ale záznam skutečných momentů.",
                        "Některé z nich najdeš tady: martinvision.cz",
                        """Včera jsem se díval na jednu ze svých starších fotek a uvědomil si něco zvláštního.

Technicky je dnes spousta mých fotek lepších – lepší skla, čistší úpravy. Ale ty staré mají něco, co technicky dokonalá fotka nemá: skutečnou paměť a syrovou emoci.

Fotografie nemá být jen hezká na obrazovce. Její hodnota je v tom, co člověku vrátí za deset let.

Přesně na tom stavím Martin Vision. Nechci dělat sterilní obrázky, ale záznam skutečných momentů.

Některé z nich najdeš tady: martinvision.cz""",
                        "Ověřený formát, publikovat v úterý večer.",
                        "[\"filozofie\", \"paměť\", \"threads\"]",
                        now, now
                    ),
                    (
                        "Když klient řekne, že se nerad fotí",
                        "draft",
                        "story",
                        "2026-08-27",
                        "„Já se strašně nerad fotím. Na každé fotce vypadám divně.“",
                        "Byla první věta, kterou mi řekl při příchodu. Prvních 20 minut jsme foťák vůbec nevytáhli. Jen jsme si sedli na kafe a mluvili o tom, proč má ze svícení a pózování křeč.",
                        "Fotogeničnost není vrozený talent. Je to jen otázka toho, jestli se před objektivem cítíte bezpečně a můžete být sami sebou.",
                        "Přirozený, neformální portrét s upřímným smíchem z kavárny.",
                        "Proto ve své práci nikdy nenutím lidi pózovat podle šablon.",
                        "Pokud hledáte focení bez stresu: martinvision.cz",
                        """„Já se strašně nerad fotím. Na každé fotce vypadám divně.“

Byla první věta, kterou mi řekl při příchodu. Prvních 20 minut jsme foťák vůbec nevytáhli. Jen jsme si sedli na kafe a mluvili o tom, proč má ze svícení a pózování křeč.

Fotogeničnost není vrozený talent. Je to jen otázka toho, jestli se před objektivem cítíte bezpečně a můžete být sami sebou.

Proto ve své práci v Martin Vision nikdy nenutím lidi pózovat podle šablon.

Pokud hledáte focení bez stresu: martinvision.cz""",
                        "Vhodné pro přechod na portrétní zakázky.",
                        "[\"portréty\", \"psychologie\"]",
                        now, now
                    ),
                    (
                        "Romantika na sítích vs. realita v terénu",
                        "backlog",
                        "story",
                        None,
                        "Na Instagramu romantika jako z filmu. Realita? 6 °C, vítr a promočené boty.",
                        "Klientka stála zabalená v péřovce s termoskou s čajem a fotili jsme vždy v 15vteřinových intervalech, když ustal déšť.",
                        "Ty nejlepší momenty často nevznikají v dokonalém komfortu, ale při společném smíchu nad absurditou počasí.",
                        "Pár na vyhlídce v dešti pod dekou + fotka zákulisí s termoskou.",
                        "Autenticita pro mě vždycky bude víc než aranžované ateliérové teplo.",
                        "Příběhy z focení: martinvision.cz",
                        """Na Instagramu romantika jako z filmu. Realita? 6 °C, vítr a promočené boty.

Klientka stála zabalená v péřovce s termoskou s čajem a fotili jsme vždy v 15vteřinových intervalech, když ustal déšť.

Ty nejlepší momenty často nevznikají v dokonalém komfortu, ale při společném smíchu nad absurditou počasí.

Autenticita pro mě v Martin Vision vždycky bude víc než aranžované ateliérové teplo.

Příběhy z focení: martinvision.cz""",
                        "Skvělý kontrast do backstage série.",
                        "[\"backstage\", \"realita\"]",
                        now, now
                    )
                ]

                cursor.executemany("""
                INSERT INTO posts (
                    title, status, category, target_date,
                    pillar_story, pillar_emotion, pillar_insight,
                    pillar_visual, pillar_brand, pillar_web,
                    full_post_text, notes, tags, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """, starter_posts)
                conn.commit()

    # ================= POSTS CRUD =================

    def get_all_posts(self, status_filter: Optional[str] = None) -> List[Dict[str, Any]]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            if status_filter:
                cursor.execute("SELECT * FROM posts WHERE status = ? ORDER BY target_date ASC, id DESC", (status_filter,))
            else:
                cursor.execute("SELECT * FROM posts ORDER BY target_date ASC, id DESC")
            rows = cursor.fetchall()
            return [dict(r) for r in rows]

    def get_post_by_id(self, post_id: int) -> Optional[Dict[str, Any]]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def save_post(self, data: Dict[str, Any]) -> int:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self.get_connection() as conn:
            cursor = conn.cursor()
            post_id = data.get("id")

            # Assemble full text if not present
            full_text = data.get("full_post_text", "")
            if not full_text:
                parts = []
                if data.get("pillar_story"): parts.append(data["pillar_story"].strip())
                if data.get("pillar_emotion"): parts.append(data["pillar_emotion"].strip())
                if data.get("pillar_insight"): parts.append(data["pillar_insight"].strip())
                if data.get("pillar_brand"): parts.append(data["pillar_brand"].strip())
                if data.get("pillar_web"): parts.append(data["pillar_web"].strip())
                full_text = "\n\n".join(parts)

            tags = data.get("tags", "[]")
            if isinstance(tags, list):
                tags = json.dumps(tags)

            if post_id:
                cursor.execute("""
                UPDATE posts SET
                    title = ?, status = ?, category = ?, target_date = ?,
                    pillar_story = ?, pillar_emotion = ?, pillar_insight = ?,
                    pillar_visual = ?, pillar_brand = ?, pillar_web = ?,
                    full_post_text = ?, notes = ?, tags = ?, updated_at = ?
                WHERE id = ?;
                """, (
                    data.get("title", "Bez názvu"),
                    data.get("status", "draft"),
                    data.get("category", "story"),
                    data.get("target_date") or None,
                    data.get("pillar_story", ""),
                    data.get("pillar_emotion", ""),
                    data.get("pillar_insight", ""),
                    data.get("pillar_visual", ""),
                    data.get("pillar_brand", ""),
                    data.get("pillar_web", ""),
                    full_text,
                    data.get("notes", ""),
                    tags,
                    now,
                    post_id
                ))
                conn.commit()
                return int(post_id)
            else:
                cursor.execute("""
                INSERT INTO posts (
                    title, status, category, target_date,
                    pillar_story, pillar_emotion, pillar_insight,
                    pillar_visual, pillar_brand, pillar_web,
                    full_post_text, notes, tags, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """, (
                    data.get("title", "Nový příspěvek"),
                    data.get("status", "draft"),
                    data.get("category", "story"),
                    data.get("target_date") or None,
                    data.get("pillar_story", ""),
                    data.get("pillar_emotion", ""),
                    data.get("pillar_insight", ""),
                    data.get("pillar_visual", ""),
                    data.get("pillar_brand", ""),
                    data.get("pillar_web", ""),
                    full_text,
                    data.get("notes", ""),
                    tags,
                    now, now
                ))
                conn.commit()
                return cursor.lastrowid

    def update_post_status(self, post_id: int, new_status: str):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE posts SET status = ?, updated_at = ? WHERE id = ?", (new_status, now, post_id))
            conn.commit()

    def delete_post(self, post_id: int) -> bool:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM posts WHERE id = ?", (post_id,))
            conn.commit()
            return cursor.rowcount > 0

    # ================= HOOKS =================

    def get_hooks(self) -> List[Dict[str, Any]]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM hooks ORDER BY category, id")
            return [dict(r) for r in cursor.fetchall()]
