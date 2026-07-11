# Phase 1 — The Nine Review Lenses

Apply each lens to the **whole project**, one at a time. For each lens, answer the probing
questions, then record findings. A lens that yields zero findings requires a written
justification of why the project is genuinely clean there.

---

## 1. Weak architecture
Where does the structure not carry the weight it claims to?

- Which components exist only as intentions (documented but unenforced)?
- Where does the actual behavior diverge from the documented design?
- What breaks first if usage doubles, or if a second team joins?

## 2. Hidden complexity
Where is there more machinery than the surface suggests?

- What requires tribal knowledge to operate correctly?
- Where do two sources of truth describe the same fact?
- Which "simple" steps hide manual sequences that can be done wrong?

## 3. Scalability problems
What stops this from growing — in load, data, projects, or people?

- What assumes exactly one project, one user, one machine, one region?
- Which resources are contended or unbounded (files, sequences, state)?
- What becomes quadratic as artifacts, phases, or contributors multiply?

## 4. Missing abstractions
Where does the project touch a concrete thing it should touch through a boundary?

- Which integrations are called directly rather than through an interface?
- Where would swapping a tool/provider/model force edits in many places?
- What concept appears repeatedly but has no named home?

## 5. Missing documentation
What would the next person need that is not written down?

- Which behaviors exist with no authoritative doc?
- Which docs promise things that do not exist yet (and don't say so)?
- Where is ownership undefined?

## 6. Poor modularization
Where are boundaries wrong — too coupled, too broad, or misplaced?

- Which units have more than one responsibility?
- What cannot be changed without touching an unrelated concern?
- What cannot be tested in isolation?

## 7. Missing automation
What is done by hand that machines should do?

- Which quality gates are documented but not executed by anything?
- Which repetitive checks (links, schemas, formats) rely on someone remembering?
- Where can a human silently skip a mandatory step?

## 8. Missing monitoring
What happens without anyone being able to see it?

- Which state changes leave no history or audit trail?
- What failure would go unnoticed until it hurts?
- Where is there no answer to "who did what, when, and why"?

## 9. Single points of failure
What single thing — file, person, machine, or step — takes the system down?

- What exists in exactly one place with no recovery path?
- Which knowledge lives in one head?
- What has no backup, no history, or no way to reconstruct?

---

### Recording findings

Each finding gets: **ID** (`ARF-NN`), **lens**, **severity** (Critical / High / Medium /
Low), **evidence** (where it was observed), and an **actionable recommendation** with its
suggested vehicle (SPEC, ADR, CDR, or task).
