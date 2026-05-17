"""
symbol_table.py — Symbol Table Management
Stores declared variables and (optionally) their computed values.
"""


class SymbolError(Exception):
    pass


class SymbolTable:
    """
    A simple dictionary-backed symbol table.

    Entries
    -------
    Each entry maps  name → {'status': 'declared', 'value': <int|float|None>}
    'value' is None until the variable is assigned a known constant,
    or resolved through constant folding (optional extension).
    """

    def __init__(self):
        self._table: dict[str, dict] = {}

    # ── write operations ──────────────────────────────────────────────────────

    def declare(self, name: str, value=None):
        """Declare a variable, optionally with an initial value."""
        self._table[name] = {'status': 'declared', 'value': value}

    def set_value(self, name: str, value):
        """Update the stored value for an already-declared variable."""
        if name not in self._table:
            raise SymbolError(f"Variable '{name}' not declared.")
        self._table[name]['value'] = value

    # ── read operations ───────────────────────────────────────────────────────

    def lookup(self, name: str) -> dict:
        """Return the entry for *name*, or raise SymbolError if undeclared."""
        if name not in self._table:
            raise SymbolError(f"Undeclared variable '{name}' used before declaration.")
        return self._table[name]

    def is_declared(self, name: str) -> bool:
        return name in self._table

    def get_value(self, name: str):
        """Return the numeric value stored for *name*, or None."""
        return self._table[name]['value'] if name in self._table else None

    def all_names(self) -> list[str]:
        return list(self._table.keys())

    # ── display ───────────────────────────────────────────────────────────────

    def display(self):
        print("Symbol Table:")
        if not self._table:
            print("  (empty)")
            return
        for name, info in self._table.items():
            val_str = f"  value={info['value']}" if info['value'] is not None else ""
            print(f"  {name} : {info['status']}{val_str}")

    def __repr__(self):
        return f"SymbolTable({self._table})"
