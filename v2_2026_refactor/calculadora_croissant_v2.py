"""Calculadora Croissant v2.0 — 2026 OOP & Safe AST Refactor.

Replaces eval(), global variables, copy-pasted placement, and integer truncation
from the 2023 Domestika original while keeping the dark aesthetic and `;)` Easter egg.
"""

from __future__ import annotations

import random

import customtkinter as ctk

from evaluator import format_result, safe_eval

EASTER_EGG_MESSAGES: tuple[str, ...] = (
    "ESTA MUY CERCA",
    "NOS ESTA ACECHANDO",
    "EL NOS ESTA VIENDO",
    "Muchas gracias por estar aqui :D",
)

# Declarative button layout: (label, token_or_action, style)
BUTTON_GRID: list[list[tuple[str, str, str]]] = [
    [("AC", "clear", "accent"), ("DEL", "backspace", "accent"), ("(", "(", "op"), (")", ")", "op")],
    [("7", "7", "num"), ("8", "8", "num"), ("9", "9", "num"), ("÷", "/", "op")],
    [("4", "4", "num"), ("5", "5", "num"), ("6", "6", "num"), ("×", "*", "op")],
    [("1", "1", "num"), ("2", "2", "num"), ("3", "3", "num"), ("-", "-", "op")],
    [("0", "0", "num"), (".", ".", "num"), ("ANS", "answer", "accent"), ("+", "+", "op")],
    [(";)", "easter_egg", "accent"), ("=", "equals", "equals")],
]

COLOR_THEMES: dict[str, tuple[str, str]] = {
    "num": ("#3A3A3C", "#48484A"),
    "op": ("#505054", "#636366"),
    "accent": ("#E67E22", "#D35400"),
    "equals": ("#F39C12", "#E67E22"),
}


class CalculadoraCroissantApp(ctk.CTk):
    """Modernized 2026 version of the 2023 Domestika 'Croissant' calculator."""

    def __init__(self) -> None:
        super().__init__()
        ctk.set_appearance_mode("dark")
        self.title("Calculadora Croissant v2.0 (2023 -> 2026 Time Capsule)")
        self.geometry("420x560")
        self.resizable(False, False)

        self.expression: str = ""
        self.last_answer: str | None = None
        self.showing_status: bool = False

        self._build_ui()
        self._bind_keys()

    def _build_ui(self) -> None:
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)

        self.display = ctk.CTkEntry(
            self,
            state="disabled",
            height=78,
            font=("Arial", 30, "bold"),
            corner_radius=14,
            justify="right",
        )
        self.display.grid(row=0, column=0, columnspan=4, padx=16, pady=(18, 12), sticky="ew")

        for row_idx, row_buttons in enumerate(BUTTON_GRID, start=1):
            self.grid_rowconfigure(row_idx, weight=1)
            for col_idx, (label, action, style) in enumerate(row_buttons):
                fg_color, hover_color = COLOR_THEMES[style]
                colspan = 3 if action == "equals" else 1
                grid_col = 1 if action == "equals" else col_idx

                btn = ctk.CTkButton(
                    self,
                    text=label,
                    height=68,
                    font=("Arial", 24, "bold"),
                    corner_radius=12,
                    fg_color=fg_color,
                    hover_color=hover_color,
                    command=lambda act=action: self.handle_action(act),
                )
                btn.grid(
                    row=row_idx,
                    column=grid_col,
                    columnspan=colspan,
                    padx=6,
                    pady=6,
                    sticky="nsew",
                )

    def _bind_keys(self) -> None:
        for ch in "0123456789.+-*/()":
            self.bind(ch, lambda _evt, token=ch: self.handle_action(token))
        self.bind("<Return>", lambda _evt: self.handle_action("equals"))
        self.bind("<KP_Enter>", lambda _evt: self.handle_action("equals"))
        self.bind("<BackSpace>", lambda _evt: self.handle_action("backspace"))
        self.bind("<Escape>", lambda _evt: self.handle_action("clear"))

    def _set_display(self, text: str) -> None:
        self.display.configure(state="normal")
        self.display.delete(0, "end")
        self.display.insert(0, text)
        self.display.configure(state="disabled")

    def handle_action(self, action: str) -> None:
        """Dispatch button presses and keyboard shortcuts without globals."""
        if action == "clear":
            self.expression = ""
            self.showing_status = False
            self._set_display("")
            return

        if action == "backspace":
            if self.showing_status:
                self.expression = ""
                self.showing_status = False
            else:
                self.expression = self.expression[:-1]
            self._set_display(self.expression)
            return

        if action == "answer":
            if self.last_answer is None:
                return
            if self.showing_status:
                self.expression = ""
                self.showing_status = False
            self.expression += self.last_answer
            self._set_display(self.expression)
            return

        if action == "easter_egg":
            self.expression = ""
            self.showing_status = True
            self._set_display(random.choice(EASTER_EGG_MESSAGES))
            return

        if action == "equals":
            if not self.expression:
                return
            try:
                value = safe_eval(self.expression)
                formatted = format_result(value)
                self.last_answer = formatted
                self.expression = formatted
                self.showing_status = False
                self._set_display(formatted)
            except ZeroDivisionError:
                self.expression = ""
                self.showing_status = True
                self._set_display("DIV BY ZERO")
            except ValueError:
                self.expression = ""
                self.showing_status = True
                self._set_display("INVALID SYNTAX")
            return

        # Default: append digit/operator token
        if self.showing_status:
            self.expression = ""
            self.showing_status = False
        self.expression += action
        self._set_display(self.expression)


if __name__ == "__main__":
    app = CalculadoraCroissantApp()
    app.mainloop()
