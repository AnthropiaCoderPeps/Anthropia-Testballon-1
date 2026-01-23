"""
Feedback-Generator für schöne CLI-Ausgabe
Verwendet Rich für formatierte Ausgabe
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, BarColumn, TextColumn
from rich.layout import Layout
from rich.text import Text
from rich import box
from typing import Dict, Any
from .utils import format_score_color, format_investor_readiness_color


console = Console()


class FeedbackGenerator:
    """Generiert formatierte Feedback-Ausgaben."""

    def __init__(self):
        self.console = Console()

    def display_analysis(self, analysis: Dict[str, Any]):
        """Zeigt eine vollständige Analyse an."""
        self.console.print()
        self._display_header("🚀 PITCH DECK ANALYSE")

        # Overall Score
        self._display_overall_score(analysis)

        # Detaillierte Scores
        self._display_detailed_scores(analysis.get("scores", {}))

        # Stärken und Schwächen
        self._display_strengths_weaknesses(
            analysis.get("strengths", []),
            analysis.get("weaknesses", [])
        )

        # Top Priority Todos
        self._display_todos(analysis.get("top_priority_todos", []))

        # Quick Wins
        self._display_quick_wins(analysis.get("quick_wins", []))

        # Next Steps
        self._display_next_steps(analysis.get("next_steps", ""))

        self.console.print()

    def display_iteration(self, iteration: Dict[str, Any]):
        """Zeigt Iterations-Ergebnisse an."""
        self.console.print()
        self._display_header(
            f"🔄 ITERATION #{iteration.get('iteration_number', '?')}"
        )

        # Progress
        self._display_iteration_progress(iteration)

        # Completed Todos
        if iteration.get("completed_todos"):
            self._display_completed_todos(iteration["completed_todos"])

        # Areas Improved
        if iteration.get("areas_improved"):
            self._display_areas_improved(iteration["areas_improved"])

        # New Todos
        if iteration.get("new_todos"):
            self._display_todos(iteration["new_todos"])

        # Next Focus
        if iteration.get("next_focus"):
            self.console.print(
                Panel(
                    iteration["next_focus"],
                    title="🎯 Nächster Fokus",
                    border_style="cyan"
                )
            )

        self.console.print()

    def _display_header(self, title: str):
        """Zeigt einen Header an."""
        self.console.print(
            Panel.fit(
                title,
                border_style="bold magenta",
                box=box.DOUBLE
            )
        )

    def _display_overall_score(self, analysis: Dict[str, Any]):
        """Zeigt den Overall Score an."""
        score = analysis.get("overall_score", 0)
        readiness = analysis.get("investor_readiness", "Unknown")

        score_color = format_score_color(score / 10)
        readiness_color = format_investor_readiness_color(readiness)

        # Score Bar
        progress_bar = "█" * int(score / 10) + "░" * (10 - int(score / 10))

        table = Table(show_header=False, box=box.SIMPLE, padding=(0, 2))
        table.add_column(justify="right", style="bold")
        table.add_column()

        table.add_row(
            "Overall Score:",
            f"[{score_color}]{score}/100[/] {progress_bar}"
        )
        table.add_row(
            "Investor Readiness:",
            f"[{readiness_color}]{readiness}[/]"
        )

        self.console.print(Panel(table, title="📊 Bewertung", border_style="blue"))

    def _display_detailed_scores(self, scores: Dict[str, Any]):
        """Zeigt detaillierte Scores für alle Kategorien an."""
        table = Table(
            title="📋 Detaillierte Bewertung",
            box=box.ROUNDED,
            show_header=True
        )

        table.add_column("Kategorie", style="cyan", width=25)
        table.add_column("Score", justify="center", width=10)
        table.add_column("Feedback", width=50)

        category_names = {
            "problem_solution": "Problem & Solution",
            "market_opportunity": "Market Opportunity",
            "business_model": "Business Model",
            "traction_metrics": "Traction & Metrics",
            "team": "Team",
            "competition_usp": "Competition & USP",
            "financials": "Financial Projections",
            "funding_ask": "Funding Ask",
            "storytelling_design": "Storytelling & Design",
            "call_to_action": "Call to Action"
        }

        for key, name in category_names.items():
            if key in scores:
                category = scores[key]
                score = category.get("score", 0)
                feedback = category.get("feedback", "")[:100] + "..."

                color = format_score_color(score)
                score_display = f"[{color}]{score}/10[/]"

                table.add_row(name, score_display, feedback)

        self.console.print(table)

    def _display_strengths_weaknesses(self, strengths: list, weaknesses: list):
        """Zeigt Stärken und Schwächen an."""
        table = Table.grid(padding=1)
        table.add_column()
        table.add_column()

        # Stärken
        strengths_text = "\n".join([f"✓ {s}" for s in strengths])
        strengths_panel = Panel(
            strengths_text,
            title="💪 Stärken",
            border_style="green"
        )

        # Schwächen
        weaknesses_text = "\n".join([f"✗ {w}" for w in weaknesses])
        weaknesses_panel = Panel(
            weaknesses_text,
            title="⚠️  Schwächen",
            border_style="red"
        )

        table.add_row(strengths_panel, weaknesses_panel)
        self.console.print(table)

    def _display_todos(self, todos: list):
        """Zeigt Priority Todos an."""
        table = Table(
            title="✅ Priority Todos",
            box=box.ROUNDED,
            show_header=True
        )

        table.add_column("Prio", justify="center", width=8)
        table.add_column("Kategorie", width=15)
        table.add_column("Todo", width=40)
        table.add_column("Effort", justify="center", width=10)
        table.add_column("Impact", width=30)

        priority_colors = {
            "HIGH": "red",
            "MEDIUM": "yellow",
            "LOW": "green"
        }

        effort_colors = {
            "HIGH": "red",
            "MEDIUM": "yellow",
            "LOW": "green"
        }

        for todo in todos:
            priority = todo.get("priority", "MEDIUM")
            category = todo.get("category", "General")
            todo_text = todo.get("todo", "")
            effort = todo.get("effort", "MEDIUM")
            impact = todo.get("impact", "")

            prio_color = priority_colors.get(priority, "white")
            effort_color = effort_colors.get(effort, "white")

            table.add_row(
                f"[{prio_color}]{priority}[/]",
                category,
                todo_text,
                f"[{effort_color}]{effort}[/]",
                impact
            )

        self.console.print(table)

    def _display_quick_wins(self, quick_wins: list):
        """Zeigt Quick Wins an."""
        if not quick_wins:
            return

        text = "\n".join([f"⚡ {qw}" for qw in quick_wins])
        self.console.print(
            Panel(
                text,
                title="⚡ Quick Wins (Sofort umsetzbar)",
                border_style="bright_yellow"
            )
        )

    def _display_next_steps(self, next_steps: str):
        """Zeigt nächste Schritte an."""
        if not next_steps:
            return

        self.console.print(
            Panel(
                next_steps,
                title="👉 Nächste Schritte",
                border_style="cyan"
            )
        )

    def _display_iteration_progress(self, iteration: Dict[str, Any]):
        """Zeigt Fortschritt der Iteration an."""
        prev_score = iteration.get("previous_score", 0)
        current_score = iteration.get("current_score", 0)
        improvement = iteration.get("improvement", 0)
        readiness = iteration.get("investor_readiness", "Unknown")

        improvement_color = "green" if improvement > 0 else "red"
        improvement_symbol = "↑" if improvement > 0 else "↓"

        table = Table(show_header=False, box=box.SIMPLE, padding=(0, 2))
        table.add_column(justify="right", style="bold")
        table.add_column()

        table.add_row("Previous Score:", f"{prev_score}/100")
        table.add_row("Current Score:", f"{current_score}/100")
        table.add_row(
            "Improvement:",
            f"[{improvement_color}]{improvement_symbol} {abs(improvement)} Punkte[/]"
        )
        table.add_row("Readiness:", f"[cyan]{readiness}[/]")

        if iteration.get("estimated_iterations_to_ready"):
            table.add_row(
                "Est. Iterations:",
                str(iteration["estimated_iterations_to_ready"])
            )

        self.console.print(Panel(table, title="📈 Progress", border_style="blue"))

    def _display_completed_todos(self, completed: list):
        """Zeigt abgeschlossene Todos an."""
        text = "\n".join([f"✅ {todo}" for todo in completed])
        self.console.print(
            Panel(
                text,
                title="✅ Abgeschlossene Todos",
                border_style="green"
            )
        )

    def _display_areas_improved(self, areas: list):
        """Zeigt verbesserte Bereiche an."""
        text = "\n".join([f"📈 {area}" for area in areas])
        self.console.print(
            Panel(
                text,
                title="📈 Verbesserte Bereiche",
                border_style="green"
            )
        )

    def display_welcome(self):
        """Zeigt Welcome-Message an."""
        welcome_text = """
[bold cyan]Willkommen beim Pitch Deck Coach![/]

Dieser Coach hilft dir, dein Pitch Deck zu analysieren und
iterativ zu verbessern, bis es investor-ready ist.

[yellow]Was du tun kannst:[/]
  • Neue Analyse starten
  • Iteratives Feedback nach Verbesserungen
  • Progress über Zeit tracken
        """

        self.console.print(
            Panel(
                welcome_text,
                title="🚀 Pitch Deck Coach",
                border_style="bold magenta",
                box=box.DOUBLE
            )
        )

    def display_error(self, error: str):
        """Zeigt eine Fehlermeldung an."""
        self.console.print(
            Panel(
                f"[red]{error}[/]",
                title="❌ Error",
                border_style="red"
            )
        )

    def display_success(self, message: str):
        """Zeigt eine Erfolgsmeldung an."""
        self.console.print(
            Panel(
                f"[green]{message}[/]",
                title="✅ Success",
                border_style="green"
            )
        )
