#!/usr/bin/env python3
"""
Pitch Deck Coach - CLI Tool
Hilft Startups, ihre Pitch Decks iterativ zu verbessern
"""

import argparse
import sys
from pathlib import Path

from rich.prompt import Prompt, Confirm
from rich.console import Console

from src import (
    PitchDeckAnalyzer,
    FeedbackGenerator,
    load_env_variables,
    save_analysis_report
)
from src.utils import read_file

console = Console()


def main():
    """Hauptfunktion des CLI Tools."""
    parser = argparse.ArgumentParser(
        description="Pitch Deck Coach - Analysiere und verbessere dein Pitch Deck"
    )

    parser.add_argument(
        '--input',
        '-i',
        type=str,
        help='Pitch Deck Text direkt als Input'
    )

    parser.add_argument(
        '--file',
        '-f',
        type=str,
        help='Pfad zu Pitch Deck Text-Datei'
    )

    parser.add_argument(
        '--iterate',
        action='store_true',
        help='Starte eine Iteration (benötigt vorherige Analyse)'
    )

    parser.add_argument(
        '--interactive',
        action='store_true',
        help='Interaktiver Modus'
    )

    args = parser.parse_args()

    # Lade API Key
    try:
        api_key = load_env_variables()
    except ValueError as e:
        console.print(f"[red]Error: {e}[/]")
        console.print("\n[yellow]Bitte erstelle eine .env Datei:[/]")
        console.print("1. cp .env.example .env")
        console.print("2. Füge deinen ANTHROPIC_API_KEY in .env ein")
        sys.exit(1)

    # Initialisiere Komponenten
    analyzer = PitchDeckAnalyzer(api_key)
    feedback_gen = FeedbackGenerator()

    # Zeige Welcome Message
    feedback_gen.display_welcome()

    # Bestimme Modus
    if args.interactive or (not args.input and not args.file):
        run_interactive_mode(analyzer, feedback_gen)
    elif args.iterate:
        run_iteration_mode(analyzer, feedback_gen, args)
    else:
        run_single_analysis(analyzer, feedback_gen, args)


def run_interactive_mode(analyzer: PitchDeckAnalyzer, feedback_gen: FeedbackGenerator):
    """Führt interaktiven Modus aus."""
    console.print("\n[cyan]Interaktiver Modus gestartet[/]\n")

    while True:
        console.print("\n[bold]Was möchtest du tun?[/]")
        console.print("1. Neue Analyse starten")
        console.print("2. Iteration durchführen (nach Verbesserungen)")
        console.print("3. Progress anzeigen")
        console.print("4. Beenden")

        choice = Prompt.ask("\nDeine Wahl", choices=["1", "2", "3", "4"], default="1")

        if choice == "1":
            run_new_analysis_interactive(analyzer, feedback_gen)
        elif choice == "2":
            run_iteration_interactive(analyzer, feedback_gen)
        elif choice == "3":
            show_progress(analyzer, feedback_gen)
        elif choice == "4":
            console.print("\n[green]Auf Wiedersehen! Viel Erfolg mit deinem Pitch Deck! 🚀[/]\n")
            break


def run_new_analysis_interactive(analyzer: PitchDeckAnalyzer, feedback_gen: FeedbackGenerator):
    """Führt neue Analyse im interaktiven Modus durch."""
    console.print("\n[cyan]Neue Analyse[/]\n")

    # Input-Methode wählen
    input_method = Prompt.ask(
        "Wie möchtest du dein Pitch Deck eingeben?",
        choices=["text", "file"],
        default="file"
    )

    if input_method == "file":
        file_path = Prompt.ask("Pfad zur Datei")
        try:
            pitch_deck_content = read_file(file_path)
        except Exception as e:
            feedback_gen.display_error(str(e))
            return
    else:
        console.print("\n[yellow]Gib dein Pitch Deck ein (Strg+D oder Strg+Z zum Beenden):[/]\n")
        lines = []
        try:
            while True:
                line = input()
                lines.append(line)
        except EOFError:
            pass
        pitch_deck_content = "\n".join(lines)

    if not pitch_deck_content.strip():
        feedback_gen.display_error("Kein Inhalt eingegeben!")
        return

    # Analyse durchführen
    console.print("\n[yellow]Analysiere Pitch Deck...[/] ⏳\n")

    try:
        analysis = analyzer.analyze(pitch_deck_content)

        # Zeige Ergebnisse
        feedback_gen.display_analysis(analysis)

        # Speichere Report
        if Confirm.ask("\nAnalyse als Report speichern?", default=True):
            report_path = save_analysis_report(analysis)
            feedback_gen.display_success(f"Report gespeichert: {report_path}")

    except Exception as e:
        feedback_gen.display_error(f"Fehler bei der Analyse: {str(e)}")


