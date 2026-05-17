"""
Run: python test_cases.py
"""

from compiler import compile_source

DIVIDER = "\n" + "=" * 60 + "\n"

test_cases = [
    {
        "title": "Test 1: Simple Constant Assignments",
        "source": """\
x = 3
y = 7
z = 20
"""
    },
    {
        "title": "Test 2: Addition and Subtraction",
        "source": """\
a = 15
b = 5
c = a + b
d = a - b
"""
    },
    {
        "title": "Test 3: Operator Precedence (* before +)",
        "source": """\
a = 5
b = 10
c = a + b * 2
"""
    },
    {
        "title": "Test 4: Chained Operations",
        "source": """\
p = 2
q = 3
r = 4
s = p + q * r - p
"""
    },
    {
        "title": "Test 5: Division and Mixed Operators",
        "source": """\
x = 100
y = 4
z = 3
result = x / y + z * 2
"""
    },
    {
        "title": "Test 6: Float Constants",
        "source": """\
pi = 3
r = 5
area = pi * r * r
"""
    },
    {
        "title": "Test 7: Multiple Dependent Assignments",
        "source": """\
a = 1
b = 2
c = 3
d = a + b
e = d + c
f = d * e
"""
    },
    {
        "title": "Test 8 (ERROR): Undeclared Variable Usage",
        "source": """\
a = 5
c = a + b
"""
    },
    {
        "title": "Test 9 (ERROR): Invalid Syntax",
        "source": """\
a = 5 +
"""
    },
    {
        "title": "Test 10 (ERROR): Unknown Character",
        "source": """\
a = 5 @ 3
"""
    },
]

for tc in test_cases:
    print(DIVIDER)
    print(f"  {tc['title']}")
    print(f"  Source:\n{''.join('    ' + l for l in tc['source'].splitlines(True))}")
    print()
    compile_source(tc['source'])

print(DIVIDER)
print("  All test cases executed.")
print(DIVIDER)