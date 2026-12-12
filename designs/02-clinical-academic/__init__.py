"""Стиль 02-clinical-academic — строгий медицинский и клинико-академический стиль (NEJM × Anthropic)."""

from .kit import create_deck, style_footer, style_kicker, style_title
from .theme import PALETTE, THEME

__all__ = ["PALETTE", "THEME", "create_deck", "style_footer", "style_kicker", "style_title"]
