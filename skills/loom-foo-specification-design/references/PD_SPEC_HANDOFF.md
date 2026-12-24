# Spec Handoff — conditional methodology

> Applies only when the owning `SKILL.md` conditional index selects it. Moved from the v0.29.0 root. References mentioned as `references/X.md` inside quoted historical text are relative to the *owning skill directory*, not this file. General L1 authority and current use-first instructions prevail over superseded historical clauses.

## 15. Composition boundaries


- `loom-foo-proposal-development` may hand accepted/bounded intent to this skill.


- `loom-foo-architecture-design` consumes Specification constraints and may return newly discovered legitimate feasibility/compatibility constraints for explicit reconsideration; it must not silently rewrite desired semantics.


- `loom-foo-research-design` owns evidence-method design when a semantic requirement depends on empirical uncertainty.


- `loom-foo-work-decomposition` may consume the Specification to define implementation work without changing semantics.


- `loom-foo-agent-task-design` may project a bounded subset of the Specification into one executable Task Brief.


- `loom-foo-change-verification`, when available, compares an exact candidate with the accepted Specification rather than reconstructing intent from implementation.


- `loom-foo-project-knowledge-maintenance`, when available and authorized, may reconcile accepted Specification state and downstream trace links.


Avoid recursive ownership.
## Final checks


Before returning `SPEC_READY`, verify that:


- the controlling intent is authoritative enough for specification;


- the subject/baseline is clear;


- material obligations are independently referenceable;


- the contract says what must hold without unnecessary architecture;


- required states, transitions, failures and boundaries are covered when applicable;


- acceptance is conceptually decidable;


- material ambiguities are resolved or surfaced;


- solution leakage and overconstraint were challenged;


- backward provenance is sufficient;


- no empty future traceability was invented;


- the artifact is proportional to the problem;


- downstream owners can consume it without needing hidden conversation reasoning.
