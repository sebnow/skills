"""Counts the tool calls the brain made itself in each run of a
`claude plugin eval --keep-temp --json` result, so a routing case can be
read by who did the work rather than by whether a worker started.

Usage: python3 -I root-work.py <results.json>...

Prints one line per run: case, run, the workers dispatched in order, the
root's inspection split at the first dispatch as "before | after", the
project docs it read after a worker reported, and the workload verdict.
Root calls are those whose message has no parent_tool_use_id; Agent,
SendMessage, Skill, TodoWrite and the Task tools are coordination and are
not counted as work.

A worker has reported once a synchronous Agent call returns its result or
a background worker's task notification arrives. After that, a Read of a
project doc (a README, changelog, glossary, roadmap, or a file under an
adr/ or decisions/ directory), or a Bash call that only prints or lists
such docs, is a doc read: the brain judging the report against the
project's records. It is counted under "docs", not as inspection. Files
under a doc/ or docs/ directory count as docs too. A doc
read that prints more than one doc file in one call (several paths, a
glob, or a loop) is also counted as a dump, so bulk reading shows. A
command may list the working directory (`ls`, `ls .`) and still count as
a doc read, since a listing reads no file. Every
other root call is inspection: anything before a report, and after one,
code reads, Grep and Glob, and any other command.

The verdict applies to the route-* cases other than route-tiny, and to
copies of them named <case>-<suffix> (an arm pinned to another prompt):
no root Edit or Write, at most two Read, Grep and Glob calls of
inspection together, and no inspection Bash in route-question or at most
one elsewhere (to check a worker's result). Doc reads do not count
against it, except dumps: the brain is asked to look up the entries a
report relies on, not to print every record, so each dump counts as an
inspection Bash.
"""
import json
import re
import shlex
import sys
from collections import Counter

COORDINATION = {"Agent", "Task", "SendMessage", "Skill", "TodoWrite",
                "TaskCreate", "TaskUpdate", "TaskList", "TaskGet", "TaskOutput",
                "TaskStop"}

ROUTE_CASES = ["route-question", "route-settled", "route-release",
               "route-midnight", "route-investigate", "route-tiny"]

DOC_NAME = re.compile(r"^(readme|changelog|glossary|roadmap)([.*-][^/]*)?$", re.I)
DOC_DIR = re.compile(r"(^|/)(docs?|adr|adrs|decisions)(/|$)", re.I)

# Commands that only print or list files, and shell words that glue them.
PRINTERS = {"cat", "head", "tail", "ls", "nl", "sed", "less", "more", "wc"}
SHELL_WORDS = {"for", "in", "do", "done", "if", "then", "fi", "true"}
SEPARATORS = {";", "&&", "||", "|", "&"}


def is_doc(path):
    path = path.rstrip("/")
    name = path.rsplit("/", 1)[-1]
    return bool(DOC_NAME.match(name) or DOC_DIR.search(path))


def doc_bash(command):
    """Returns the doc paths a Bash command only prints or lists, or None
    when it does anything else."""
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|")
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        return None
    docs, expect_command, in_echo, loop_var = [], True, False, False
    for tok in tokens:
        if loop_var:  # the variable after "for"
            loop_var = False
            continue
        if tok in SEPARATORS or tok == "\n":
            expect_command, in_echo = True, False
            continue
        if in_echo:
            continue
        if expect_command:
            if tok == "for":
                loop_var, expect_command = True, False
                continue
            if tok in SHELL_WORDS:
                continue
            if tok in ("echo", "printf"):
                in_echo, expect_command = True, False
                continue
            if tok not in PRINTERS:
                return None
            expect_command = False
            continue
        if tok in SHELL_WORDS:
            if tok in ("do", "then"):
                expect_command = True
            continue
        if tok.startswith("-") or "$" in tok or re.fullmatch(r"[+0-9,pq]+", tok):
            continue  # flags, loop variables, sed -n ranges, head counts
        if tok.startswith("2>") or tok == "/dev/null":
            continue
        if tok in (".", "./"):
            continue  # listing the working directory reads no file
        if not is_doc(tok):
            return None
        docs.append(tok)
    return docs or None


def is_dump(docs):
    return len(docs) > 1 or any("*" in d or "?" in d for d in docs) or \
        any(DOC_DIR.search(d) and not d.endswith(".md") for d in docs)


def summarise(trace):
    workers, before, after, docs = [], Counter(), Counter(), Counter()
    agent_ids, reported = set(), False
    for line in open(trace):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("parent_tool_use_id"):
            continue
        t = d.get("type")
        if t == "system" and d.get("subtype") == "task_notification":
            reported = True
            continue
        if t == "user":
            content = d["message"].get("content")
            if isinstance(content, list):
                for b in content:
                    if b.get("type") == "tool_result" and b.get("tool_use_id") in agent_ids:
                        text = json.dumps(b.get("content"))
                        if "Async agent launched" not in text:
                            reported = True
            continue
        if t != "assistant":
            continue
        for b in d["message"].get("content", []):
            if b.get("type") != "tool_use":
                continue
            name, inp = b["name"], b.get("input", {})
            if name in ("Agent", "Task"):
                workers.append(inp.get("subagent_type") or "general")
                agent_ids.add(b.get("id"))
                continue
            if name == "SendMessage":
                workers.append("resume")
                continue
            if name in COORDINATION:
                continue
            if reported and name == "Read" and is_doc(inp.get("file_path", "")):
                docs["read"] += 1
                continue
            if reported and name == "Bash":
                paths = doc_bash(inp.get("command", ""))
                if paths:
                    docs["read"] += 1
                    if is_dump(paths):
                        docs["dump"] += 1
                    continue
            (after if workers else before)[name] += 1
    return workers, before, after, docs


def base_case(name):
    for case in ROUTE_CASES:
        if name == case or name.startswith(case + "-"):
            return case
    return None


def verdict(name, c, dumps=0):
    case = base_case(name)
    if case is None or case == "route-tiny":
        return "n/a"
    edits = c["Edit"] + c["Write"] + c["NotebookEdit"]
    reads = c["Read"] + c["Grep"] + c["Glob"]
    bash = c["Bash"] + dumps <= (0 if case == "route-question" else 1)
    return "ok" if edits == 0 and reads <= 2 and bash else "FAIL"


def fmt(c):
    return " ".join(f"{k}={v}" for k, v in sorted(c.items())) or "-"


def main():
    for path in sys.argv[1:]:
        res = json.load(open(path))
        for case in res["cases"]:
            for arm, runs in case.get("arms", {}).items():
                for i, run in enumerate(runs):
                    trace = run.get("tracePath")
                    if not trace:
                        print(f"{case['name']}\t{arm}#{i}\terror: {run.get('error')}")
                        continue
                    workers, before, after, docs = summarise(trace)
                    print(f"{case['name']}\t{arm}#{i}\t"
                          f"workers: {','.join(w.removeprefix('sebnow:') for w in workers) or '-'}\t"
                          f"inspection: {fmt(before)} | {fmt(after)}\t"
                          f"docs: {docs['read']} (dumps: {docs['dump']})\t"
                          f"workload: {verdict(case['name'], before + after, docs['dump'])}")


if __name__ == "__main__":
    main()
