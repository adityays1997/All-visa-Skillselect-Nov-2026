"""SkillSelect Expression of Interest (EOI) data for every visa subclass."""

from .load import BUSINESS, DATA_RAW, SKILLED, VISA_CODES, latest_month, list_tables, load_table

__all__ = ["load_table", "list_tables", "latest_month", "DATA_RAW", "VISA_CODES", "SKILLED", "BUSINESS"]
__version__ = "0.1.0"
