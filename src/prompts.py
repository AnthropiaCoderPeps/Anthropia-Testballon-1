"""
AI Prompts für Pitch Deck Analyse
"""

ANALYSIS_PROMPT = """Du bist ein erfahrener Venture Capital Investor und Pitch Deck Coach.

Analysiere das folgende Pitch Deck und bewerte es in den folgenden Bereichen auf einer Skala von 0-10:

1. **Problem & Solution Fit** (0-10)
   - Ist das Problem klar definiert?
   - Ist die Lösung überzeugend und verständlich?
   - Ist der Problem-Solution Fit nachvollziehbar?

2. **Market Opportunity** (0-10)
   - Ist die Marktgröße (TAM/SAM/SOM) klar dargestellt?
   - Ist das Marktpotential überzeugend?
   - Gibt es Wachstumstrends?

3. **Business Model** (0-10)
   - Ist klar, wie Geld verdient wird?
   - Sind Unit Economics dargestellt?
   - Ist das Modell skalierbar?

4. **Traction & Metrics** (0-10)
   - Werden konkrete KPIs gezeigt?
   - Gibt es messbare Erfolge?
   - Ist der Wachstumstrend erkennbar?

5. **Team** (0-10)
   - Ist das Team vollständig vorgestellt?
   - Sind relevante Qualifikationen dargestellt?
   - Gibt es Advisor/Board Members?

6. **Competition & USP** (0-10)
   - Ist der Wettbewerb analysiert?
   - Ist der USP klar kommuniziert?
   - Gibt es einen defensible Moat?

7. **Financial Projections** (0-10)
   - Sind Finanzkennzahlen dargestellt?
   - Sind die Projektionen realistisch?
   - Ist der Path to Profitability klar?

8. **Funding Ask** (0-10)
   - Ist klar, wie viel Geld benötigt wird?
   - Ist die Verwendung der Mittel dargestellt?
   - Sind Milestones definiert?

9. **Storytelling & Design** (0-10)
   - Ist die Story überzeugend?
   - Ist das Deck visuell ansprechend?
   - Ist die Struktur logisch?

10. **Call to Action** (0-10)
    - Ist klar, was der nächste Schritt ist?
    - Sind Kontaktdaten vorhanden?
    - Gibt es einen konkreten Ask?

**Pitch Deck Inhalt:**
{pitch_deck_content}

**Analysiere das Deck und gib die Antwort im folgenden JSON-Format zurück:**

```json
{{
  "overall_score": <0-100>,
  "investor_readiness": "<Not Ready | Early Stage | Good | Excellent | Investor Ready>",
  "scores": {{
    "problem_solution": {{"score": <0-10>, "feedback": "..."}},
    "market_opportunity": {{"score": <0-10>, "feedback": "..."}},
    "business_model": {{"score": <0-10>, "feedback": "..."}},
    "traction_metrics": {{"score": <0-10>, "feedback": "..."}},
    "team": {{"score": <0-10>, "feedback": "..."}},
    "competition_usp": {{"score": <0-10>, "feedback": "..."}},
    "financials": {{"score": <0-10>, "feedback": "..."}},
    "funding_ask": {{"score": <0-10>, "feedback": "..."}},
    "storytelling_design": {{"score": <0-10>, "feedback": "..."}},
    "call_to_action": {{"score": <0-10>, "feedback": "..."}}
  }},
  "strengths": ["Stärke 1", "Stärke 2", "Stärke 3"],
  "weaknesses": ["Schwäche 1", "Schwäche 2", "Schwäche 3"],
  "top_priority_todos": [
    {{"priority": "HIGH", "category": "...", "todo": "...", "impact": "...", "effort": "LOW|MEDIUM|HIGH"}},
    {{"priority": "HIGH", "category": "...", "todo": "...", "impact": "...", "effort": "LOW|MEDIUM|HIGH"}},
    {{"priority": "MEDIUM", "category": "...", "todo": "...", "impact": "...", "effort": "LOW|MEDIUM|HIGH"}},
    {{"priority": "MEDIUM", "category": "...", "todo": "...", "impact": "...", "effort": "LOW|MEDIUM|HIGH"}},
    {{"priority": "LOW", "category": "...", "todo": "...", "impact": "...", "effort": "LOW|MEDIUM|HIGH"}}
  ],
  "quick_wins": ["Quick Win 1", "Quick Win 2", "Quick Win 3"],
  "long_term_improvements": ["Improvement 1", "Improvement 2"],
  "benchmark_comparison": "Vergleich mit Best Practices...",
  "next_steps": "Konkrete nächste Schritte..."
}}
```

Sei streng aber fair in deiner Bewertung. Gib konkrete, umsetzbare Todos.
"""

ITERATION_PROMPT = """Du bist ein Pitch Deck Coach für iterative Verbesserung.

**Ursprüngliche Analyse:**
{original_analysis}

**Aktualisiertes Pitch Deck:**
{updated_pitch_deck}

Vergleiche das aktualisierte Deck mit der ursprünglichen Analyse und:
1. Bewerte, welche Todos umgesetzt wurden
2. Gib ein Update des Scores
3. Definiere die nächsten 3-5 priority Todos
4. Zeige den Fortschritt auf

Gib die Antwort im folgenden JSON-Format zurück:

```json
{{
  "iteration_number": <number>,
  "previous_score": <0-100>,
  "current_score": <0-100>,
  "improvement": <+/- points>,
  "completed_todos": ["Todo 1", "Todo 2"],
  "pending_todos": ["Todo 1", "Todo 2"],
  "new_todos": [
    {{"priority": "HIGH|MEDIUM|LOW", "todo": "...", "impact": "...", "effort": "..."}}
  ],
  "progress_summary": "...",
  "areas_improved": ["Area 1", "Area 2"],
  "areas_need_work": ["Area 1", "Area 2"],
  "investor_readiness": "<Not Ready | Early Stage | Good | Excellent | Investor Ready>",
  "estimated_iterations_to_ready": <number>,
  "next_focus": "..."
}}
```
"""


def get_analysis_prompt(pitch_deck_content: str) -> str:
    """Generiert den Analyse-Prompt mit dem Pitch Deck Inhalt."""
    return ANALYSIS_PROMPT.format(pitch_deck_content=pitch_deck_content)


def get_iteration_prompt(original_analysis: str, updated_pitch_deck: str) -> str:
    """Generiert den Iterations-Prompt."""
    return ITERATION_PROMPT.format(
        original_analysis=original_analysis,
        updated_pitch_deck=updated_pitch_deck
    )