def run_iteration_interactive(analyzer: PitchDeckAnalyzer, feedback_gen: FeedbackGenerator):
    """Führt Iteration im interaktiven Modus durch."""
    # Prüfe ob vorherige Analyse existiert
    if not analyzer.get_history():
        feedback_gen.display_error(
            "Keine vorherige Analyse gefunden. Bitte führe zuerst eine initiale Analyse durch."
        )
        return

    console.print("\n[cyan]Iteration durchführen[/]\n")
    console.print("[yellow]Hast du dein Pitch Deck basierend auf dem Feedback verbessert?[/]\n")

    # Input-Methode wählen
    input_method = Prompt.ask(
        "Wie möchtest du das aktualisierte Pitch Deck eingeben?",
        choices=["text", "file"],
        default="file"
    )

    if input_method == "file":
        file_path = Prompt.ask("Pfad zur aktualisierten Datei")
        try:
            updated_content = read_file(file_path)
        except Exception as e:
            feedback_gen.display_error(str(e))
            return
    else:
        console.print("\n[yellow]Gib dein aktualisiertes Pitch Deck ein (Strg+D zum Beenden):[/]\n")
        lines = []
        try:
            while True:
                line = input()
                lines.append(line)
        except EOFError:
            pass
        updated_content = "\n".join(lines)

    if not updated_content.strip():
        feedback_gen.display_error("Kein Inhalt eingegeben!")
        return

    # Iteration durchführen
    console.print("\n[yellow]Analysiere Verbesserungen...[/] ⏳\n")

    try:
        iteration_result = analyzer.iterate(updated_content)

        # Zeige Ergebnisse
        feedback_gen.display_iteration(iteration_result)

        # Speichere Report
        if Confirm.ask("\nIteration als Report speichern?", default=True):
            filename = f"iteration_{iteration_result.get('iteration_number', 'x')}.json"
            report_path = save_analysis_report(iteration_result, filename)
            feedback_gen.display_success(f"Report gespeichert: {report_path}")

    except Exception as e:
        feedback_gen.display_error(f"Fehler bei der Iteration: {str(e)}")


def show_progress(analyzer: PitchDeckAnalyzer, feedback_gen: FeedbackGenerator):
    """Zeigt Progress-Übersicht."""
    progress = analyzer.get_progress_summary()

    if not progress:
        feedback_gen.display_error(
            "Noch kein Progress verfügbar. Führe mindestens eine Iteration durch."
        )
        return

    console.print("\n[bold cyan]📊 Progress Übersicht[/]\n")

    from rich.table import Table
    from rich import box

    table = Table(box=box.ROUNDED)
    table.add_column("Metrik", style="cyan")
    table.add_column("Wert", style="bold")

    table.add_row("Gesamt Iterationen", str(progress["total_iterations"]))
    table.add_row("Start Score", f"{progress['first_score']}/100")
    table.add_row("Aktueller Score", f"{progress['current_score']}/100")
    table.add_row("Verbesserung", f"+{progress['total_improvement']} Punkte")
    table.add_row("Investor Readiness", progress["investor_readiness"])

    console.print(table)

    # Verlauf anzeigen
    console.print("\n[bold]Iterations-Verlauf:[/]")
    for item in progress["iterations_history"]:
        console.print(f"  Iteration {item['iteration']}: {item['score']}/100")


def run_single_analysis(
    analyzer: PitchDeckAnalyzer,
    feedback_gen: FeedbackGenerator,
    args: argparse.Namespace
):
    """Führt eine einzelne Analyse durch (nicht-interaktiv)."""
    # Hole Pitch Deck Content
    if args.file:
        try:
            pitch_deck_content = read_file(args.file)
        except Exception as e:
            feedback_gen.display_error(str(e))
            sys.exit(1)
    elif args.input:
        pitch_deck_content = args.input
    else:
        feedback_gen.display_error("Bitte gib --input oder --file an")
        sys.exit(1)

    # Analyse durchführen
    console.print("\n[yellow]Analysiere Pitch Deck...[/] ⏳\n")

    try:
        analysis = analyzer.analyze(pitch_deck_content)

        # Zeige Ergebnisse
        feedback_gen.display_analysis(analysis)

        # Speichere Report
        report_path = save_analysis_report(analysis)
        feedback_gen.display_success(f"Report gespeichert: {report_path}")

    except Exception as e:
        feedback_gen.display_error(f"Fehler bei der Analyse: {str(e)}")
        sys.exit(1)


def run_iteration_mode(
    analyzer: PitchDeckAnalyzer,
    feedback_gen: FeedbackGenerator,
    args: argparse.Namespace
):
    """Führt Iterations-Modus durch."""
    feedback_gen.display_error(
        "Iterations-Modus benötigt vorherige Analyse. "
        "Bitte verwende --interactive für vollständigen Workflow."
    )
    sys.exit(1)


if __name__ == "__main__":
    main()
