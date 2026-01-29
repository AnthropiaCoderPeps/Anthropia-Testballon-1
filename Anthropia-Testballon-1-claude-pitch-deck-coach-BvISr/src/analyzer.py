"""
Core Pitch Deck Analyzer
Verwendet Claude API für intelligente Analyse
"""

import anthropic
from typing import Dict, Any, Optional
from .prompts import get_analysis_prompt, get_iteration_prompt
from .utils import extract_json_from_response, get_model


class PitchDeckAnalyzer:
    """Hauptklasse für Pitch Deck Analyse."""

    def __init__(self, api_key: str):
        """Initialisiert den Analyzer mit API Key."""
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = get_model()
        self.analysis_history = []

    def analyze(self, pitch_deck_content: str, max_tokens: int = 4096) -> Dict[str, Any]:
        """
        Analysiert ein Pitch Deck und gibt detailliertes Feedback.

        Args:
            pitch_deck_content: Der Text-Inhalt des Pitch Decks
            max_tokens: Maximale Anzahl von Tokens für die Antwort

        Returns:
            Dictionary mit Analyse-Ergebnissen
        """
        prompt = get_analysis_prompt(pitch_deck_content)

        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            response_text = message.content[0].text
            analysis = extract_json_from_response(response_text)

            # Speichere in Historie
            self.analysis_history.append({
                "type": "initial_analysis",
                "timestamp": message.id,
                "analysis": analysis,
                "pitch_deck_content": pitch_deck_content
            })

            return analysis

        except Exception as e:
            raise Exception(f"Fehler bei der Analyse: {str(e)}")

    def iterate(
        self,
        updated_pitch_deck: str,
        original_analysis: Optional[Dict[str, Any]] = None,
        max_tokens: int = 4096
    ) -> Dict[str, Any]:
        """
        Führt eine iterative Analyse durch basierend auf vorherigen Feedback.

        Args:
            updated_pitch_deck: Aktualisierter Pitch Deck Text
            original_analysis: Ursprüngliche Analyse (optional, verwendet letzte aus Historie)
            max_tokens: Maximale Anzahl von Tokens

        Returns:
            Dictionary mit Iterations-Ergebnissen
        """
        # Verwende letzte Analyse aus Historie wenn nicht angegeben
        if original_analysis is None:
            if not self.analysis_history:
                raise ValueError(
                    "Keine vorherige Analyse gefunden. "
                    "Führe zuerst eine initiale Analyse durch."
                )
            original_analysis = self.analysis_history[-1]["analysis"]

        prompt = get_iteration_prompt(
            str(original_analysis),
            updated_pitch_deck
        )

        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            response_text = message.content[0].text
            iteration_result = extract_json_from_response(response_text)

            # Speichere in Historie
            iteration_number = len([h for h in self.analysis_history if h["type"] == "iteration"]) + 1
            iteration_result["iteration_number"] = iteration_number

            self.analysis_history.append({
                "type": "iteration",
                "iteration_number": iteration_number,
                "timestamp": message.id,
                "result": iteration_result,
                "pitch_deck_content": updated_pitch_deck
            })

            return iteration_result

        except Exception as e:
            raise Exception(f"Fehler bei der Iteration: {str(e)}")

    def get_history(self) -> list:
        """Gibt die komplette Analyse-Historie zurück."""
        return self.analysis_history

    def get_latest_analysis(self) -> Optional[Dict[str, Any]]:
        """Gibt die letzte Analyse zurück."""
        if not self.analysis_history:
            return None
        return self.analysis_history[-1]

    def get_progress_summary(self) -> Optional[Dict[str, Any]]:
        """
        Gibt eine Zusammenfassung des Fortschritts über alle Iterationen.

        Returns:
            Dictionary mit Progress-Metriken oder None
        """
        if len(self.analysis_history) < 2:
            return None

        # Finde erste Analyse
        first_analysis = next(
            (h for h in self.analysis_history if h["type"] == "initial_analysis"),
            None
        )

        # Finde letzte Iteration
        iterations = [h for h in self.analysis_history if h["type"] == "iteration"]
        last_iteration = iterations[-1] if iterations else None

        if not first_analysis or not last_iteration:
            return None

        first_score = first_analysis["analysis"]["overall_score"]
        current_score = last_iteration["result"]["current_score"]

        return {
            "total_iterations": len(iterations),
            "first_score": first_score,
            "current_score": current_score,
            "total_improvement": current_score - first_score,
            "investor_readiness": last_iteration["result"]["investor_readiness"],
            "iterations_history": [
                {
                    "iteration": i + 1,
                    "score": it["result"]["current_score"]
                }
                for i, it in enumerate(iterations)
            ]
        }
