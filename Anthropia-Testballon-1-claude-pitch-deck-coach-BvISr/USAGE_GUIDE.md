# 📖 Usage Guide - Pitch Deck Coach

## Inhaltsverzeichnis
1. [Setup](#setup)
2. [Erste Analyse](#erste-analyse)
3. [Iterativer Prozess](#iterativer-prozess)
4. [Best Practices](#best-practices)
5. [Beispiele](#beispiele)

---

## Setup

### 1. Repository klonen & Dependencies installieren

```bash
git clone https://github.com/AnthropiaCoderPeps/Anthropia-Testballon-1.git
cd Anthropia-Testballon-1
pip install -r requirements.txt
```

### 2. API Key konfigurieren

```bash
# .env Datei erstellen
cp .env.example .env

# Öffne .env und trage deinen API Key ein
# ANTHROPIC_API_KEY=sk-ant-...
```

Den API Key erhältst du unter: https://console.anthropic.com/

---

## Erste Analyse

### Option 1: Interaktiver Modus (Empfohlen)

```bash
python pitch_deck_coach.py --interactive
```

Folge den Anweisungen im Terminal:
1. Wähle "Neue Analyse starten"
2. Wähle Input-Methode (Text oder Datei)
3. Gib dein Pitch Deck ein
4. Erhalte detailliertes Feedback

### Option 2: Mit Datei

```bash
python pitch_deck_coach.py --file examples/good_pitch.txt
```

### Option 3: Mit direktem Text-Input

```bash
python pitch_deck_coach.py --input "Mein Pitch Deck Text..."
```

---

## Iterativer Prozess

### So funktioniert's:

1. **Erste Analyse** durchführen
   ```bash
   python pitch_deck_coach.py --interactive
   # Wähle Option 1: Neue Analyse
   ```

2. **Feedback umsetzen**
   - Arbeite die Top 5 Priority Todos ab
   - Fokussiere auf Quick Wins für schnelle Verbesserungen
   - Verbessere dein Pitch Deck basierend auf dem Feedback

3. **Iteration durchführen**
   ```bash
   python pitch_deck_coach.py --interactive
   # Wähle Option 2: Iteration durchführen
   ```

4. **Progress tracken**
   ```bash
   python pitch_deck_coach.py --interactive
   # Wähle Option 3: Progress anzeigen
   ```

5. **Wiederholen** bis Score > 85 und Status = "Investor Ready"

### Iterations-Zyklus Beispiel:

```
Iteration 1: Score 45/100 → Todos: Problem Definition, Market Size, Team
↓
Verbesserungen umsetzen (2-3 Tage)
↓
Iteration 2: Score 62/100 → Todos: Business Model, Traction, Financials
↓
Verbesserungen umsetzen (1-2 Wochen)
↓
Iteration 3: Score 78/100 → Todos: Design, Storytelling, Fine-tuning
↓
Final polish (1 Woche)
↓
Iteration 4: Score 88/100 → INVESTOR READY! 🚀
```

---

## Best Practices

### 📝 Pitch Deck Vorbereitung

**Was du eingeben solltest:**
- Slide-für-Slide Beschreibung deines Decks
- Alle wichtigen Zahlen und Metriken
- Deine Value Proposition und USPs
- Team-Informationen
- Finanzielle Projektionen
- Wettbewerbsanalyse

**Struktur-Tipp:**
```
=== SLIDE 1: PROBLEM ===
[Beschreibung]

=== SLIDE 2: SOLUTION ===
[Beschreibung]

usw.
```

### 🎯 Prioritäten setzen

1. **HIGH Priority + LOW Effort** = Quick Wins (SOFORT umsetzen!)
2. **HIGH Priority + MEDIUM Effort** = Next Sprint (1-2 Wochen)
3. **MEDIUM Priority** = Backlog
4. **LOW Priority** = Nice-to-have

### 📊 Score-Interpretation

| Score | Status | Bedeutung |
|-------|--------|-----------|
| 0-40 | Not Ready | Fundamentale Probleme, nicht pitchen |
| 41-60 | Early Stage | Basis vorhanden, viele Verbesserungen nötig |
| 61-75 | Good | Solides Deck, noch Optimierungspotential |
| 76-85 | Excellent | Fast investor-ready, nur Feinschliff |
| 86-100 | Investor Ready | Bereit für Investor Meetings! |

### 🔄 Iterations-Tipps

**Effektive Iteration:**
- Fokussiere auf 3-5 Todos pro Zyklus
- Dokumentiere alle Änderungen
- Hole Feedback von Mentoren/Advisors ein
- Teste dein Deck an echten Menschen
- Nutze den Coach nach jeder größeren Änderung

**Wann iterieren:**
- Nach Umsetzung mehrerer Todos
- Nach externem Feedback
- Vor wichtigen Pitch-Terminen
- Alle 1-2 Wochen während Fundraising-Phase

---

## Beispiele

### Beispiel 1: Gutes Pitch Deck analysieren

```bash
python pitch_deck_coach.py --file examples/good_pitch.txt
```

**Erwartetes Ergebnis:**
- Score: 75-85/100
- Status: Good bis Excellent
- Wenige kritische Todos

### Beispiel 2: Verbesserungsbedürftiges Deck

```bash
python pitch_deck_coach.py --file examples/needs_improvement_pitch.txt
```

**Erwartetes Ergebnis:**
- Score: 25-40/100
- Status: Not Ready / Early Stage
- Viele kritische Todos (Problem Definition, Market Size, Business Model, etc.)

### Beispiel 3: Vollständiger Iterations-Workflow

```bash
# 1. Start interaktiv
python pitch_deck_coach.py --interactive

# 2. Im interaktiven Modus:
# → Option 1: Neue Analyse mit examples/needs_improvement_pitch.txt

# 3. Arbeite Todos ab, verbessere dein Deck

# 4. Re-open interaktiv
python pitch_deck_coach.py --interactive

# 5. Im interaktiven Modus:
# → Option 2: Iteration mit verbesserter Version

# 6. Check Progress:
# → Option 3: Progress anzeigen

# 7. Wiederholen bis Investor Ready
```

---

## Reports

Alle Analysen werden automatisch in `reports/` gespeichert:

```
reports/
├── pitch_deck_analysis_20260123_143022.json
├── iteration_1.json
├── iteration_2.json
└── ...
```

Diese Reports kannst du:
- Mit deinem Team teilen
- Für Dokumentation nutzen
- Zur Nachverfolgung des Progress verwenden

---

## Troubleshooting

### Problem: "ANTHROPIC_API_KEY nicht gefunden"

**Lösung:**
```bash
# 1. Prüfe ob .env existiert
ls -la .env

# 2. Falls nicht, erstelle sie
cp .env.example .env

# 3. Füge API Key hinzu
# ANTHROPIC_API_KEY=sk-ant-...
```

### Problem: "Fehler beim Parsen von JSON"

**Ursache:** Manchmal gibt das AI-Modell nicht perfekt strukturiertes JSON zurück.

**Lösung:**
- Versuche es erneut (funktioniert in 90% der Fälle)
- Stelle sicher, dass dein Input gut strukturiert ist
- Kontaktiere Support wenn Problem persistiert

### Problem: Rate Limits

**Lösung:**
- Warte 1 Minute und versuche erneut
- Nutze kleinere Inputs
- Upgrade deinen Anthropic Plan

---

## Support & Community

- **Issues:** https://github.com/AnthropiaCoderPeps/Anthropia-Testballon-1/issues
- **Fragen:** Erstelle ein GitHub Issue
- **Contributions:** Pull Requests willkommen!

---

## Tipps für beste Ergebnisse

### ✅ DO:
- Gib so viele Details wie möglich
- Strukturiere dein Deck klar (Slide-für-Slide)
- Inkludiere alle Zahlen, Metriken, Daten
- Sei ehrlich über Schwächen
- Nutze den Coach regelmäßig
- Setze Feedback konkret um

### ❌ DON'T:
- Zu wenig Information geben
- Nur beschreibende Texte ohne Zahlen
- Feedback ignorieren
- Nur eine Iteration machen
- Zu spät vor wichtigen Pitches analysieren

---

## Next Steps

1. ✅ Setup abschließen
2. ✅ Erste Analyse mit Beispiel-Deck durchführen
3. ✅ Dein eigenes Deck analysieren
4. ✅ Todos priorisieren und umsetzen
5. ✅ Iterationen durchführen
6. ✅ Investor Ready werden!
7. 🚀 **Funding erhalten!**

Viel Erfolg! 🎉
