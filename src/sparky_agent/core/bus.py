"""Event bus (simple pub/sub).

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Dict, List, Any, DefaultDict
from collections import defaultdict
import threading

Handler = Callable[["Event"], None]

@dataclass(frozen=True)
class Event:
    type: str
    payload: Dict[str, Any]

class EventBus:
    def __init__(self):
        self._subs: DefaultDict[str, List[Handler]] = defaultdict(list)
        self._lock = threading.RLock()

    def subscribe(self, event_type: str, handler: Handler) -> None:
        with self._lock:
            self._subs[event_type].append(handler)

    def publish(self, event: Event) -> None:
        with self._lock:
            handlers = list(self._subs.get(event.type, []))
        for h in handlers:
            try:
                h(event)
            except Exception:
                pass
