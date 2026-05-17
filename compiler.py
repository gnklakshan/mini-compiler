"""
    python compiler.py                  # runs the built-in demo program
    python compiler.py myfile.txt       # compiles a source file
"""

import sys

from src.lexer        import tokenize, LexError
from src.parser       import Parser, ParseError, ast_to_str
from src.symbol_table import SymbolTable, SymbolError
from src.codegen      import CodeGenerator, CodeGenError


# ── compiler pipeline ─────────────────────────────────────────────────────────

def compile_source(source: str, verbose: bool = False) -> bool:
    """
    Compile *source* (multi-line string of assignment statements).
    Returns True on success, False if any error was encountered.
    """
    lines = [l.strip() for l in source.splitlines() if l.strip()]

    symbol_table = SymbolTable()
    codegen      = CodeGenerator(symbol_table)

    print("=" * 50)
    print("MINI COMPILER — starting compilation")
    print("=" * 50)

    # ── Pass 1: declare all LHS variables (forward reference support) ─────────
    for line_num, line in enumerate(lines, 1):
        try:
            tokens = tokenize(line, line_num=line_num)
            ast    = Parser(tokens).parse_statement()
            var_name = ast[1]
            symbol_table.declare(var_name)
        except (LexError, ParseError) as e:
            print(f"\n[ERROR] Line {line_num}: {e}")
            return False

    # ── Pass 2: full compilation ───────────────────────────────────────────────
    for line_num, line in enumerate(lines, 1):
        print(f"\n{'─'*40}")
        print(f"Line {line_num}: {line!r}")

        # Stage 1 — Lexical analysis
        try:
            tokens = tokenize(line, line_num=line_num)
        except LexError as e:
            print(f"  [LEXER ERROR] {e}")
            return False

        if verbose:
            print("  Tokens :", tokens)

        # Stage 2 — Syntax analysis
        try:
            ast = Parser(tokens).parse_statement()
        except ParseError as e:
            print(f"  [PARSER ERROR] {e}")
            return False

        if verbose:
            print("  AST    :")
            for ln in ast_to_str(ast).splitlines():
                print(f"    {ln}")

        # Stage 3 — Symbol table (value update if simple constant)
        var_name = ast[1]
        print(f"  → '{var_name}' recorded in symbol table")

        # Stage 4 — Code generation
        try:
            codegen.generate(ast)
        except (CodeGenError, SymbolError) as e:
            print(f"  [CODEGEN ERROR] {e}")
            return False

    # ── Final output ──────────────────────────────────────────────────────────
    print(f"\n{'='*50}")
    print("COMPILATION SUCCESSFUL")
    print(f"{'='*50}\n")

    symbol_table.display()
    print()
    codegen.display()
    return True


# ── CLI / demo ────────────────────────────────────────────────────────────────

DEMO_SOURCE = """\
a = 5
b = 10
c = a + b * 2
"""

def main():
    if len(sys.argv) > 1:
        path = sys.argv[1]
        try:
            with open(path) as f:
                source = f.read()
        except FileNotFoundError:
            print(f"Error: file '{path}' not found.")
            sys.exit(1)
    else:
        print("No source file provided — running built-in demo.\n")
        source = DEMO_SOURCE

    verbose = "--verbose" in sys.argv or "-v" in sys.argv
    success = compile_source(source, verbose=verbose)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()