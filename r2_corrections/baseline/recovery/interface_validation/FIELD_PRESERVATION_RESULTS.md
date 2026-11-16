# Field-level executed evidence

Actual historical model behavior: the original English record is rejected because type=exercise conflicts with Literal[exercice]. Changing only that discriminator permits validation, while seven source properties are not mapped: number, instruction, statement, hint, example, references and labels. The historical properties become None or empty defaults. Shared id/images are not claimed lost. This is an executed type-only counterexample, not a claim that the unmodified record silently succeeds.

Explicit mapping retains number, instruction, statement, hint, example and references in native fields and exact Unicode/blank/error text. Word-bank lexical content is present in autre and original structured labels in the sidecar. The full experimental envelope round-trips exactly; native-only recovery of structured labels, class provenance and source/asset metadata is unsupported. The actual latest consumer includes labels in its second input; the historical consumer assembly does not. That mismatch remains a documented boundary, not a passing classifier-compatibility claim.

Asset checks detect missing files/mappings, incorrect owners and invalid digests. They certify consistency with the supplied synthetic manifest; they cannot independently prove semantic image relevance, authenticate an erroneous manifest, or guarantee production image resolution. Imported class is retained with synthetic-manual provenance, not presented as prediction.

Evidence files: synthetic_exercise/type_only_native.json, converted_envelope.json and tests/results.json. No provider inference, source PDF extraction, production import, rendering, pedagogical-fidelity assessment or accessibility test occurred.

T24 additionally demonstrates a native collision: labels [été, école] and [été\nécole] yield identical native autre but distinct sidecars and exact round trips. This is direct evidence of non-injective word-bank flattening within the allowed string-list subset.
