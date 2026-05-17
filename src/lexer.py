import re

# Token type constants
TOKEN_NUMBER = 'NUMBER'
TOKEN_IDENT  = 'IDENT'
TOKEN_ASSIGN = 'ASSIGN'
TOKEN_OP     = 'OP'
TOKEN_EOF    = 'EOF'


class Token:
    def __init__(self, type_, value, line_num=None):
        self.type     = type_
        self.value    = value
        self.line_num = line_num

    def __repr__(self):
        return f"Token({self.type}, {self.value!r})"


# Ordered list of (token_type, regex) pairs.
# ASSIGN must come before OP so '=' is not swallowed by a broader rule.
TOKEN_SPEC = [
    (TOKEN_NUMBER, r'\d+(\.\d+)?'),   # integer or float literal
    (TOKEN_IDENT,  r'[A-Za-z_]\w*'),  # identifier
    (TOKEN_ASSIGN, r'='),              # assignment operator
    (TOKEN_OP,     r'[+\-*/]'),        # arithmetic operators
]

MASTER_PATTERN = re.compile(
    '|'.join(f'(?P<{name}>{regex})' for name, regex in TOKEN_SPEC)
)


def tokenize(line: str, line_num: int = None) -> list[Token]:
    """
    Convert one line of source code into a list of Tokens.
    Raises LexError if an unrecognised character is encountered.
    """
    tokens = []
    pos = 0
    line = line.strip()

    while pos < len(line):
        # Skip whitespace
        if line[pos] == ' ':
            pos += 1
            continue

        m = MASTER_PATTERN.match(line, pos)
        if m:
            kind  = m.lastgroup
            value = m.group()
            tokens.append(Token(kind, value, line_num))
            pos += len(value)
        else:
            raise LexError(
                f"Unknown character '{line[pos]}' at position {pos}"
                + (f" (line {line_num})" if line_num else "")
            )

    tokens.append(Token(TOKEN_EOF, None, line_num))
    return tokens


class LexError(Exception):
    pass
