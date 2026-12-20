"""Поднимает корень проекта (te15) в sys.path.

Без этого `from at15.pages... import ...` работает только при запуске из PyCharm,
который сам добавляет content root в sys.path. При обычном запуске

    cd at15/tests
    python -m pytest

pytest добавляет в sys.path только папку с тестами, и импорт `at15` падает
с ModuleNotFoundError.
"""
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
