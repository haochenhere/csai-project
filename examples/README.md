# Run the examples

Every activity in the study guide that uses a program points to a file in this folder. Python 3 is the only requirement (free from https://www.python.org/downloads/); no packages, accounts or internet connection are needed. Run each command from the extracted source folder, not from inside examples/. On Windows, type `py -3` in place of `python3`.

| File | Guide activity | Command or use |
|---|---|---|
| my_computer.py | Lab 1, §1.1 | `python3 examples/my_computer.py` lists your CPU, RAM, storage and operating system |
| lmc_add.txt | Lab 2, §1.2 | Paste into the Little Man Computer (https://peterhigginson.co.uk/lmc/) or the LMC panel of DLLM_Interactive_Study_Guide.html |
| room_status.py | Try it, §1.3 | `python3 examples/room_status.py unknown` (then closed, open, maybe) |
| study_space_adviser.py | Activities A, B and F, §§1.4–2.6 | `python3 examples/study_space_adviser.py` runs four prepared cases; add input names for your own case, for example `quiet power closed_A quiet_A power_A` |
| boundary_demo.py, seat_check.py | Worked example and Try it, §1.5 | `python3 examples/seat_check.py`, then edit accept() and run it again |
| room_rules.pl | Lab 3, §§2.1–2.3 | Paste into SWISH (https://swish.swi-prolog.org) and run the six queries listed in the file |
| truth_table.py | Activity C, §2.2 | `python3 examples/truth_table.py` |
| search_demo.py | Try it, §2.4 | `python3 examples/search_demo.py` (BFS) or `python3 examples/search_demo.py dfs` |
| plan_checker.py | Activity E, §2.5 | `python3 examples/plan_checker.py --without socket_working walk plug` |
| eliza_mini.py | Lab 4, §2.8 | `python3 examples/eliza_mini.py` to chat (type bye to stop), or give sentences in quotes |

Captured outputs for every program are in examples/outputs/ (and observed-output.txt, boundary-output.txt), so each activity can be checked without running anything. To check that every program still gives the results printed in the guide and the test bank, run `python3 -m unittest discover -s tests -v`.

These are fictional teaching models: the adviser does not book real rooms, and the mini ELIZA has only four rules.
