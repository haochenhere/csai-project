"""Verification helper only: a tiny Prolog subset (facts, conjunctive rules, \\+) used to check
the answers printed in the guide for examples/room_rules.pl without an internet connection.
Learners use SWISH or SWI-Prolog; this is not a teaching file."""
import re
from itertools import count

_fresh = count()


def parse_term(s):
    s = s.strip()
    m = re.fullmatch(r"(\\\+)\s*(.+)", s)
    if m: return ("\\+", parse_term(m[2]))
    m = re.fullmatch(r"([a-z]\w*)\((.*)\)", s)
    if m: return (m[1], tuple(a.strip() for a in split_args(m[2])))
    return (s, ())


def split_args(s):
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch == "," and depth == 0: out.append(cur); cur = ""; continue
        depth += ch == "("; depth -= ch == ")"; cur += ch
    return out + [cur] if cur.strip() else out


def load(text):
    clauses = []
    for stmt in re.split(r"\.\s*\n", re.sub(r"%.*", "", text) + "\n"):
        stmt = stmt.strip().rstrip(".")
        if not stmt: continue
        head, _, body = stmt.partition(":-")
        clauses.append((parse_term(head), [parse_term(g) for g in split_args(body)] if body else []))
    return clauses


def is_var(x): return isinstance(x, str) and (x[:1].isupper() or x[:1] == "_")


def walk(x, env):
    while is_var(x) and x in env: x = env[x]
    return x


def unify(a, b, env):
    a, b = walk(a, env), walk(b, env)
    if a == b: return env
    if is_var(a): return {**env, a: b}
    if is_var(b): return {**env, b: a}
    return None


def rename(clause):
    n = next(_fresh); f = lambda t: tuple(f"{x}_{n}" if is_var(x) else x for x in t)
    (h, ha), body = clause
    return (h, f(ha)), [(g, f(a)) if g != "\\+" else (g, (a[0], f(a[1]))) for g, a in body]


def solve(goals, db, env):
    if not goals: yield env; return
    (name, args), rest = goals[0], goals[1:]
    if name == "\\+":
        if next(solve([args], db, env), None) is None: yield from solve(rest, db, env)
        return
    for clause in db:
        (h, ha), body = rename(clause)
        if h != name or len(ha) != len(args): continue
        e = env
        for x, y in zip(args, ha):
            e = unify(x, y, e) if e is not None else None
        if e is not None: yield from solve(body + rest, db, e)


def query(db, q):
    goals = [parse_term(g) for g in split_args(q.strip().rstrip("."))]
    qvars = sorted({a for _, args in goals for a in (args if isinstance(args, tuple) else ()) if is_var(a)})
    answers = [{v: walk(v, env) for v in qvars} for env in solve(goals, db, {})]
    return answers
