# calculadora-croissant

## About

`calculadora-croissant` pairs a 2023 Tkinter desktop calculator capstone with a 2026 object-oriented refactor built around a zero-dependency `ast.parse` expression evaluator and Casio-style `ANS` memory.

## Features

- **Safe AST Evaluation:** Replaces unsafe `eval` calls with an explicit `ast.parse` whitelist supporting arithmetic operators and unary signs.
- **Stateful `ANS` Memory:** Preserves the last valid result across sequential evaluations.
- **Verified Refactor:** Covered by 10 unit tests in `tests/test_evaluator.py` and GitHub Actions CI.

## How to Use

### Run Tests

```bash
python -m unittest discover -s tests -v
```
