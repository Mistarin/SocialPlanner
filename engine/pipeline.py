"""
6-Pillar Content Creator Pipeline Engine.
PŘÍBĚH → EMOCE/KONFLIKT → MYŠLENKA → DŮKAZ → BRAND → PŘECHOD NA WEB
"""
from typing import Dict, Any, List, Tuple, Optional

# Pre-defined types of emotions & conflict
EMOTION_TYPES = [
    "Problém (překážka při tvorbě)",
    "Překvapení (nečekaný zvrat)",
    "Chyba (upřímné přiznání)",
    "Dilema (rozhodování tvůrce)",
    "Kontrast (očekávání vs. realita)",
    "Nostalgie (čas a vzpomínky)",
    "Nečekaný výsledek (náhoda)",
    "Osobní zkušenost (zákulisí)"
]

# Visual proof types
VISUAL_PROOF_TYPES = [
    "Výsledná ukázka / snímek",
    "Před / Po (Proces vs Finál)",
    "Zákulisí (Backstage realita)",
    "Prostředí & Kontext",
    "Nepovedený pokus",
    "Série ukázek",
    "Detail / Momentka"
]

# Web transition styles
WEB_TRANSITION_STYLES = [
    "Některé z nich najdete na webu",
    "Více k mému přístupu a tvorbě najdete na webu",
    "Pokud hledáte podobný přístup, podívejte se na web",
    "Bez odkazu (čistý dosah & diskuze v komentářích)"
]

class ContentPipeline:
    @staticmethod
    def assemble_post(
        story: str,
        emotion: str,
        insight: str,
        brand: str,
        web_cta: str
    ) -> str:
        """
        Assembles the final post text following the 6-pillar formula.
        """
        sections = []
        if story.strip():
            sections.append(story.strip())
        if emotion.strip():
            sections.append(emotion.strip())
        if insight.strip():
            sections.append(insight.strip())
        if brand.strip():
            sections.append(brand.strip())
        if web_cta.strip() and "Bez odkazu" not in web_cta:
            sections.append(web_cta.strip())

        return "\n\n".join(sections)

    @staticmethod
    def calculate_balance_ratio(story_part: str, brand_part: str) -> Tuple[int, int]:
        """
        Calculates the ratio between genuine value (story + emotion + insight)
        and brand/web CTA. Goal is 80% story value / 20% brand connection.
        """
        len_story = len(story_part.strip())
        len_brand = len(brand_part.strip())
        total = len_story + len_brand
        if total == 0:
            return 80, 20

        pct_story = int(round((len_story / total) * 100))
        pct_brand = 100 - pct_story
        return pct_story, pct_brand

    @staticmethod
    def generate_ai_creator_prompt(
        topic: str,
        story_hook: str,
        emotion_type: str,
        insight_idea: str,
        visual_type: str,
        web_style: str,
        brand_name: str = "Tvoje Značka",
        brand_url: str = ""
    ) -> str:
        """
        Generates a targeted AI prompt adhering strictly to the 6-pillar system,
        the 80/20 rule, and anti-slop guidelines.
        """
        web_ref = brand_url if brand_url else "web"
        return f"""# {brand_name.upper()} — THREADS POST GENERATOR

Vygeneruj autentický příspěvek pro Threads přesně podle 6-pilířového systému značky {brand_name}.

### 6 PILÍŘŮ STRUKTURY:
1. **PŘÍBĚH (Hook):** Začni konkrétním příběhem / situací (ŽÁDNÁ reklama ani prodejní nabídka na začátku).
2. **EMOCE / KONFLIKT:** Zahrň emoci: {emotion_type or 'Překvapení / Kontrast'}.
3. **MYŠLENKA (Insight):** Hlubší postřeh, který z příběhu vyplývá (hodnota a vhled pro čtenáře).
4. **FOTOGRAFIE / DŮKAZ:** Vizuální kontext: {visual_type or 'Výsledná fotografie / ukázka'}.
5. **PROPOJENÍ SE ZNAČKOU:** Přirozené spojení s vizí a hodnotami {brand_name}.
6. **PŘECHOD NA WEB:** {web_style or f'Odkaz na {web_ref} nebo otázka do diskuze'}.

### PARAMETRY ZADÁNÍ:
- **Téma:** {topic or 'Autentická momentka vs. aranžovaná scéna'}
- **Základ příběhu / Hook:** {story_hook or 'Navrhni silný příběh ze zákulisí.'}
- **Hlavní myšlenka:** {insight_idea or 'Pravdivost a paměť okamžiku přetrvá déle než dokonalé pózy.'}

### ZLATÉ PRAVIDLO (80/20 & ANTI-SLOP):
- 80 % příspěvku musí být zajímavých samo o sobě (příběh, vhled). Pouze 20 % smí tvořit napojení na {brand_name}.
- Žádné binární kontrasty („Není to X, je to Y“), žádné generální poučky na konci, žádné „broetry“ řádkování (1 věta = 1 odstavec).
- Česká typografie: uvozovky dole a nahoře (`„...“`), pomlčky s mezerou (` – `).
"""

