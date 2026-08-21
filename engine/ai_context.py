"""
AI Context & Prompt Generation Engine for SocialPlanner.
Converts dynamic Brand Brain, Formulas, and Content Rules into high-converting, human-toned AI prompts.
"""
from typing import Dict, Any, List, Optional
import json
from engine.storage import StorageEngine

class AIContextEngine:
    def __init__(self, storage: StorageEngine):
        self.storage = storage

    def get_brand_metadata(self) -> Dict[str, str]:
        """Extracts brand name, website and core message dynamically from Brand Brain."""
        brand = self.storage.get_brand_knowledge()
        identity_meta = brand.get("identity", {}).get("meta", {})
        brand_name = identity_meta.get("brand") or identity_meta.get("title") or "Osobní Značka"
        website = identity_meta.get("website") or "mojeznacka.cz"
        core_message = identity_meta.get("core_message") or "Příběh a autenticita před sterilní reklamou."
        return {
            "name": brand_name,
            "website": website,
            "core_message": core_message
        }

    def generate_master_system_prompt(self) -> str:
        """Generates the master brand identity system prompt for LLMs."""
        brand = self.storage.get_brand_knowledge()
        formulas = self.storage.list_formulas()
        b_meta = self.get_brand_metadata()
        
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

        prompt = f"""# ROLE & IDENTITY: {b_meta['name'].upper()} ({b_meta['website']}) CONTENT STRATEGIST & STORYTELLER

Jsi elitní tvůrce obsahu, editor a stratég pro značku **{b_meta['name']}** (web: `{b_meta['website']}`).
Tvým úkolem je psát autentické, lidské a poutavé příspěvky pro sociální sítě (zejména **Threads**), které budují respektovanou komunitu a přirozený zájem o tvorbu a služby.

---

## 1. ZÁKLADNÍ FILOZOFIE A IDENTITA ZNAČKY
{identity_content}

---

## 2. HLAVNÍ STRATEGIE & PRAVIDLA OBSAHU
{voice_content}

---

## 3. FUNNEL & PŘECHOD NA WEB ({b_meta['website']})
{funnel_content}

---

## 4. OBSAHOVÉ FORMULE PRO STORYTELLING
{formulas_text}

---

## 5. ZLATÉ PRAVIDLO (SELF-TEST FILTR)
Před odesláním jakéhokoliv textu si VŽDY polož otázku:
> *„Kdybych z tohoto příspěvku odstranil název {b_meta['name']} a odkaz, zůstal by to pořád silný, zajímavý a hodnotný příběh pro čtenáře?“*
Pokud ne, text přepiš. Nesmí to být prvoplánová reklama.

---

## 6. STYL, TÓN A ZÁKAZ AI SLOPU
- Piš v první osobě tvůrce (dívám se, vnímám, pracuji).
- Plynulý lidský rytmus: odstavce o 2–3 větách. ZÁKAZ „broetry“ formátování (prázdný řádek za každou jednou větou).
- ŽÁDNÉ binární kontrasty („Není to X, je to Y“ / „Otázka není X, ale Y“). Vyjadřuj myšlenku přímo.
- ŽÁDNÉ fake-profound kickers (rádoby-hluboká moudra na závěr typu „Fotogeničnost není dar...“). Konči na konkrétním faktu nebo výzvě k diskuzi.
- ŽÁDNÁ dramatická jednoslovná fragmentace na samostatném řádku.
- Žádné marketingové klišé ani spamování emoji.

---

## 7. ČESKÁ TYPOGRAFIE (STRIKTNÍ PRAVIDLA)
- Používej VÝHRADNĚ české uvozovky: `„uvozovka dole a nahoře“`. ZÁKAZ rovných uvozovek `"` v textu příspěvku.
- Používej pomlčku s mezerami (` – `), nikdy ne samotný spojovník (` - `).
- Čísla a procenta: `70 %`, `20 %`, `10 %` (s mezerou u podstatného jména).
- Nezlomitelné mezery za jednopísmennými předložkami (v, k, s, z, o, u).
"""
        return prompt.strip()

    def generate_single_post_prompt(self, formula_id: str, topic: str, photo_desc: str, extra_notes: str = "") -> str:
        """Generates a prompt to craft a single story post."""
        b_meta = self.get_brand_metadata()
        formula = self.storage.get_formula(formula_id)
        formula_name = formula.get("name", "Příběh") if formula else "Příběh"
        formula_desc = formula.get("description", "") if formula else ""
        formula_struct = "\n".join([f"- {s}" for s in formula.get("structure", [])]) if formula else ""
        formula_cta = formula.get("cta_style", "") if formula else ""

        prompt = f"""{self.generate_master_system_prompt()}

---

### KONKRÉTNÍ ZADÁNÍ PRO NOVÝ PŘÍSPĚVEK:

- **Zvolená Formule:** {formula_name}
- **Popis formule:** {formula_desc}
- **Doporučená struktura:**
{formula_struct}
- **Doporučený styl CTA / zakončení:** {formula_cta}

**Téma / myšlenka postu:**
{topic if topic else f"Navrhni silné autentické téma odpovídající filozofii značky {b_meta['name']}."}

**Popis vizuálu / kontext vzniku:**
{photo_desc if photo_desc else "Autentický záběr nebo momentka zachycující skutečný lidský moment."}

{f"**Doplňující poznámky:**\n{extra_notes}" if extra_notes else ""}

---

### CO MÁŠ VYGENEROVAT:
1. **Hook (1. věta):** 3 různé varianty přirozeného úvodního řádku (bez clickbaitových klišé a bez binárních kontrastů).
2. **Finální text postu:** Kompletní příspěvek (přirozené odstavce po 2–3 větách, česká typografie, nenásilný přechod na {b_meta['website']}).
3. **Popis vizuálu do přílohy:** Co přesně má doprovázet text.
4. **První komentář pod post (pro podporu konverzace):** Věcná otázka do diskuze pro sledující.
"""
        return prompt.strip()

    def export_context_bundle_markdown(self) -> str:
        """Exports the entire brand OS knowledge base as a single clean markdown document."""
        b_meta = self.get_brand_metadata()
        brand = self.storage.get_brand_knowledge()
        formulas = self.storage.list_formulas()
        hooks = self.storage.get_hooks_vault()
        connections = self.storage.get_interconnections()

        doc = [
            f"# {b_meta['name']} — AI Content OS Context Bundle",
            f"> Web: {b_meta['website']} | Core Message: {b_meta['core_message']}",
            "",
            "## 1. Brand Brain",
            brand.get("identity", {}).get("content", ""),
            "",
            "## 2. Voice & Tone Rules",
            brand.get("voice_rules", {}).get("content", ""),
            "",
            "## 3. Funnel & Web Bridge",
            brand.get("funnel", {}).get("content", ""),
            "",
            "## 4. Storytelling Formulas",
        ]
        for f in formulas:
            doc.append(f"### {f.get('number', '')}. {f.get('name', '')}")
            doc.append(f"{f.get('description', '')}\n")
            if f.get("structure"):
                doc.append("**Struktura:**")
                for s in f.get("structure", []):
                    doc.append(f"- {s}")
                doc.append("")

        if hooks.get("content"):
            doc.append("## 5. Hook Vault & Swipe File")
            doc.append(hooks.get("content", ""))

        return "\n".join(doc)

    def generate_30day_plan_prompt(self, focus_area: str = "Storytelling & budování značky") -> str:
        """Generates a prompt for crafting a 30-day balanced content plan."""
        b_meta = self.get_brand_metadata()
        formulas = self.storage.list_formulas()
        formulas_lines = "\n".join([f"  {f.get('number', i+1)}. {f.get('name', '')}" for i, f in enumerate(formulas)])

        return f"""{self.generate_master_system_prompt()}

---

### ZADÁNÍ: VYTVOŘIT 30DENNÍ STRATEGICKÝ OBSAHOVÝ PLÁN PRO {b_meta['name'].upper()}

- **Hlavní cíl:** {focus_area}
- **Poměr obsahu (striktně dodržet):**
  - 70 % (21 postů) – Příběhy, backstage, názory, filozofie, emoce
  - 20 % (6 postů) – Odborné know-how, postřehy z praxe, tipy bez poučování
  - 10 % (3 posty) – Přímější představení služeb a pozvánka na {b_meta['website']}

- **Využij dostupné formule:**
{formulas_lines}

### VÝSTUPNÍ FORMÁT:
Vytvoř přehlednou tabulku nebo strukturovaný seznam den po dni (Den 1 až 30), kde pro každý den uvedeš:
1. **Den & Kategorie (70 % / 20 % / 10 %)**
2. **Číslo formule**
3. **Hook (Úvodní věta postu)**
4. **Hlavní myšlenka / zápletka příběhu**
5. **Typ vizuálu / fotografie**
6. **Zakončení / Funnel prvek (přechod na web nebo otázka do diskuze)**
"""


