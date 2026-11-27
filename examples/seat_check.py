"""Activity D (guide section 1.5): find and fix a boundary bug. Python 3, no packages.

Requirement: accept a whole number of seats from 1 to 4 inclusive; reject every other integer.
1. Run:  python3 examples/seat_check.py
2. Read the FAIL line, then fix the condition in accept().
3. Run again. All four tests should pass (a regression check).
"""


def accept(seats):
    return 0 <= seats <= 4      # <-- the condition under test


# (input, expected result) written from the requirement BEFORE running the program
TESTS = [
    (0, False),   # just below the range
    (1, True),    # lower boundary
    (4, True),    # upper boundary
    (5, False),   # just above the range
]


def main():
    failures = 0
    for seats, expected in TESTS:
        actual = accept(seats)
        status = "PASS" if actual == expected else "FAIL"
        failures += status == "FAIL"
        print(f"seats={seats}  expected={str(expected):5}  actual={str(actual):5}  {status}")
    if failures:
        print(f"{failures} test(s) failed. Compare expected and actual, then fix accept().")
    else:
        print("All tests pass.")


if __name__ == "__main__":
    main()
