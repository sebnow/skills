import time

MAX_ATTEMPTS = 3
BASE_DELAY = 2.0


def backoff(attempts):
    return BASE_DELAY * 2 ** (attempts - 1)


def run_once(store, handlers, now=None):
    now = time.time() if now is None else now
    job = store.claim_next(now)
    if job is None:
        return False
    try:
        handlers[job["kind"]](job["payload"])
    except Exception as exc:
        if job["attempts"] >= MAX_ATTEMPTS:
            store.bury(job["id"], repr(exc), now)
        else:
            store.retry(job["id"], repr(exc), now + backoff(job["attempts"]))
    else:
        store.complete(job["id"])
    return True
