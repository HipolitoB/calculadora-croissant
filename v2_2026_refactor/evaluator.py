"""Safe AST-based arithmetic expression evaluator for Calculadora Croissant v2."""

from __future__ import annotations

import ast
import math
import operator
from typing import Callable

_BINARY_OPS: dict[type[ast.operator], Callable[[float, float], float]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY_OPS: dict[type[ast.unaryop], Callable[[float], float]] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

MAX_EXPONENT = 1000
MAX_EXPR_LENGTH = 256


def _eval_node(node: ast.AST) -> float:
    """Recursively evaluate a whitelisted arithmetic AST node."""
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)

    if isinstance(node, ast.Constant):
        # bool subclasses int in Python; reject booleans explicitly
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise ValueError(f"Unsupported constant: {node.value!r}")
        return node.value

    if isinstance(node, ast.UnaryOp):
        op_fn = _UNARY_OPS.get(type(node.op))
        if op_fn is None:
            raise ValueError(f"Unsupported unary operator: {type(node.op).__name__}")
        return op_fn(_eval_node(node.operand))

    if isinstance(node, ast.BinOp):
        op_fn = _BINARY_OPS.get(type(node.op))
        if op_fn is None:
            raise ValueError(f"Unsupported binary operator: {type(node.op).__name__}")
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        if isinstance(node.op, (ast.Div, ast.Mod)) and right == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        if isinstance(node.op, ast.Pow) and abs(right) > MAX_EXPONENT:
            raise ValueError("Exponent exceeds safe limit")
        result = op_fn(left, right)
        if isinstance(result, complex) or (isinstance(result, float) and not math.isfinite(result)):
            raise ValueError("Result is not a finite real number")
        return result

    raise ValueError(f"Disallowed expression node: {type(node).__name__}")


def safe_eval(expression: str) -> int | float:
    """Safely evaluate an arithmetic expression without Python eval().

    Supports +, -, *, /, %, **, parentheses, integers, decimals, and unary +/-.
    Raises ZeroDivisionError on division/modulo by zero, and ValueError for
    empty strings, malformed syntax, or any non-arithmetic AST nodes.
    """
    cleaned = expression.strip()
    if not cleaned:
        raise ValueError("Empty expression")
    if len(cleaned) > MAX_EXPR_LENGTH:
        raise ValueError("Expression exceeds maximum length")

    try:
        tree = ast.parse(cleaned, mode="eval")
    except SyntaxError as exc:
        raise ValueError("Invalid arithmetic syntax") from exc

    return _eval_node(tree)


def format_result(value: int | float) -> str:
    """Format a numeric result cleanly for calculator display."""
    if isinstance(value, int):
        return str(value)
    if value.is_integer():
        return str(int(value))
    # Round IEEE-754 representation artifacts (e.g. 0.1 + 0.2 -> 0.3)
    rounded = round(value, 10)
    if float(rounded).is_integer():
        return str(int(rounded))
    return f"{rounded:g}"


OPERATORS: frozenset[str] = frozenset({"+", "-", "*", "/"})


class CalculatorState:
    """Headless Casio-style state machine with single-slot ANS memory."""

    def __init__(self) -> None:
        self.expression: str = ""
        self.display_text: str = ""
        self.last_answer: str | None = None
        self.showing_status: bool = False
        self.just_evaluated: bool = False

    def handle_action(
        self,
        action: str,
        easter_egg_picker: Callable[[], str] | None = None,
    ) -> str:
        """Process a calculator button or key action and return the display string."""
        if action == "clear":
            self.expression = ""
            self.showing_status = False
            self.just_evaluated = False
            self.display_text = ""
            return self.display_text

        if action == "backspace":
            if self.showing_status:
                self.expression = ""
                self.showing_status = False
            else:
                self.expression = self.expression[:-1]
            self.just_evaluated = False
            self.display_text = self.expression
            return self.display_text

        if action == "answer":
            if self.last_answer is None:
                return self.display_text
            if self.showing_status or self.just_evaluated or not self.expression:
                self.expression = self.last_answer
                self.showing_status = False
                self.just_evaluated = False
            else:
                ans_token = f"({self.last_answer})" if self.last_answer.startswith("-") else self.last_answer
                if self.expression[-1].isdigit() or self.expression[-1] in ").":
                    self.expression += f"*{ans_token}"
                else:
                    self.expression += ans_token
            self.display_text = self.expression
            return self.display_text

        if action == "easter_egg":
            self.expression = ""
            self.showing_status = True
            self.just_evaluated = False
            self.display_text = easter_egg_picker() if easter_egg_picker else "Muchas gracias por estar aqui :D"
            return self.display_text

        if action == "equals":
            if not self.expression:
                return self.display_text
            try:
                value = safe_eval(self.expression)
                formatted = format_result(value)
                self.last_answer = formatted
                self.expression = formatted
                self.showing_status = False
                self.just_evaluated = True
                self.display_text = formatted
            except ZeroDivisionError:
                self.expression = ""
                self.showing_status = True
                self.just_evaluated = False
                self.display_text = "DIV BY ZERO"
            except ValueError:
                self.expression = ""
                self.showing_status = True
                self.just_evaluated = False
                self.display_text = "INVALID SYNTAX"
            return self.display_text

        # Digit, decimal point, parenthesis, or binary/unary operator
        if self.showing_status:
            self.expression = ""
            self.showing_status = False
        elif self.just_evaluated and action not in OPERATORS:
            self.expression = ""

        self.just_evaluated = False
        self.expression += action
        self.display_text = self.expression
        return self.display_text
