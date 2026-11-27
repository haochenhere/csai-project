"""Checks the outputs that the study guide and test bank describe for every example program."""
import importlib, io, subprocess, sys, unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; EX = ROOT / "examples"
sys.path.insert(0, str(EX)); sys.path.insert(0, str(ROOT / "tests"))


def run(*args):
    return subprocess.run([sys.executable, str(EX / args[0]), *args[1:]], capture_output=True, text=True).stdout


class Examples(unittest.TestCase):
    def test_seat_check_fails_only_at_zero_then_passes_when_fixed(self):
        out = run("seat_check.py")
        self.assertIn("seats=0  expected=False  actual=True   FAIL", out)
        self.assertEqual(out.count("FAIL"), 1)
        sc = importlib.import_module("seat_check")
        sc.accept = lambda seats: 1 <= seats <= 4                 # the repair learners make
        buf = io.StringIO()
        with redirect_stdout(buf): sc.main()
        self.assertIn("All tests pass.", buf.getvalue())

    def test_search_orders_and_paths(self):
        bfs, dfs = run("search_demo.py"), run("search_demo.py", "dfs")
        self.assertIn("Removal order: S, A, B, G", bfs); self.assertIn("Path found:    S -> A -> G", bfs)
        self.assertIn("Removal order: S, B, C, G", dfs); self.assertIn("Path found:    S -> B -> C -> G", dfs)

    def test_plans(self):
        self.assertIn("Goal reached.", run("plan_checker.py", "walk", "plug"))
        self.assertIn("plug cannot run. Missing precondition: at_desk", run("plan_checker.py", "plug", "walk"))
        out = run("plan_checker.py", "--without", "socket_working", "walk", "plug")
        self.assertIn("Step 1: walk runs", out); self.assertIn("Missing precondition: socket_working", out)

    def test_truth_table_rows(self):
        rows = [l.replace(" ", "") for l in run("truth_table.py").splitlines()[1:]]
        self.assertEqual(rows, ["TT|T|T|F|T", "TF|F|T|F|F", "FT|F|T|T|T", "FF|F|F|T|T"])

    def test_eliza_rules(self):
        from eliza_mini import reply
        self.assertEqual(reply("I need a quiet room"), "Why do you need a quiet room?")
        self.assertEqual(reply("I am tired of my notes"), "How long have you been tired of your notes?")
        self.assertEqual(reply("My mother says I work too hard"), "Tell me more about your family.")
        self.assertEqual(reply("The library is noisy"), "Please go on.")
        self.assertEqual(reply("I need help because the exam is soon"), "Why do you need help because the exam is soon?")

    def test_adviser_custom_case(self):
        out = run("study_space_adviser.py", "quiet", "power", "quiet_A", "power_A")
        self.assertIn("R4: power AND quiet -> needs_quiet_power", out); self.assertIn("Availability is unknown", out)
        self.assertIn("R5", run("study_space_adviser.py", "quiet", "power", "open_A", "quiet_A", "power_A"))

    def test_prolog_answers_printed_in_guide(self):
        from mini_prolog import load, query
        db = load((EX / "room_rules.pl").read_text())
        self.assertEqual(query(db, "enrolled(mina, ai101)."), [{}])
        self.assertEqual(query(db, "enrolled(ai101, mina)."), [])
        self.assertEqual([a["Who"] for a in query(db, "can_read_notes(Who).")], ["mina", "lee"])
        self.assertEqual(query(db, "can_read_notes(sam)."), [])
        self.assertEqual([a["Room"] for a in query(db, "recommend(mina, Room).")], ["room_a"])
        self.assertEqual(query(db, "open(room_b)."), [])
        self.assertEqual(query(db, "\\+ open(room_b)."), [{}])

    def test_lmc_program_adds(self):
        mem, labels, prog = {}, {}, []
        for line in (EX / "lmc_add.txt").read_text().splitlines():
            code = line.split("//")[0].split()
            if not code: continue
            if code[0] not in ("INP", "STA", "ADD", "OUT", "HLT", "DAT", "LDA", "SUB"): labels[code[0]] = len(prog); code = code[1:]
            prog.append(code)
        acc, pc, inputs, out = 0, 0, [3, 4], []
        while True:
            op = prog[pc]; pc += 1; addr = labels.get(op[1]) if len(op) > 1 else None
            if op[0] == "INP": acc = inputs.pop(0)
            elif op[0] == "STA": mem[addr] = acc
            elif op[0] == "ADD": acc += mem[addr]
            elif op[0] == "OUT": out.append(acc)
            elif op[0] == "HLT": break
        self.assertEqual(out, [7])




class NewExamples(unittest.TestCase):
    """Edition 4.0 additions: Lab 1 and the section 1.3 Try it."""
    def test_room_status_branches(self):
        self.assertEqual(run("room_status.py", "unknown").strip(), "Is the room open?")
        self.assertEqual(run("room_status.py", "closed").strip(), "Do not recommend this room.")
        self.assertEqual(run("room_status.py", "open").strip(), "Offer the open room as a candidate.")
        self.assertEqual(run("room_status.py", "maybe").strip(), "Offer the open room as a candidate.")   # the weakness the guide asks learners to find

    def test_my_computer_reports_three_categories(self):
        out = run("my_computer.py")
        for heading in ("HARDWARE", "SYSTEM SOFTWARE", "APPLICATION SOFTWARE", "Processor (CPU):", "Main memory (RAM):"):
            self.assertIn(heading, out)

    def test_eliza_test_bank_replies(self):
        out = run("eliza_mini.py", "I am worried because of my exam", "My father works late because of his job", "I need you to listen")
        self.assertIn("How long have you been worried because of your exam?", out)
        self.assertIn("Is that the real reason?", out)
        self.assertIn("Why do you need I to listen?", out)


if __name__ == "__main__":
    unittest.main()
