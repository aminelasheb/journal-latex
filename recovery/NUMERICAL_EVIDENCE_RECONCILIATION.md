# Numerical evidence reconciliation

Primary evidence reused with targeted verification: P12 ICALT Table II, physical PDF p5; P26 image-role Tables 2/4, PDF pp7/11–13; P20 thesis retained corpus paragraph PDF p82 and Table5.2 PDF p108; P13 hybrid Table1/Eq5 PDF pp12–13. No original predictions or a matching scored-release artifact were recovered. Coauthorship is not evidence that these data are accessible in this workspace.

## ICALT — unresolved reporting inconsistency

The displayed tuples are P=.90, R=.80, F1=.93 and P=.95, R=.80, F1=.98. Standard harmonics are .847058824 and .868571429. With identical populations and weights, the harmonic mean is concave, so the weighted mean of per-class harmonics cannot exceed the harmonic of weighted P/R. Its Hessian is negative semidefinite: -4/(P+R)^3 times [[R²,-PR],[-PR,P²]]. Thus common-weight macro/weighted averaging alone cannot explain the reported excess. Allowing ±.005 rounding in P/R still gives upper harmonics below the displayed F1 intervals. Different predictions/definitions/populations are possible but not established by the table. Do not guess which value should be corrected. Classification: unresolved due to unavailable raw data; conditional incompatibility with the standard same-run definition is demonstrated. Author investigation/possible erratum is required.

## Image-role majority — unresolved population mismatch

Published test distribution 131/75/38 sums to 244; its majority accuracy is 131/244=.536885246, not .727. No verified alternative evaluation subset or denominator was recovered. This invalidates using that baseline to calculate improvement on the stated distribution; it does not independently disprove best-model accuracy/F1. Classification: unresolved due to missing baseline definition/data.

## Thesis count and detector identities

The corpus paragraph retains 2,578 examples/33 classes; Table5.2 reports 2,579 adaptation examples/33 classes. No record-level filtering/version ledger resolves the one-example difference. Classification: unresolved due to missing data. YOLOv10x in thesis versus YOLOv11x in the later hybrid paper describes different stated configurations, not an arithmetic error; they must not be silently made identical.

## Hybrid composite — compatible with rounding

| Model | Recomputed from displayed components | Reported | Recomputed minus reported |
|---|---:|---:|---:|
| Gemini 2.5 Flash | 0.9315880 | 0.931 | +0.0005880 |
| Llama 4 | 0.7851935 | 0.785 | +0.0001935 |
| Qwen 2.5VL | 0.7733760 | 0.773 | +0.0003760 |
| Llama 3.2-V | 0.2348210 | 0.235 | -0.0001790 |

All differences are below .0006 and compatible with component/global rounding. No substantive arithmetic contradiction or erratum is established. ID recall multiplies the entire score; this penalizes the low-recall model independently of within-exercise quality. Heuristic weights are not an empirically calibrated accessibility utility. Full precision is required for exact recomputation, not for alleging an error.