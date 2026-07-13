"""State derivation — the pure reducer over the event log (SPEC-0002 FR-4).

Current state is *always* `derive_state(pipeline, store.replay())`. The snapshot file
is a cache for human inspection; nothing reads it as truth. The log wins.
"""


def fresh_state(pipeline):
    return {"current": pipeline["phases"][0]["id"], "phases": {}}


def _phase(state, phase_id):
    return state["phases"].setdefault(phase_id, {"checked": [], "approved": False})


def apply(state, event):
    """Pure-ish reducer: fold one event into state (mutates and returns state)."""
    kind = event["kind"]
    if kind == "migration":
        # A migration event carries a complete legacy snapshot.
        return {"current": event["state"]["current"],
                "phases": dict(event["state"]["phases"])}
    if kind == "check":
        ps = _phase(state, event["phase"])
        checked = set(ps["checked"])
        checked.add(event["criterion"])
        ps["checked"] = sorted(checked)
    elif kind == "uncheck":
        ps = _phase(state, event["phase"])
        checked = set(ps["checked"])
        checked.discard(event["criterion"])
        ps["checked"] = sorted(checked)
    elif kind == "approve":
        _phase(state, event["phase"])["approved"] = True
    elif kind == "advance":
        state["current"] = event["to"]
    return state


def derive_state(pipeline, events):
    state = fresh_state(pipeline)
    for event in events:
        state = apply(state, event)
    return state
