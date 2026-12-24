# Complete methodological source delivery

## Trigger and first action

When a selected required SKILL.md or a triggered reference is clipped, lacks confirmed EOF/coverage, has missing or overlapping ranges, or has inconsistent source identity, stop only the dependent operation. Recover the source now, not at reporting time. Reuse confirmed complete unchanged sources. This is a conditional recovery method, not a new lifecycle phase, host hook, mandatory read of untriggered L2, or authorization expansion.

1. Resolve the exact authorized source and version. Prefer an immutable revision or native snapshot; where the reader refetches mutable text, compare its full-source identity (e.g. available digest) between reads. Total length alone is not identity. If identity changes, invalidate mixed spans and restart from a consistent snapshot. If identity cannot be established, qualify that uncertainty; do not certify exact consistent delivery.
2. Use native bounded/paged reads or exact slices, with an explicit start/end (half-open), total extent and coordinate unit where supported. Use a separate bounded output for each needed span. Make each frame's end boundary visible; a final EOF sentinel is distinct from an ordinary end-of-span marker. If a warning, missing end marker, range inconsistency or visible gap occurs, recover the affected span with a smaller range. Preserve previously confirmed unchanged spans; retry only the missing/uncertain material. No blind equivalent retries.
3. Confirm the model-visible frames cover the full required source contiguously, without missing material, inconsistent identity or unresolved clipping, through EOF. A reader reporting length/digest or a tool-side validation proves only the material it actually inspected, not what reached the model. A digest calculated before forwarding cannot certify the forwarded body. If exact visibility cannot be verified, distinguish observed completeness from unsupported guarantees, especially silent corruption without exposed telemetry.
4. Apply the method only once recovery is sufficient for dependent work. If no authorized viable recovery remains, preserve safe independent work, name the precise missing source/range and resulting reliance restriction, and do not claim FULL or an acceptance check that depends on it. Do not invent a refusal, consume new paid resources or bypass a denial.

## ChatGPT Code Mode / output-limited forwarding

Keep the existing bounded-read technique; never aggregate many large sources in one forwarded result. The sample uses UTF-16 code-unit offsets as in JavaScript `String.slice`; use the same units throughout. `SPAN` is illustrative, not a platform guarantee. Avoid splitting surrogate pairs. The available-file list is reader metadata, not part of the source body. If a native reader provides an authoritative revision or source-bound digest, compare it on each call; otherwise establish a consistent identity with a supported snapshot/digest mechanism where feasible. Do not claim a hash API exists. Do not rely on matching length or an echoed ID to establish identity.

```javascript
const URI = "<exact selected source URI>";
const START = 0; // previous confirmed END, or first missing offset
const SPAN = 8500;
const r = await tools.skills__read({uri: URI});
const raw = r[0].content;
const footer = raw.indexOf("\n---\nAvailable file URIs");
const body = footer < 0 ? raw : raw.slice(0, footer);
let end = Math.min(body.length, START + SPAN);
if (START < 0 || START > body.length) throw Error("invalid source range");
if (end > START && end < body.length && /[\uD800-\uDBFF]/.test(body[end-1])) end--;
if (end === START && START < body.length) throw Error("increase span to include one complete code point");
// Verify source identity using actual supported metadata/snapshot/digest before relying on this frame.
text("SOURCE " + URI + " [" + START + "," + end + ") / " + body.length + " UTF-16\n" + body.slice(START,end) + "\nEND_OF_SPAN " + end);
if (end === body.length) text("END_OF_SOURCE " + end);
```

Repeat in a new invocation for the previous confirmed END, or reread the affected range if clipped. Reduce the span when needed. Check markers and body coverage, not only tool-success status. Other runtimes: use native pagination/cursor, immutable revision or snapshot when actually supported; follow their observed limits and permissions. Preserve source identity across pages. Do not require Code Mode or a cross-skill lookup in another host.

## Evidence and scope

Source availability, retrieval, model-visible delivery and compliance are distinct. Neither this instruction nor static checks establish actual host interception, model comprehension, or automatic adherence. Keep source bodies within the authorized context; do not publish private materials to generic logs/fixtures. Reuse existing Answer Receipt and Execution Audit distinctions (FULL, PARTIAL, NOT_CONFIRMED, FAILED) rather than introducing status or logging schemas.
