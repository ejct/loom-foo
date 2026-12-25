# How Loom-foo is organized

> The contributor commands on this page run from a Git checkout. The download ZIP does not contain the repository’s maintenance tools.

[Українська](METHOD_STRUCTURE.uk.md) · [Source map](METHOD_MAP.md) · [Inventory](SKILL_INVENTORY.json)

Loom-foo is a methodological system for AI agents that combines professional methods, reasoning, contextual initiative, and execution control. Its purpose is to help an agent understand a task, identify the methods it needs, compose them, and carry the work through to a justified result.

Methodological knowledge is delivered through the Agent Skills format. Each skill has its own purpose, responsibility boundaries, and conditions of use. Shared rules, consultations, and interfaces between method outputs form the functional structure of the system.

## Functional architecture

These functions overlap: a skill may contribute to several of them. They are neither fixed layers nor sequential stages.

| Function | What it provides | Example sources |
| --- | --- | --- |
| Understanding and direction | Establish the goal, constraints, delegated decisions, and task context. | [Intent Understanding](skills/loom-foo-intent-understanding/SKILL.md), [Problem Understanding](skills/loom-foo-problem-understanding/SKILL.md), [Knowledge Retrieval](skills/loom-foo-knowledge-retrieval/SKILL.md) |
| Initiative | Choose a worthwhile next contribution when the user delegates that decision. | [Magic Word](skills/loom-foo-magic-word/SKILL.md) |
| Professional work | Produce a result using the methods of the relevant discipline. | [Research Design](skills/loom-foo-research-design/SKILL.md), [Experience Design](skills/loom-foo-experience-design/SKILL.md), [Architecture Design](skills/loom-foo-architecture-design/SKILL.md) |
| Reasoning | Deepen analysis, explore alternative solution principles, model relationships, and examine conclusions. | [Analytical Reasoning](skills/loom-foo-analytical-reasoning/SKILL.md), [Creative Reasoning](skills/loom-foo-creative-reasoning/SKILL.md), [Systems Thinking](skills/loom-foo-systems-thinking/SKILL.md), [Cross-Context Transfer](skills/loom-foo-cross-context-transfer/SKILL.md) |
| Control and correction | Select methods, compare the result with the goal, correct defects, and decide whether to continue. | [Execution Control](skills/loom-foo-execution-control/SKILL.md), [Sanity Check](skills/loom-foo-sanity-check/SKILL.md), [Change Review](skills/loom-foo-change-review/SKILL.md), [Change Verification](skills/loom-foo-change-verification/SKILL.md) |
| Experience and transparency | Retain permitted methodological experience and account for actual methods, actions, evidence, and uncertainty. | [Configurator](skills/loom-foo-configurator/SKILL.md), [Execution Control](skills/loom-foo-execution-control/SKILL.md), shared Answer Receipt clauses in the [source map](METHOD_MAP.md) |

## How composition works

Execution Control describes a shared cycle: Preflight → task work → Postflight → disposition. Intent Understanding grounds intent at entry; relevant subject methods are selected for the task. The subject skill retains responsibility for its own result. If a check reveals a material deficiency, the cycle calls for correction and rechecking. Stop Challenge examines the reason for handing back unresolved work.

Magic Word is an additional entry point for delegated initiative. It uses the same intent baseline and active cycle rather than introducing a separate mandatory process for every task.

Methods interact in several ways:

- **Shared rules:** common execution and evidence requirements across skills.
- **Consultations:** required or conditional use of another method when its competence is needed.
- **Output interfaces:** one method's artifact can become another method's input.
- **Complementary methods:** different ways to examine the same subject, without an automatic dependency or predetermined order.

## Example: research, design, and verification

Consider a task to improve a complex interface when the cause of the problem is not yet established. Depending on the available evidence, an agent may combine these operations:

1. Establish the expected result and change boundaries through Intent Understanding and recover relevant project knowledge.
2. If unresolved ambiguity about the problem blocks a decision, use Problem Understanding. If new evidence is needed, Research Design produces an Evidence Plan, Evidence Acquisition executes it and returns an Evidence Package, and Evidence Assessment determines which claims the evidence supports.
3. Experience Design develops the interface behavior and transitions. Where needed, it consults UX Writing for language tied to specific states and actions. Creative Reasoning may help explore a different solution principle when the concept is genuinely open.
4. When an exact change candidate exists, Change Review can discover defects and side effects, while Change Verification can check specified properties against criteria. Execution Control compares the actual outcome with the goal and determines whether correction is needed.

This is an illustrative composition, not a record of an executed experiment or a mandatory workflow. Simple tasks may require far fewer methods. The systemic property available for examination here is the ability to combine distinct professional operations within one cycle while preserving their separate purposes, boundaries, and outputs.

Sources for this example: [Evidence Acquisition](skills/loom-foo-evidence-acquisition/SKILL.md), [Evidence Assessment](skills/loom-foo-evidence-assessment/SKILL.md), [UX Writing](skills/loom-foo-ux-writing/SKILL.md), and the skill contracts linked in the table above.

## How knowledge is organized

The inventory represents delivery units, not an exhaustive list of methodological functions. Within a skill, `SKILL.md` describes its core contract and methods; references provide detail under applicable conditions. Shared instructions may be projected into multiple skill roots. These different forms of knowledge support selective loading according to the task.

## Inspect the sources

The [source map](METHOD_MAP.md) covers all inventory-matched skill roots in its generation snapshot. It shows groups of identical marked shared instructions and named mentions of other skills linked to source lines. The relationship type can be established from the surrounding contract and its references; a mention may express a consultation, exclusion, example, or comparison. The map is a lexical representation, not a completed semantic dependency graph.

A local checkout can reproduce the map without installing Loom-foo, invoking a model, making network requests, or adding external dependencies:

```sh
python3 scripts/inspect_method_structure.py
python3 scripts/inspect_method_structure.py --json
python3 scripts/inspect_method_structure.py --check
```

The first two modes only read source files; `--check` checks map freshness, and `--write` explicitly regenerates it. Browser readers can use the Markdown map and contract links. The source contracts remain authoritative.

## Implementation and evaluation boundaries

The architecture described here is methodological: it is expressed through contracts, common instructions, and their relationships. Actual selection, loading, method use, and actions depend on the model, client, and permissions. Loom-foo requires no publisher-operated server or mandatory central orchestrator. The sources support inspection of structure, contradictions, and potential usefulness; actual outcome quality, context cost, and composition reliability require observations on real tasks. See [Release Status](RELEASE_STATUS.md) for compatibility verification and [CONTRIBUTING.md](CONTRIBUTING.md) for contribution and static-check rules.
