"""
Martin Vision 6-Pillar Content Creator Pipeline.
PŘÍBĚH → EMOCE/KONFLIKT → MYŠLENKA → FOTOGRAFIE/DŮKAZ → MARTIN VISION → PŘECHOD NA WEB
"""
from typing import Dict, Any, List, Tuple

# Pre-defined types of emotions & conflict
EMOTION_TYPES = [
    "Problém (překážka při focení)",
    "Překvapení (nečekaný zvrat)",
    "Chyba (upřímné přiznání)",
    "Dilema (rozhodování fotografa)",
    "Kontrast (očekávání vs. realita)",
    "Nostalgie (čas a vzpomínky)",
    "Nečekaný výsledek (náhoda)",
    "Osobní zkušenost (zákulisí)"
]

# Visual proof types
VISUAL_PROOF_TYPES = [
    "Výsledná fotografie",
    "Před / Po (RAW vs Finál)",
    "Zákulisí (Backstage realita)",
    "Lokace & Světlo",
    "Nepovedený pokus",
    "Série fotografií",
    "Detail / Momentka"
]

# Web transition styles
WEB_TRANSITION_STYLES = [
    "Některé z nich najdeš tady: martinvision.cz",
    "Více mojí práce a příběhů najdeš na martinvision.cz",
    "Pokud hledáte podobný přístup: martinvision.cz",
    "Bez odkazu (čistý dosah & engagement)"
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
        Assembles the final Threads post text following the 6-pillar formula.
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
        and Martin Vision branding (brand + web CTA).
        Goal is 80% value / 20% brand.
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
        web_style: str
    ) -> str:
        """
        Generates a targeted AI prompt to generate or refine a post adhering strictly
        to the 6-pillar system and the 80/20 rule.
        """
        return f"""# MARTIN VISION (martinvision.cz) — THREADS POST GENERATOR

Vygeneruj autentický příspěvek pro Threads přesně podle 6-pilířového systému Martin Vision.

### 6 PILÍŘŮ STRUKTURY:
1. **PŘÍBĚH (Hook):** Začni konkrétním příběhem / situací (ŽÁDNÁ reklama ani popis služeb na začátku).
2. **EMOCE / KONFLIKT:** Zahrň emoci: {emotion_type or 'Překvapení / Kontrast'}.
3. **MYŠLENKA (Insight):** Hlubší postřeh, který z příběhu vyplývá (čistá hodnota pro čtenáře).
4. **FOTOGRAFIE / DŮKAZ:** Typ vizuálu: {visual_type or 'Výsledná fotografie'}.
5. **MARTIN VISION:** Nenásilné propojení s vizí značky (žádné 'kupte si focení', ale 'přesně proto stavím Martin Vision na...').
6. **PŘECHOD NA WEB:** {web_style or 'Některé z nich najdeš tady: martinvision.cz'}.

### PARAMETRY ZADÁNÍ:
- **Téma:** {topic or 'Autentická momentka vs. aranžovaná póza'}
- **Základ příběhu / Hook:** {story_hook or 'Navrhni silný příběh ze zákulisí focení.'}
- **Hlavní myšlenka:** {insight_idea or 'Fotografie má vrátit vzpomínku, ne jen být hezká.'}

### ZLATÉ PRAVIDLO (80/20):
80 % příspěvku musí být zajímavých a poutavých samo o sobě. Pouze 20 % smí tvořit napojení na Martin Vision.

Výstup naformátuj přímo jako hotový Threads post v krátkých odstavcích (1–2 věty).
"""
