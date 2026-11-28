# Calculadora Croissant — 2023 vs. 2026 Time Capsule

Preserves my very first Python GUI project — **"Una calculadora to' guapa"** (built in 1.5 days during Rodrigo Montemayor's Python course on Domestika in 2023) — side by side with a clean 2026 refactor.

## 2023 vs. 2026 Side-by-Side

| Area | `v1_2023_domestika` (2023 Time Capsule) | `v2_2026_refactor` (2026 Refactor) |
|---|---|---|
| **Expression Evaluation** | Raw `eval(croissant)` guarded only by disabling the entry box | Zero-dependency **`ast.parse(..., mode="eval")` whitelist** (`evaluator.py`) blocking arbitrary code execution |
| **Division & Decimals** | `int(eval(...))` silently truncated `5 / 2 -> 2`; `/` button mislabeled `%` | True floats, decimal point `.`, clean integer/float formatting (`0.1 + 0.2 -> "0.3"`), `÷` label |
| **Architecture & State** | Module-level `global` variables (`croissant`, `obtention`, `recuerdame`, unused `counter`) + bare `except:` | Self-contained `CalculadoraCroissantApp(ctk.CTk)` class with explicit `ZeroDivisionError` & `ValueError` handling |
| **UI & UX** | 19 copy-pasted `.place(x=..., y=...)` calls + `ANS` appended without clearing display (`recuerdame == 0` broken) | Declarative `BUTTON_GRID`, `CalculatorState` Casio-style single-slot `ANS` (`0` works, `(-5)` parenthesizes negatives, `2 ANS -> 2*ANS`, `AC` keeps `ANS`), keyboard bindings |
| **Easter Egg (`;)` button)** | 4 repetitive `if disposable == ...` branches | Preserved identically via `random.choice(EASTER_EGG_MESSAGES)` |
| **Testing** | Manual clicking (`Prealpha -> Beta -> v1.0.1`) | Automated `unittest` suite (`tests/test_evaluator.py`) covering math, Casio `ANS` state, edge cases & code-injection rejection |

## Quick Start

```bash
pip install -r requirements.txt

# Run the 2026 refactored version
python v2_2026_refactor/calculadora_croissant_v2.py

# Run the preserved 2023 original
python v1_2023_domestika/calculadora_croissant_v1.py

# Run unit tests (stdlib only, no GUI required)
python -m unittest discover -s tests -v
```
