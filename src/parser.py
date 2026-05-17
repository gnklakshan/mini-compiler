from src.lexer import Token, TOKEN_NUMBER, TOKEN_IDENT, TOKEN_ASSIGN, TOKEN_OP, TOKEN_EOF


class ParseError(Exception):
    pass


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos    = 0

    # ── helpers ───────────────────────────────────────────────────────────────

    def _current(self) -> Token:
        return self.tokens[self.pos]

    def _eat(self, expected_type: str) -> str:
        tok = self._current()
        if tok.type != expected_type:
            raise ParseError(
                f"Expected {expected_type} but got {tok.type}({tok.value!r})"
                + (f" on line {tok.line_num}" if tok.line_num else "")
            )
        self.pos += 1
        return tok.value

    # ── grammar rules ─────────────────────────────────────────────────────────

    def parse_statement(self):
        """statement → IDENT '=' expression"""
        name = self._eat(TOKEN_IDENT)
        self._eat(TOKEN_ASSIGN)
        expr = self._parse_expression()

        # Make sure we consumed the whole line
        if self._current().type != TOKEN_EOF:
            tok = self._current()
            raise ParseError(
                f"Unexpected token {tok.type}({tok.value!r}) after expression"
            )
        return ('assign', name, expr)

    def _parse_expression(self):
        """expression → term ( ('+' | '-') term )*"""
        node = self._parse_term()
        while (
            self._current().type == TOKEN_OP
            and self._current().value in ('+', '-')
        ):
            op    = self._eat(TOKEN_OP)
            right = self._parse_term()
            node  = ('binop', op, node, right)
        return node

    def _parse_term(self):
        """term → factor ( ('*' | '/') factor )*"""
        node = self._parse_factor()
        while (
            self._current().type == TOKEN_OP
            and self._current().value in ('*', '/')
        ):
            op    = self._eat(TOKEN_OP)
            right = self._parse_factor()
            node  = ('binop', op, node, right)
        return node

    def _parse_factor(self):
        """factor → NUMBER | IDENT"""
        tok = self._current()
        if tok.type == TOKEN_NUMBER:
            self._eat(TOKEN_NUMBER)
            return ('num', tok.value)
        if tok.type == TOKEN_IDENT:
            self._eat(TOKEN_IDENT)
            return ('var', tok.value)
        raise ParseError(
            f"Expected a number or identifier, got {tok.type}({tok.value!r})"
        )


# ── utility: pretty-print an AST ──────────────────────────────────────────────

def ast_to_str(node, indent: int = 0) -> str:
    pad = "  " * indent
    if node[0] == 'num':
        return f"{pad}num({node[1]})"
    if node[0] == 'var':
        return f"{pad}var({node[1]})"
    if node[0] == 'binop':
        _, op, left, right = node
        return (
            f"{pad}binop({op})\n"
            f"{ast_to_str(left,  indent + 1)}\n"
            f"{ast_to_str(right, indent + 1)}"
        )
    if node[0] == 'assign':
        _, name, expr = node
        return f"{pad}assign → {name}\n{ast_to_str(expr, indent + 1)}"
    return f"{pad}unknown({node})"

