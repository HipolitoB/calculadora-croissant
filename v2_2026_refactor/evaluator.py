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
