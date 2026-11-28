"""Unit tests for the safe AST arithmetic evaluator in Calculadora Croissant v2."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

V2_DIR = Path(__file__).resolve().parent.parent / "v2_2026_refactor"
sys.path.insert(0, str(V2_DIR))

from evaluator import CalculatorState, format_result, safe_eval  # noqa: E402


class TestSafeEvaluator(unittest.TestCase):
    def test_basic_arithmetic_and_precedence(self) -> None:
        self.assertEqual(safe_eval("2 + 3 * 4"), 14)
        self.assertEqual(safe_eval("(2 + 3) * 4"), 20)
        self.assertEqual(safe_eval("-5 + 12"), 7)

    def test_float_division_fixes_2023_int_truncation(self) -> None:
        result = safe_eval("5 / 2")
        self.assertEqual(result, 2.5)
        self.assertEqual(format_result(result), "2.5")

    def test_decimal_noise_cleanup(self) -> None:
        result = safe_eval("0.1 + 0.2")
        self.assertEqual(format_result(result), "0.3")
        self.assertEqual(format_result(safe_eval("8 / 2")), "4")

    def test_zero_division_raises_explicitly(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            safe_eval("10 / 0")
        with self.assertRaises(ZeroDivisionError):
            safe_eval("10 % (3 - 3)")

    def test_malformed_syntax_rejected(self) -> None:
        for bad in ("", "   ", "2 +", "((1+2)", "10 ** 5000"):
            with self.subTest(expr=bad):
                with self.assertRaises(ValueError):
                    safe_eval(bad)

    def test_code_injection_attempts_rejected(self) -> None:
        payloads = (
            "__import__('os').system('echo pwned')",
            "open('secret.txt').read()",
            "[x for x in range(10)]",
            "True + 1",
            "abs(-5)",
        )
        for payload in payloads:
            with self.subTest(payload=payload):
                with self.assertRaises(ValueError):
                    safe_eval(payload)


class TestCasioCalculatorState(unittest.TestCase):
    def _press(self, calc: CalculatorState, *actions: str) -> str:
        out = ""
        for act in actions:
            out = calc.handle_action(act)
        return out

    def test_ans_before_calculation_and_with_zero_result(self) -> None:
        calc = CalculatorState()
        self.assertEqual(self._press(calc, "2", "+", "answer"), "2+")
        calc = CalculatorState()
        self.assertEqual(self._press(calc, "5", "-", "5", "equals"), "0")
        self.assertEqual(self._press(calc, "3", "+", "answer"), "3+0")
        self.assertEqual(self._press(calc, "equals"), "3")

    def test_negative_ans_after_operator_and_implicit_multiply(self) -> None:
        calc = CalculatorState()
        self.assertEqual(self._press(calc, "0", "-", "5", "equals"), "-5")
        # 3 - ANS -> 3-(-5) = 8 (avoids ambiguous 3--5)
        self.assertEqual(self._press(calc, "3", "-", "answer"), "3-(-5)")
        self.assertEqual(self._press(calc, "equals"), "8")

        # Refresh ANS back to -5, then 2 ANS -> 2*(-5) = -10
        self.assertEqual(self._press(calc, "0", "-", "5", "equals"), "-5")
        self.assertEqual(self._press(calc, "2", "answer"), "2*(-5)")
        self.assertEqual(self._press(calc, "equals"), "-10")

    def test_positive_ans_implicit_multiply_and_just_evaluated_flow(self) -> None:
        calc = CalculatorState()
        self.assertEqual(self._press(calc, "2", "+", "3", "equals"), "5")
        # Operator after "=" chains on result; digit after "=" starts fresh
        self.assertEqual(self._press(calc, "+", "1", "equals"), "6")
        self.assertEqual(self._press(calc, "4", "answer"), "4*6")
        self.assertEqual(self._press(calc, "equals"), "24")

    def test_ac_preserves_last_answer_like_casio(self) -> None:
        calc = CalculatorState()
        self.assertEqual(self._press(calc, "9", "*", "2", "equals"), "18")
        self.assertEqual(self._press(calc, "clear"), "")
        self.assertEqual(self._press(calc, "answer", "+", "2", "equals"), "20")


if __name__ == "__main__":
    unittest.main()
