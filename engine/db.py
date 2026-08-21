"""
SQLite Database Engine for SocialPlanner.
Completely local, file-backed, zero-server architecture with interconnection support.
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
        self.migrate_schema()
        self.seed_defaults()

    def get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def init_schema(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Posts table (6-Pillar Creator Flow)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'draft', -- 'backlog', 'draft', 'ready', 'published'
                category TEXT NOT NULL DEFAULT 'story', -- 'story', 'knowhow', 'brand'
                target_date TEXT,
                
                -- The 6 Core Pillars of Content Creator Flow
                pillar_story TEXT NOT NULL DEFAULT '',       -- 1. PŘÍBĚH (Hook & Context)
                pillar_emotion TEXT NOT NULL DEFAULT '',     -- 2. EMOCE / KONFLIKT (Problem/Surprise)
                pillar_insight TEXT NOT NULL DEFAULT '',     -- 3. MYŠLENKA (Core takeaway/value)
                pillar_visual TEXT NOT NULL DEFAULT '',      -- 4. FOTOGRAFIE / DŮKAZ (Visual proof)
                pillar_brand TEXT NOT NULL DEFAULT '',       -- 5. BRAND (Brand connection)
                pillar_web TEXT NOT NULL DEFAULT '',         -- 6. PŘECHOD NA WEB (Subtle CTA)
                
                full_post_text TEXT NOT NULL DEFAULT '',     -- Assembled final post
                notes TEXT NOT NULL DEFAULT '',
                tags TEXT NOT NULL DEFAULT '[]',             -- JSON array of tags
                links TEXT NOT NULL DEFAULT '[]',            -- JSON array of linked post/hook/formula IDs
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

            # Settings
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            """)
            conn.commit()

    def migrate_schema(self):
        """Ensures all columns exist in case of upgrading an existing database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA table_info(posts)")
            columns = [row["name"] for row in cursor.fetchall()]
            if "links" not in columns:
                cursor.execute("ALTER TABLE posts ADD COLUMN links TEXT NOT NULL DEFAULT '[]'")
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
                        "Paměť a technická dokonalost",
                        "ready",
                        "story",
                        "2026-08-25",
                        "Včera jsem procházel archiv fotek z roku 2018 a všiml si zajímavého rozdílu.",
                        "Dnes mám ostřejší objektivy i čistší barvy, ale ty staré snímky v sobě drží přesnou atmosféru onoho večera.",
                        "Fotografie má fungovat jako paměť – vrátit člověku za deset let autentický pocit z daného dne.",
                        "Černobílý zrnitý portrét ve večerním protisvětle.",
                        "Přesně z toho vycházím při své každodenní tvorbě.",
                        "Vybrané série a příběhy najdete na webu.",
                        """Včera jsem procházel archiv fotek z roku 2018 a všiml si zajímavého rozdílu. Dnes mám ostřejší objektivy, čistší barvy i více zkušeností, ale tyhle staré snímky v sobě drží přesnou náladu onoho večera.

Fotografie má fungovat jako paměť – vrátit člověku za deset let autentický pocit z daného dne. Přesně z toho vycházím při své tvorbě.

Vybrané série a příběhy najdete na webu.""",
                        "Publikovat v úterý večer.",
                        "[\"filozofie\", \"paměť\"]",
                        "[\"6_proc_jsem_fotku_udelal\"]",
                        now, now
                    ),
                    (
                        "Když klient řekne, že se nerad fotí",
                        "draft",
                        "story",
                        "2026-08-27",
                        "„Já se nerad fotím, na každé fotce vypadám křečovitě,“ řekl mi David hned ve dveřích.",
                        "Prvních dvacet minut jsme fotoaparát vůbec nevytáhli. Jen jsme si sedli na kávu a mluvili o jeho projektech.",
                        "Přirozený portrét vzniká ve chvíli, kdy člověk nemusí nic předstírat a opadne stres z pózování.",
                        "Uvolněný portrét s přirozeným smíchem z kavárny.",
                        "Proto ve své práci nikdy nenutím lidi do strnulých katalogových pozic.",
                        "Pokud hledáte focení bez stresu, podívejte se na web.",
                        """„Já se nerad fotím, na každé fotce vypadám křečovitě,“ řekl mi David hned ve dveřích kavárny.

Místo pózování jsme si dali kávu a půl hodiny mluvili o jeho projektech. Fotoaparát jsem vzal do ruky až ve chvíli, kdy se rozhovor rozběhl a přestali jsme řešit samotné focení.

Když dostal hotové snímky, napsal mi: „Tohle je první fotka, na které se poznávám.“ Přirozený portrét totiž vzniká ve chvíli, kdy člověk nemusí nic předstírat.

Pokud hledáte focení bez křečovitých póz, podívejte se na web.""",
                        "Vhodné pro představení portrétního přístupu.",
                        "[\"portréty\", \"psychologie\"]",
                        "[\"5_pribeh_cloveka\"]",
                        now, now
                    ),
                    (
                        "Romantika na sítích a realita v terénu",
                        "backlog",
                        "story",
                        None,
                        "Na fotce vypadají jako ve filmovém objetí, ale za objektivem bylo 6 °C, vítr a bláto.",
                        "Klientka stála zabalená v péřové bundě s termoskou s čajem a fotili jsme vždy v krátkých intervalech, když ustal déšť.",
                        "Společný smích nad absurditou situace dostal do tváří uvolněnost, která by v teplém ateliéru nevznikla.",
                        "Pár na vyhlídce v dešti pod dekou + backstage záběr s termoskou.",
                        "Autentická nálada je pro mě víc než sterilní aranžmá.",
                        "Další reportáže z terénu najdete na webu.",
                        """Na fotce vypadají jako ve filmovém objetí, ale za objektivem bylo 6 °C, foukal vítr a všude kolem bylo bláto.

Mezi jednotlivými sériemi jsme pili čaj z termosky, čistili boty a čekali, až na chvíli přejde přeháňka. Právě tenhle společný smích nad celou situací jim do tváří dostal výraz, který by v teplém ateliéru nevznikl.

Další příběhy z terénu najdete na webu.""",
                        "Ukázka terénní práce a zákulisí.",
                        "[\"backstage\", \"realita\"]",
                        "[\"4_foto_vs_realita\"]",
                        now, now
                    )
                ]

                cursor.executemany("""
                INSERT INTO posts (
                    title, status, category, target_date,
                    pillar_story, pillar_emotion, pillar_insight,
                    pillar_visual, pillar_brand, pillar_web,
                    full_post_text, notes, tags, links, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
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

            links = data.get("links", "[]")
            if isinstance(links, list):
                links = json.dumps(links)

            if post_id:
                cursor.execute("""
                UPDATE posts SET
                    title = ?, status = ?, category = ?, target_date = ?,
                    pillar_story = ?, pillar_emotion = ?, pillar_insight = ?,
                    pillar_visual = ?, pillar_brand = ?, pillar_web = ?,
                    full_post_text = ?, notes = ?, tags = ?, links = ?, updated_at = ?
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
                    links,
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
                    full_post_text, notes, tags, links, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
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
                    links,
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

    # ================= SETTINGS & PREFERENCES =================

    def get_setting(self, key: str, default: str = "") -> str:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT value FROM settings WHERE key = ?", (key,))
            row = cursor.fetchone()
            return row["value"] if row else default

    def set_setting(self, key: str, value: str):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (key, value))
            conn.commit()

    # ================= HOOKS =================

    def get_hooks(self) -> List[Dict[str, Any]]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM hooks ORDER BY category, id")
            return [dict(r) for r in cursor.fetchall()]

