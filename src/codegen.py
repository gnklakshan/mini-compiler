from src.symbol_table import SymbolTable, SymbolError


class CodeGenError(Exception):
    pass


class Instruction:
    """Represents one line of three-address code."""

    def __init__(self, result: str, op: str = None, arg1: str = None, arg2: str = None):
        self.result = result   # left-hand side
        self.op     = op       # operator, or None for a copy
        self.arg1   = arg1     # first operand
        self.arg2   = arg2     # second operand (None for copies)

    def __str__(self):
        if self.op and self.arg2 is not None:
            return f"{self.result} = {self.arg1} {self.op} {self.arg2}"
        else:
            return f"{self.result} = {self.arg1}"

    def __repr__(self):
        return f"Instruction({self!s})"


class CodeGenerator:
    def __init__(self, symbol_table: SymbolTable):
        self.sym   = symbol_table
        self.code: list[Instruction] = []
        self._temp_count = 0

    # ── helpers ───────────────────────────────────────────────────────────────

    def _new_temp(self) -> str:
        self._temp_count += 1
        return f"t{self._temp_count}"

    def _emit(self, result, op=None, arg1=None, arg2=None) -> Instruction:
        instr = Instruction(result, op=op, arg1=arg1, arg2=arg2)
        self.code.append(instr)
        return instr

    # ── AST walker ────────────────────────────────────────────────────────────

    def generate(self, node) -> str:
        """
        Recursively generate code for *node*.
        Returns the name of the variable/temp that holds the result.
        """
        kind = node[0]

        if kind == 'num':
            return node[1]                          # literal → use value directly

        elif kind == 'var':
            name = node[1]
            if not self.sym.is_declared(name):
                raise CodeGenError(f"Undeclared variable '{name}' used in expression.")
            return name

        elif kind == 'binop':
            _, op, left_node, right_node = node
            left  = self.generate(left_node)
            right = self.generate(right_node)
            temp  = self._new_temp()
            self._emit(temp, op=op, arg1=left, arg2=right)
            return temp

        elif kind == 'assign':
            _, var_name, expr_node = node

            # Simple constant assignment: a = 5
            if expr_node[0] == 'num':
                self._emit(var_name, arg1=expr_node[1])
                self.sym.set_value(var_name, _try_parse_number(expr_node[1]))
                return var_name

            # Complex expression
            result = self.generate(expr_node)
            self._emit(var_name, arg1=result)
            return var_name

        else:
            raise CodeGenError(f"Unknown AST node type: '{kind}'")

    # ── display ───────────────────────────────────────────────────────────────

    def display(self):
        print("Intermediate Code:")
        if not self.code:
            print("  (none)")
        for instr in self.code:
            print(f"  {instr}")


def _try_parse_number(s: str):
    """Try to convert string s to int or float; return None on failure."""
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            return None

