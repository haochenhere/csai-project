"""Guide section 1.3: the three-branch room-status algorithm as a real Python program. Python 3, no packages.

    python3 examples/room_status.py unknown
    python3 examples/room_status.py closed
    python3 examples/room_status.py open

Predict each message before you run it. Then try a word the program does not expect, such as maybe.
"""
import sys

status = sys.argv[1] if len(sys.argv) > 1 else "unknown"

if status == "unknown":
    print("Is the room open?")
elif status == "closed":
    print("Do not recommend this room.")
else:
    print("Offer the open room as a candidate.")
