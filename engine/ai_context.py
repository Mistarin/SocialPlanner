"""
AI Context & Prompt Generation Engine for SocialPlanner.
Converts Brand Brain, Formulas, and Content Rules into high-converting, human-toned AI prompts.
"""
from typing import Dict, Any, List, Optional
from engine.storage import StorageEngine

class AIContextEngine:
    def __init__(self, storage: StorageEngine):
        self.storage = storage

    def generate_master_system_prompt(self) -> str:
        """Generates the master brand identity system prompt for LLMs."""
        brand = self.storage.get_brand_knowledge()
        formulas = self.storage.list_formulas()
        hooks = self.storage.get_hooks_vault()
        
        identity_content = brand.get("identity", {}).get("content", "")
        voice_content = brand.get("voice_rules", {}).get("content", "")
        funnel_content = brand.get("funnel", {}).get("content", "")

        formulas_summary = []
        for f in formulas:
            num = f.get("number", "")
            name = f.get("name", "")
            desc = f.get("description", "")
            formulas_summary.append(f"{num}. **{name}**: {desc}")
        formulas_text = "\n".join(formulas_summary)

        prompt = f"""# ROLE & IDENTITY: MARTIN VISION (martinvision.cz) THREADS CONTENT STRATEGIST & STORYTELLER

Jsi elitní tvůrce obsahu a editor pro osobní značku **Martin Vision** (web: `martinvision.cz`).
Tvým úkolem je psát autentické, lidské a poutavé příspěvky pro sociální síť **Threads**, které budují komunitu a přirozený zájem o fotografii.

---

## 1. ZÁKLADNÍ FILOZOFIE MARTIN VISION
{identity_content}

---

## 2. HLAVNÍ STRATEGIE & PRAVIDLA OBSAHU
{voice_content}

---

## 3. FUNNEL & PŘECHOD NA WEB (martinvision.cz)
{funnel_content}

---

## 4. 6 OBSAHOVÝCH FORMULÍ PRO THREADS
{formulas_text}

---

## 5. ZLATÉ PRAVIDLO (SELF-TEST FILTR)
Před odesláním jakéhokoliv textu si VŽDY polož otázku:
> *„Kdybych z tohoto příspěvku odstranil fotografii a název Martin Vision, zůstal by to pořád silný, zajímavý a hodnotný příběh pro čtenáře?“*
Pokud ne, text přepiš. Nesmí to být prvoplánová reklama.

---

## 6. STYL, TÓN A ZÁKAZ AI SLOPU
- Piš v první osobě (jsem fotograf, dívám se, vnímám).
- Plynulý lidský rytmus: odstavce o 2–3 větách. ZÁKAZ „broetry“ formátování (prázdný řádek za každou jednou větou).
- ŽÁDNÉ binární kontrasty („Není to X, je to Y“ / „Otázka není X, ale Y“). Vyjadřuj myšlenku přímo.
- ŽÁDNÉ fake-profound kickers (rádoby-hluboká moudra na závěr typu „Fotogeničnost není dar...“). Konči na konkrétním faktu nebo výzvě k diskuzi.
- ŽÁDNÁ dramatická jednoslovná fragmentace na samostatném řádku („Paměť.“).
- Žádné marketingové klišé ani spamování emoji.

---

## 7. ČESKÁ TYPOGRAFIE (STRIKTNÍ PRAVIDLA)
- Používej VÝHRADNĚ české uvozovky: `„uvozovka dole a nahoře“`. ZÁKAZ rovných uvozovek `"` v textu příspěvku.
- Používej pomlčku s mezerami (` – `), nikdy ne samotný spojovník (` - `).
- Čísla a procenta: `70 %` (s mezerou u podstatného jména).
- Nezlomitelné mezery za jednopísmennými předložkami (v, k, s, z, o, u).
"""
        return prompt.strip()

    def generate_single_post_prompt(self, formula_id: str, topic: str, photo_desc: str, extra_notes: str = "") -> str:
        """Generates a prompt to craft a single Threads story post."""
        formula = self.storage.get_formula(formula_id)
        formula_name = formula.get("name", "Příběh") if formula else "Příběh"
        formula_desc = formula.get("description", "") if formula else ""
        formula_struct = "\n".join([f"- {s}" for s in formula.get("structure", [])]) if formula else ""
        formula_cta = formula.get("cta_style", "") if formula else ""
        formula_sample = formula.get("sample_post", "") if formula else ""

        prompt = f"""{self.generate_master_system_prompt()}

---

### KONKRÉTNÍ ZADÁNÍ PRO NOVÝ THREADS POST:

- **Zvolená Formule:** {formula_name}
- **Popis formule:** {formula_desc}
- **Doporučená struktura:**
{formula_struct}
- **Doporučený styl CTA / zakončení:** {formula_cta}

**Téma / myšlenka postu:**
{topic if topic else "Navrhni silné autentické téma odpovídající filozofii značky."}

**Popis fotografie / kontext focení:**
{photo_desc if photo_desc else "Standardní portrétní nebo reportážní fotka zachycující autentický lidský moment."}

{f"**Doplňující poznámky:**\n{extra_notes}" if extra_notes else ""}

---

### CO MÁŠ VYGENEROVAT:
1. **Hook (1. věta):** 3 různé varianty přirozeného úvodního řádku (bez clickbaitových klišé a bez binárních kontrastů).
2. **Finální text postu:** Kompletní příspěvek pro Threads (přirozené odstavce po 2–3 větách, česká typografie, nenásilný přechod na martinvision.cz).
3. **Popis fotky do přílohy:** Co přesně má být na doprovodné fotografii.
4. **První komentář pod post (pro podporu konverzace):** Věcná otázka do diskuze pro sledující.
"""
        return prompt.strip()

    def generate_30day_plan_prompt(self, focus_area: str = "Podzimní / Celoroční storytelling & budování značky") -> str:
        """Generates a prompt for crafting a 30-day balanced content plan."""
        return f"""{self.generate_master_system_prompt()}

---

### ZADÁNÍ: VYTVOŘIT 30DENNÍ STRATEGICKÝ OBSAHOVÝ PLÁN PRO THREADS

- **Hlavní cíl:** {focus_area}
- **Poměr obsahu (striktně dodržet):**
  - 70 % (21 postů) – Příběhy, backstage, názory, filozofie paměti, emoce
  - 20 % (6 postů) – Odborné know-how fotografa, postřehy o světle, kompozici, technice bez poučování
  - 10 % (3 posty) – Přímější představení služeb Martin Vision a pozvánka na web

- **Využij všech 6 formulí:**
  1. Jedna fotografie, jeden příběh
  2. Co na fotografii nikdo nevidí
  3. Fotografické chyby
  4. Fotografie a realita
  5. Příběh člověka (portréty, uvolnění)
  6. Proč jsem tuhle fotku vůbec udělal?

### VÝSTUPNÍ FORMÁT:
Vytvoř přehlednou tabulku nebo strukturovaný seznam den po dni (Den 1 až 30), kde pro každý den uvedeš:
1. **Den & Kategorie (70 % / 20 % / 10 %)**
2. **Číslo formule**
3. **Hook (Úvodní věta postu)**
4. **Hlavní myšlenka / zápletka příběhu**
5. **Typ fotografie**
6. **Zakončení / Funnel prvek (přechod na web nebo otázka do diskuze)**
"""

    def generate_hook_vault_prompt(self, photo_type: str = "Portrétní / Lifestylová fotografie") -> str:
        """Generates a prompt for brainstorming viral hooks."""
        return f"""{self.generate_master_system_prompt()}

---

### ZADÁNÍ: VYGENEROVAT 20 AUTENTICKÝCH ÚVODNÍCH VĚT PRO THREADS (MARTIN VISION)

- **Oblast focení:** {photo_type}
- **Styl:** Zvědavost, otevřená upřímnost, moment překvapení, paměť okamžiku.
- Žádná clickbait klišé, žádné binární kontrasty („Není to X, je to Y“) ani rádoby-hluboké poučky.
- Striktní česká typografie (`„...“`, ` – `).

Rozděl hooky do těchto kategorií:
1. Okolnosti a reálné podmínky focení („Na fotce to vypadá jako klidné odpoledne, ale za foťákem...“)
2. Zákulisí a příprava („Tahle fotografie trvala 40 minut a málem vůbec nevznikla...“)
3. Paměť a čas („Za dvacet let nebude nikoho zajímat, kolik megapixelů...“)
4. Lidský příběh a uvolnění před kamerou („„Já se strašně nerad fotím,“ řekl mi Tomáš hned ve dveřích...“)
"""

