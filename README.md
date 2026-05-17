# Mini Compiler (Lexer → Parser → Symbol Table → 3-Address Code)

A small educational compiler pipeline (written in Python) for a tiny assignment language. It tokenizes a line, parses it into an AST, tracks declared variables in a symbol table, and generates **three-address / intermediate code**.

## What it supports

- Statements: `IDENT = expression`
- Expressions: identifiers and numeric literals with `+ - * /`
- Operator precedence: `*` and `/` bind tighter than `+` and `-`
- Two-pass compilation: first pass declares all LHS variables (so forward references are allowed)
- Intermediate code generation (temporaries like `t1`, `t2`, …)

## Grammar (informal)

```
statement   → IDENT '=' expression
expression  → term (('+' | '-') term)*
term        → factor (('*' | '/') factor)*
factor      → NUMBER | IDENT
```

## Project layout

- `compiler.py` — CLI entry point + pipeline runner
- `src/lexer.py` — tokenizer
- `src/parser.py` — recursive descent parser + AST pretty printer
- `src/symbol_table.py` — symbol table implementation
- `src/codegen.py` — three-address code generator
- `test_cases.py` — simple runnable test suite (prints results)
- `sample.txt` — sample input program

## Quick start

Run the built-in demo:

```bash
python compiler.py
```

Compile a file:

```bash
python compiler.py sample.txt
```

Verbose mode (prints tokens + AST):

```bash
python compiler.py sample.txt --verbose
```

Run the included test cases:

```bash
python test_cases.py
```

## Example input

```txt
a = 5
b = 10
c = a + b * 2
```

## Output

The compiler prints:

- a per-line breakdown (lexer → parser → codegen)
- the final symbol table
- the generated intermediate code

