"""Guide section 2.5: check a plan step by step. Python 3, no packages.

    python3 examples/plan_checker.py walk plug
    python3 examples/plan_checker.py plug walk
    python3 examples/plan_checker.py --without socket_working walk plug
"""
import sys

ACTIONS = {
    "walk": {"needs": {"at_entrance", "desk_free"}, "adds": {"at_desk"}, "removes": {"at_entrance"}},
    "plug": {"needs": {"at_desk", "socket_working"}, "adds": {"laptop_plugged"}, "removes": set()},
}
START = {"at_entrance", "desk_free", "socket_working"}
GOAL = {"laptop_plugged"}


def check(plan, start):
    state = set(start)
    print("Start:", ", ".join(sorted(state)))
    for step, name in enumerate(plan, 1):
        action = ACTIONS[name]
        missing = action["needs"] - state
        if missing:
            print(f"Step {step}: {name} cannot run. Missing precondition: {', '.join(sorted(missing))}")
            return False
        state = (state - action["removes"]) | action["adds"]
        print(f"Step {step}: {name} runs. State: {', '.join(sorted(state))}")
    reached = GOAL <= state
    print("Goal reached." if reached else "Plan finished, but the goal is not reached.")
    return reached


if __name__ == "__main__":
    args = sys.argv[1:]; start = set(START)
    while args[:1] == ["--without"]:
        start.discard(args[1]); args = args[2:]
    unknown = [a for a in args if a not in ACTIONS]
    if unknown or not args:
        sys.exit("Give actions from: " + ", ".join(ACTIONS) + "   e.g. python3 examples/plan_checker.py walk plug")
    check(args, start)
