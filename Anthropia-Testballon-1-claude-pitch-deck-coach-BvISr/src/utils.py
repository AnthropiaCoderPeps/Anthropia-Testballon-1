"""
Utility-Funktionen für Pitch Deck Coach
"""

import json
import os
from typing import Dict, Any
from datetime import datetime


def load_env_variables():
    """Lädt Umgebungsvariablen."""
    from dotenv import load_dotenv
    load_dotenv()

    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        raise ValueError(
            "ANTHROPIC_API_KEY nicht gefunden. "
            "Bitte erstelle eine .env Datei basierend auf .env.example"
        )
    return api_key


def get_model() -> str:
    """Gibt das zu verwendende Model zurück."""
    return os.getenv('MODEL', 'claude-3-5-sonnet-20241022')


def extract_json_from_response(response_text: str) -> Dict[str, Any]:
    """
    Extrahiert JSON aus dem Response Text.
    Versucht JSON zwischen ```json und ``` Tags zu finden.
    """
    # Versuche JSON zwischen Code-Blöcken zu finden
    if '```json' in response_text:
        start = response_text.find('```json') + 7
        end = response_text.find('```', start)
        json_str = response_text[start:end].strip()
    elif '```' in response_text:
        start = response_text.find('```') + 3
        end = response_text.find('```', start)
        json_str = response_text[start:end].strip()
    else:
        # Versuche den gesamten Text als JSON zu parsen
        json_str = response_text.strip()

    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        raise ValueError(f"Konnte JSON nicht parsen: {e}\n\nResponse: {response_text[:500]}...")


def read_file(file_path: str) -> str:
    """Liest eine Datei und gibt den Inhalt zurück. Unterstützt .txt und .docx Dateien."""
    import os

    # Bereinige Dateipfad (entferne Anführungszeichen und Whitespace)
    file_path = file_path.strip().strip('"').strip("'").strip()

    # Prüfe ob Datei existiert
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Datei nicht gefunden: {file_path}")

    # Erkenne Dateityp anhand der Endung
    file_extension = os.path.splitext(file_path)[1].lower()

    try:
        if file_extension == '.docx':
            # Lese .docx Datei
            from docx import Document
            doc = Document(file_path)

            # Extrahiere Text aus allen Paragraphen
            full_text = []
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():  # Nur nicht-leere Paragraphen
                    full_text.append(paragraph.text)

            # Extrahiere Text aus Tabellen
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        if cell.text.strip():
                            full_text.append(cell.text)

            result = '\n'.join(full_text)
            if not result.strip():
                raise ValueError("Keine Textinhalte in der .docx Datei gefunden")
            return result
        else:
            # Lese normale Textdatei
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
    except Exception as e:
        if file_extension == '.docx':
            raise Exception(
                f"Fehler beim Lesen der .docx Datei: {e}\n"
                f"Stelle sicher, dass python-docx installiert ist: pip install python-docx"
            )
        else:
            raise Exception(f"Fehler beim Lesen der Datei: {e}")


def save_analysis_report(analysis: Dict[str, Any], filename: str = None):
    """Speichert den Analyse-Report als JSON."""
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"pitch_deck_analysis_{timestamp}.json"

    # Erstelle reports Verzeichnis falls nicht vorhanden
    os.makedirs('reports', exist_ok=True)

    filepath = os.path.join('reports', filename)

    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(analysis, f, indent=2, ensure_ascii=False)

    return filepath


def format_score_color(score: float) -> str:
    """Gibt eine Farbe basierend auf dem Score zurück."""
    if score >= 8:
        return "green"
    elif score >= 6:
        return "yellow"
    elif score >= 4:
        return "orange"
    else:
        return "red"


def format_investor_readiness_color(readiness: str) -> str:
    """Gibt eine Farbe basierend auf Investor Readiness zurück."""
    readiness_colors = {
        "Investor Ready": "green",
        "Excellent": "bright_green",
        "Good": "yellow",
        "Early Stage": "orange",
        "Not Ready": "red"
    }
    return readiness_colors.get(readiness, "white")


def calculate_progress_bar(score: float, max_score: float = 10) -> str:
    """Erstellt eine Text-basierte Progress Bar."""
    percentage = (score / max_score) * 100
    filled = int(percentage / 10)
    bar = "█" * filled + "░" * (10 - filled)
    return f"{bar} {percentage:.0f}%"
