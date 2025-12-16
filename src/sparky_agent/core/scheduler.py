"""Simple scheduler for recurring jobs.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
import threading
import time
from dataclasses import dataclass
from typing import Callable, List

@dataclass
class Job:
    name: str
    interval_seconds: int
    fn: Callable[[], None]

class Scheduler:
    def __init__(self):
        self._jobs: List[Job] = []
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    def add_job(self, job: Job) -> None:
        self._jobs.append(job)

    def start(self) -> None:
        if self._thread and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=1.0)

    def _run(self) -> None:
        last = {j.name: 0.0 for j in self._jobs}
        while not self._stop.is_set():
            now = time.time()
            for j in self._jobs:
                if now - last[j.name] >= j.interval_seconds:
                    try:
                        j.fn()
                    except Exception:
                        pass
                    last[j.name] = now
            time.sleep(0.5)
