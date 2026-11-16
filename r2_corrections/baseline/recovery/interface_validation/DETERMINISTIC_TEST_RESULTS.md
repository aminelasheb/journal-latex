# Executed deterministic tests

24/24 pre-specified assertions passed with Python 3.12.14, Pydantic 2.14.3. One original synthetic exercise and deterministic mutations. Passing this finite suite does not estimate accuracy over textbooks.

| Test ID | Input condition | Expected behavior | Actual behavior | Pass/fail | Evidence |
|---|---|---|---|---|---|
| T01 | Unmodified English record passed to actual Patty Exercise | "rejected" | "rejected" | PASS | tests/results.json#T01 |
| T02 | Only type translated; actual Patty defaults/ignored English properties | {"consignes": [], "enonce": null, "numero": null} | {"consignes": [], "enonce": null, "numero": null} | PASS | tests/results.json#T02 |
| T03 | Complete converter payload accepted by real Patty model | true | true | PASS | tests/results.json#T03 |
| T04 | Word bank retained in native autre and structured sidecar | true | true | PASS | tests/results.json#T04 |
| T05 | Unicode/punctuation copied exactly | true | true | PASS | tests/results.json#T05 |
| T06 | Intentional blank/error preserved | true | true | PASS | tests/results.json#T06 |
| T07 | Envelope round-trip equality | true | true | PASS | tests/results.json#T07 |
| T08 | Missing converter-mandatory statement | true | true | PASS | tests/results.json#T08 |
| T09 | Unexpected field | true | true | PASS | tests/results.json#T09 |
| T10 | Duplicate identity within one ledger | true | true | PASS | tests/results.json#T10 |
| T11 | Missing referenced asset | true | true | PASS | tests/results.json#T11 |
| T12 | Incorrect exercise asset owner | true | true | PASS | tests/results.json#T12 |
| T13 | Unknown adaptation class | true | true | PASS | tests/results.json#T13 |
| T14 | Unsupported source version | true | true | PASS | tests/results.json#T14 |
| T15 | Unsupported target version | true | true | PASS | tests/results.json#T15 |
| T16 | Imported classification retained with explicit non-inference provenance | true | true | PASS | tests/results.json#T16 |
| T17 | Actual latest consumer includes word bank and preserves order | true | true | PASS | tests/results.json#T17 |
| T18 | Historical classifier pair differs from latest pair | true | true | PASS | tests/results.json#T18 |
| T19 | Bad image digest | true | true | PASS | tests/results.json#T19 |
| T20 | Missing exercise number would not materialize downstream | true | true | PASS | tests/results.json#T20 |
| T21 | Optional null preserved distinctly from missing | true | true | PASS | tests/results.json#T21 |
| T22 | Unknown classification provenance rejected | true | true | PASS | tests/results.json#T22 |
| T23 | Round-trip detects changed target text | true | true | PASS | tests/results.json#T23 |
| T24 | Native word-bank serialization collision; sidecar preserves distinct lists | true | true | PASS | tests/results.json#T24 |