from pathlib import Path
import re,json,hashlib,shutil,csv
R=Path(__file__).resolve().parents[1];O=R/'recovery';S=R/'supplementary'
f=R/'sections/frontmatter.tex';s=f.read_text(encoding='utf-8');needle='\\section*{Article information}';first=s.index(needle);s=s[:first+len(needle)]+s[first+len(needle):].replace(needle+'\n','');s=s.replace('\\\\\n\\\\\\bottomrule','\\\\\\bottomrule');f.write_text(s,encoding='utf-8')
new=r'''
@inproceedings{donut,
 author={Kim, Geewook and Hong, Teakgyu and Yim, Moonbin and Nam, JeongYeon and Park, Jinyoung and Yim, Jinyeong and Hwang, Wonseok and Yun, Sangdoo and Han, Dongyoon and Park, Seunghyun},
 title={{OCR-Free Document Understanding Transformer}},
 booktitle={Computer Vision -- ECCV 2022}, series={Lecture Notes in Computer Science}, volume={13688}, year={2022}, pages={498--517}, publisher={Springer}, doi={10.1007/978-3-031-19815-1_29}
}
@inproceedings{nougat,
 author={Blecher, Lukas and Cucurull Preixens, Guillem and Scialom, Thomas and Stojnic, Robert},
 title={{Nougat: Neural Optical Understanding for Academic Documents}},
 booktitle={The Twelfth International Conference on Learning Representations},year={2024},
 url={https://proceedings.iclr.cc/paper_files/paper/2024/hash/a39a9aceda771cded859ae7560530e09-Abstract-Conference.html}
}
@misc{olmocr,
 author={Poznanski, Jake and Borchardt, Jon and Dunkelberger, Jason and Huff, Regan and Lin, Daniel and Rangapur, Aman and Wilhelm, Christopher and Lo, Kyle and Soldaini, Luca},
 title={{olmOCR: Unlocking Trillions of Tokens in PDFs with Vision Language Models}},year={2025},
 url={https://arxiv.org/abs/2502.18443v1},note={arXiv preprint 2502.18443, version 1}
}
@inproceedings{geng2023,
 author={Geng, Saibo and Josifoski, Martin and Peyrard, Maxime and West, Robert},
 title={Grammar-Constrained Decoding for Structured {NLP} Tasks without Finetuning},
 booktitle={Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing},year={2023},pages={10932--10952},publisher={Association for Computational Linguistics},doi={10.18653/v1/2023.emnlp-main.674},url={https://aclanthology.org/2023.emnlp-main.674/}
}
@misc{wcag22,
 author={{World Wide Web Consortium}},title={{Web Content Accessibility Guidelines (WCAG) 2.2}},year={2024},
 url={https://www.w3.org/TR/2024/REC-WCAG22-20241212/},note={{W3C} Recommendation, 12 December 2024}
}
'''
p=R/'references.bib';b=p.read_text(encoding='utf-8');assert '@inproceedings{donut,' not in b;p.write_text(b+new,encoding='utf-8')
records=json.loads((R/'analysis/reference_records/bibliography_entries.json').read_text(encoding='utf-8'))
for key,title in [('donut','OCR-Free Document Understanding Transformer'),('nougat','Nougat: Neural Optical Understanding for Academic Documents'),('olmocr','olmOCR: Unlocking Trillions of Tokens in PDFs with Vision Language Models'),('geng2023','Grammar-Constrained Decoding for Structured NLP Tasks without Finetuning'),('wcag22','Web Content Accessibility Guidelines (WCAG) 2.2')]:records.append({'key':key,'title':title,'metadata_verified':'Primary source consulted 16 November 2026; source URL in references.bib'})
(R/'analysis/reference_records/bibliography_entries.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf-8')
# Correct the demonstrably mislabeled prior specification; preserve the former version in baseline.
p=S/'MALIN_reproduction_specification.md';s=p.read_text(encoding='utf-8-sig');a=s.index('- Model-source block SHA-256:');z=s.index('\n',a)
s=s[:a]+'- Full `backend/patty/adaptation/adapted.py` byte SHA-256: `79b693ad5a6c818b3898ee2094c2ef1d763b93e2c0a000c10c30e334192d1a04`. Isolated block (read_text newline normalization, marker split, UTF-8 encoding) SHA-256: `561a3c3a0e14f40c24d5d0eb863d969c95007787741a8e130b5fd3e4b76667f1`. Markers are `# patty_json_to_html.py begin` and `# patty_json_to_html.py end` inside adapted.py, not a separate source module.'+s[z:]
s+='''
## Exact former cohort procedure
Recursion depth at most3; at most10,000 members per archive; individual uncompressed member at most32MiB; cumulative uncompressed budget256MiB; compression ratio at most1,000. Unsafe paths/symlinks are not processed and archive content is never executed. UTF-8 with BOM tolerance; reject nonstandard numeric constants; duplicate object keys were recorded (0 in the finite cohort), not repaired. Canonical identity is SHA256(json.dumps(parsed,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf-8')); deduplication key is (textbook namespace, canonical hash). Keep distinct content sharing a filename; select duplicate ZIP members by exact body SHA256. Alias errors and extra-field occurrences are not independent record counts.

Load the exact marker block from the named source into a registered types.ModuleType; prepend future annotations, Any/Iterable/Literal, typing and pydantic.alias_generators imports. Call Exercise.model_rebuild(_types_namespace=module.__dict__) then Exercise.model_validate(parsed), without serialization/repair for acceptance. The new pinned2.10.6 follow-up additionally calls model_dump(by_alias=True) specifically to inspect field retention. Its serializer result is separate from acceptance. Exact source and input access remain permission-dependent. Publicly regenerating the finite cohort is not claimed.
''';p.write_text(s,encoding='utf-8')
# Content-free release candidate; do not copy private source trees/exports/data dependencies.
D=O/'release_candidate';D.mkdir(exist_ok=True)
for rel in ['converter_prototype/converter.py','tests/run_tests.py','tests/results.json','synthetic_exercise/exercise.json','synthetic_exercise/context.json','synthetic_exercise/assets.json','synthetic_exercise/p1c0.svg','synthetic_exercise/converted_envelope.json','synthetic_exercise/type_only_native.json','SYNTHETIC_EXERCISE_SPECIFICATION.md','INTERFACE_CONVERSION_PROTOTYPE.md','FIELD_PRESERVATION_RESULTS.md','DETERMINISTIC_TEST_RESULTS.md']:
 q=D/'recovery/interface_validation'/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(O/'interface_validation'/rel,q)
