# Claim analysis

Use for multi-claim, dependent, ambiguous or document-wide checks. A direct single claim needs no registry.

## Inventory
Read the intended material by section, not just its obvious factual sentences. Capture explicit factual assertions, reported speech, quantitative comparisons, causal claims, universal/existence claims, factual presuppositions of recommendations, and conclusions that depend on earlier claims. Include materially implied propositions arising from headlines, captions, tables or juxtaposition; label them as inferred, not verbatim. Separate subjective evaluations, future predictions, rhetorical questions and other content not determinately checkable as present facts. A claim that someone made a prediction is independently checkable from the prediction's future truth.

Anchor each claim to a minimal source span or position. Merge duplicates only when entity, time, scope and meaning match. A repeated assertion may have different implications in a new context. For long materials, distinguish examined sections, excluded classes and known remaining scope; do not infer an open-world completeness percentage.

## Normalize without semantic drift
Rewrite only enough to identify the subject, property/relation, quantifier, relevant comparator, timeframe, location/population, metric/unit, source or speaker and modality. Preserve negation and conditions. Example: “twice as effective” is unresolved until metric, comparator, population and measurement conditions are known. Do not guess a favorable comparator. If context cannot disambiguate, return conditional interpretations or explicitly mark the claim insufficiently specified.

Split conjunctions where components can independently be true; retain disjunctions, conditionals, exceptions, quantifiers and relationships when their joint truth matters. A causal claim is not equivalent to its observed association. Preserve dependencies between premises and conclusions. A quote attributed to a speaker contains a distinct attribution claim and possible factual claims within the quote; do not conflate them.

## Prioritize
First check claims whose failure changes the main message, advice, risk or decision. Group shared evidence retrieval without conflating verdicts. For requested complete checks, retain remaining material items rather than silently dropping lower-priority claims. A fast path may check the decisive premise alone when the user asks a narrow question. Treat unchecked as unchecked, not supported or refuted.
