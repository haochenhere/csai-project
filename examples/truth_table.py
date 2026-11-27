"""Guide section 2.2: truth tables for AND, inclusive OR, NOT and IF A THEN B. Python 3, no packages."""


def implies(a, b):
    """IF A THEN B as a logic formula: false only when A is true and B is false."""
    return (not a) or b


def tf(value):
    return "T" if value else "F"


print("A  B | A AND B | A OR B | NOT A | IF A THEN B")
for a in (True, False):
    for b in (True, False):
        print(f"{tf(a)}  {tf(b)} |    {tf(a and b)}    |   {tf(a or b)}    |   {tf(not a)}   |      {tf(implies(a, b))}")
