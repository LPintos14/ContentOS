"""The event store: append-only truth for the orchestrator (SPEC-0002 FR-1/FR-2).

`EventStore` is the published interface (REV-11a / ADR-0004); `JsonlEventStore` is
implementation #1. Backends may swap behind this interface; nothing above it may
touch storage directly.

Events are dicts. `append` stamps `event_id` (sequential) and `timestamp` (UTC ISO)
and persists atomically-enough for a single-writer log (line-buffered append).
"""
import datetime
import json
from pathlib import Path


class EventStore:
    """Interface: append(event) -> stamped event; replay() -> iterator of events."""

    def append(self, event: dict) -> dict:
        raise NotImplementedError

    def replay(self):
        raise NotImplementedError


class JsonlEventStore(EventStore):
    def __init__(self, path):
        self.path = Path(path)

    def exists(self) -> bool:
        return self.path.exists()

    def _last_id(self) -> int:
        last = 0
        for event in self.replay():
            last = event.get("event_id", last)
        return last

    def append(self, event: dict) -> dict:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        stamped = dict(event)
        stamped["event_id"] = self._last_id() + 1
        stamped["timestamp"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(stamped, sort_keys=True) + "\n")
        return stamped

    def replay(self):
        if not self.path.exists():
            return
        with self.path.open(encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    yield json.loads(line)
