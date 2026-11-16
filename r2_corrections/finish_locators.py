from pathlib import Path
import csv
R=Path(__file__).resolve().parents[1]
def put(p,t):
 (R/p).write_text(t.strip()+'\n',encoding='utf-8')
# Add primary locators without upgrading cells supported only by earlier metadata review.
p=R/'supplementary/MALIN_method_comparison.csv'
with (R/'r2_corrections/baseline/supplementary/MALIN_method_comparison.csv').open(encoding='utf-8-sig',newline='') as f:reader=csv.DictReader(f);fields=reader.fieldnames;data=list(reader)
loc=[('§3.1 PDF backends; §3.2 AI models; §3.3 Assembly','Targeted full method-section reading'),('§3.2 Two-Stage Parsing Strategy, Stage I/II','Targeted full method-section reading'),('§2.2 Output Conversion, PDF p5','Targeted method-subsection reading'),('Architecture/training target in previously inspected paper; no new detailed source audit','Earlier paper review; cells restricted to documented target'),('§2 Approach/Implementation; §4.2 Prompt format','Targeted method-section reading'),('Official README, Outputs section; observed 2026-11-16, release unpinned','Official documentation only; temporal claim restricted'),('Method discussion of formal and input-dependent grammars; experiment tasks in paper','Primary paper methodological reading'),('Success Criteria 1.1.1, 2.1.1, 2.4.3, 4.1.2','Normative criterion reading; no conformance test'),('Conformance section; publication-level scope','Official standard scope/conformance reading'),('S2 CLAIM_TO_CODE_EVIDENCE.md and source_manifest.json; original publications','Previously inspected frozen source; bounded executions identified separately'),('converter.py: word_bank/image_references/convert/reverse; tests/results.json','Executed original24+16 regressions, one fixture')]
for row,(locator,depth) in zip(data,loc):row['primary_locator']=locator;row['inspection_depth']=depth
data[-1]['approach']='Revised synthetic interface POC2';data[-1]['source']='r2_corrections/interface_validation/tests/results.json'
with p.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=fields+['primary_locator','inspection_depth']);w.writeheader();w.writerows(data)
put('r2_corrections/primary_locator_verification.md','''# Targeted primary-source locator checks
Checked 16 November 2026. No broad search and no new references.
- Docling v1: https://arxiv.org/html/2408.09869v1 sections3.1–3.3, native backend through assembly.
- MinerU2.5 v1: https://arxiv.org/html/2509.22186v1 section3.2, StageI/II.
- olmOCR v1: https://arxiv.org/html/2502.18443v1 section2 and4.2 prompt format.
- Donut ECCV2022: official ECVA paper, section2.2 Output Conversion (PDFp5), as checked in preceding targeted source read.
- Grammar constraints: https://aclanthology.org/2023.emnlp-main.674.pdf primary paper. No numerical claim newly added.
S1 records inspection depth, including narrower earlier evidence. NR means absence from the examined target, not inability or impossibility of extension. These locator updates do not validate parser performance or inaccessible-source fidelity.
''')
print('Targeted manuscript and S1 decision records updated.')

