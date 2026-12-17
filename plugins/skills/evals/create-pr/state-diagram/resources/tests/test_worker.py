from jobs.store import Store
from jobs.worker import run_once


def boom(payload):
    raise RuntimeError("boom")


def test_completes_a_job():
    store = Store()
    job = store.enqueue("ok", "x")
    run_once(store, {"ok": lambda p: None}, now=0)
    assert store.state(job) == "done"


def test_retries_a_failed_job_after_backoff():
    store = Store()
    job = store.enqueue("bad", "x")
    run_once(store, {"bad": boom}, now=0)
    assert store.state(job) == "retrying"
    assert run_once(store, {"bad": boom}, now=1) is False
    assert run_once(store, {"bad": boom}, now=2) is True


def test_buries_a_job_after_three_attempts():
    store = Store()
    job = store.enqueue("bad", "x")
    for now in (0, 2, 6):
        run_once(store, {"bad": boom}, now=now)
    assert store.state(job) == "dead"
    assert store.db.execute("SELECT count(*) FROM dead_letters").fetchone()[0] == 1
