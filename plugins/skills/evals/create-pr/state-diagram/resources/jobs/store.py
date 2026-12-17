import sqlite3
import time

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY,
    kind TEXT NOT NULL,
    payload TEXT NOT NULL,
    state TEXT NOT NULL DEFAULT 'queued',
    attempts INTEGER NOT NULL DEFAULT 0,
    run_after REAL NOT NULL DEFAULT 0,
    last_error TEXT
);
CREATE TABLE IF NOT EXISTS dead_letters (
    job_id INTEGER PRIMARY KEY REFERENCES jobs(id),
    kind TEXT NOT NULL,
    payload TEXT NOT NULL,
    last_error TEXT NOT NULL,
    died_at REAL NOT NULL
);
"""


class Store:
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path)
        self.db.executescript(SCHEMA)

    def enqueue(self, kind, payload):
        cur = self.db.execute(
            "INSERT INTO jobs (kind, payload) VALUES (?, ?)", (kind, payload))
        return cur.lastrowid

    def claim_next(self, now=None):
        now = time.time() if now is None else now
        row = self.db.execute(
            "SELECT id, kind, payload, attempts FROM jobs"
            " WHERE state IN ('queued', 'retrying') AND run_after <= ?"
            " ORDER BY id LIMIT 1", (now,)).fetchone()
        if row is None:
            return None
        self.db.execute(
            "UPDATE jobs SET state = 'running', attempts = attempts + 1"
            " WHERE id = ?", (row[0],))
        return {"id": row[0], "kind": row[1], "payload": row[2],
                "attempts": row[3] + 1}

    def complete(self, job_id):
        self.db.execute("UPDATE jobs SET state = 'done' WHERE id = ?", (job_id,))

    def retry(self, job_id, error, run_after):
        self.db.execute(
            "UPDATE jobs SET state = 'retrying', last_error = ?, run_after = ?"
            " WHERE id = ?", (error, run_after, job_id))

    def bury(self, job_id, error, now=None):
        now = time.time() if now is None else now
        self.db.execute(
            "UPDATE jobs SET state = 'dead', last_error = ? WHERE id = ?",
            (error, job_id))
        self.db.execute(
            "INSERT INTO dead_letters (job_id, kind, payload, last_error, died_at)"
            " SELECT id, kind, payload, last_error, ? FROM jobs WHERE id = ?",
            (now, job_id))

    def state(self, job_id):
        return self.db.execute(
            "SELECT state FROM jobs WHERE id = ?", (job_id,)).fetchone()[0]
