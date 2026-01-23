# 🚀 Pitch Deck Coach

Ein KI-gestützter Coach, der Startups dabei hilft, ihre Pitch Decks zu analysieren und ihre Investor Readiness in kurzen, iterativen Zyklen zu verbessern.

## 🎯 Features

- **Umfassende Pitch Deck Analyse**: Detaillierte Bewertung aller wichtigen Slides
- **Iteratives Feedback**: Kurze Zyklen mit klaren, priorisierten Todos
- **Investor Readiness Score**: Quantifizierte Bewertung der Investor-Bereitschaft
- **Strukturierte Verbesserungsvorschläge**: Konkrete Handlungsempfehlungen
- **Best Practices**: Vergleich mit erfolgreichen Pitch Decks

## 📋 Analysierte Bereiche

1. **Problem & Solution Fit**: Klarheit des Problems und der Lösung
2. **Market Opportunity**: Marktgröße und -potential
3. **Business Model**: Umsatzmodell und Unit Economics
4. **Traction & Metrics**: KPIs und bisherige Erfolge
5. **Team**: Qualifikation und Vollständigkeit des Teams
6. **Competition**: Wettbewerbsanalyse und USP
7. **Financial Projections**: Realismus und Detailgrad
8. **Funding Ask**: Klarheit über Funding-Bedarf und Verwendung
9. **Storytelling**: Narrative und visuelle Gestaltung
10. **Call to Action**: Klarheit des nächsten Schrittes

## 🚀 Quick Start

### Installation

```bash
# Repository klonen
git clone https://github.com/AnthropiaCoderPeps/Anthropia-Testballon-1.git
cd Anthropia-Testballon-1

# Dependencies installieren
pip install -r requirements.txt
```

### API Key Setup

```bash
# .env Datei erstellen
cp .env.example .env

# ANTHROPIC_API_KEY in .env eintragen
```

### Verwendung

```bash
# Interaktive Analyse starten
python pitch_deck_coach.py

# Oder direkt mit Text-Input
python pitch_deck_coach.py --input "Dein Pitch Deck Text..."

# Oder mit Datei
python pitch_deck_coach.py --file pitch_deck.txt
```

## 📊 Ausgabe-Beispiel

Das Tool liefert:
- **Overall Score**: 0-100 Punkte
- **Detailliertes Feedback** pro Bereich
- **Top 5 Priority Todos**: Konkrete nächste Schritte
- **Quick Wins**: Sofort umsetzbare Verbesserungen
- **Long-term Improvements**: Strategische Optimierungen

## 🔄 Iterativer Prozess

1. **Analyse durchführen** → Feedback erhalten
2. **Top Todos umsetzen** → Deck verbessern
3. **Re-Analyse** → Fortschritt messen
4. **Wiederholen** bis Investor Ready

## 📁 Projekt-Struktur

```
.
├── pitch_deck_coach.py     # Haupt-CLI Tool
├── src/
│   ├── analyzer.py         # Core Analyse-Logik
│   ├── feedback.py         # Feedback-Generator
│   ├── prompts.py          # AI Prompts
│   └── utils.py            # Hilfsfunktionen
├── examples/
│   ├── good_pitch.txt      # Beispiel gutes Pitch Deck
│   └── analysis_report.md  # Beispiel-Report
├── requirements.txt
├── .env.example
└── README.md
```

## 🛠️ Technologie

- **Python 3.8+**
- **Anthropic Claude API**: Für intelligente Analyse
- **Rich**: Für schöne CLI-Ausgabe
- **Python-dotenv**: Für Umgebungsvariablen

## 📝 Lizenz

MIT License

## 🤝 Contributing

Contributions sind willkommen! Bitte erstelle ein Issue oder Pull Request.

## 📧 Support

Bei Fragen oder Problemen, bitte ein Issue erstellen.