for name in ['MALIN_documentary_inventory.csv','MALIN_review_selection_protocol.md','MALIN_method_comparison.csv','MALIN_reproduction_specification.md']:shutil.copy2(S/name,D/name)
for name in ['source_manifest.json','CLAIM_TO_CODE_EVIDENCE.md']:
 # Relative paths/hashes, no source bytes or protected exercise content.
 shutil.copy2(O/'reproducibility'/name,D/name)
(D/'requirements.txt').write_text('pydantic==2.14.3\n',encoding='utf-8')
(D/'README.md').write_text('''# Locally prepared supporting artifact — not publicly deposited

S1: documentary inventory, truthful targeted selection protocol and comparison matrix. S2: original synthetic exercise, converter source, pre-specified tests/results, source identity/locator records and structural-check procedure.

Install Python3.12 and requirements.txt in an isolated environment. Obtain permitted frozen source files with the hashes in source_manifest.json, arranged under latest/ and patty/. Set MALIN_SOURCE_SNAPSHOT to that directory. Run `python recovery/interface_validation/tests/run_tests.py` from this package. Only the actual extraction model and latest input-building function are loaded, without model checkpoints or services. Test outputs are written inside this package.

Third-party application source, weights, prompts, protected textbooks and original adaptation exports are excluded. No public access or source-license grant is asserted. Author review/permissions and an actual deposit/link are required before representing this as public supplementary material. The full original export cohort cannot be reproduced without its permitted archives/manifests; its exact algorithm and source identities are specified, not represented as a newly released public dataset.
''',encoding='utf-8')
files=[p for p in D.rglob('*') if p.is_file()];manifest=[{'path':str(p.relative_to(D)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files]
(D/'release_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print('Five primary-source references appended; S1/S2 package prepared without third-party sources or protected exports.')
