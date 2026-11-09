from pathlib import Path
import subprocess,shutil,sys
R=Path(__file__).resolve().parents[1]
exe=r'C:\Users\lasheb\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe'
pre=r'''\documentclass[border=5pt]{standalone}
\usepackage[T1]{fontenc}\usepackage{lmodern,graphicx,tikz}
\usetikzlibrary{arrows.meta,positioning,calc,fit,backgrounds}
\definecolor{navy}{HTML}{16374D}\definecolor{teal}{HTML}{126A73}\definecolor{amber}{HTML}{8A5414}\definecolor{lightblue}{HTML}{EDF4F7}
\begin{document}
'''
names=sys.argv[1:] or ['graphical_abstract','evolution','hybrid_extraction','architecture','patty_software','worked_example','evaluation']
for name in names:
 width='13.28cm' if name=='graphical_abstract' else '16cm'
 box=(r'\begin{minipage}[c][5.31cm][c]{'+width+'}') if name=='graphical_abstract' else (r'\begin{minipage}{'+width+'}')
 tex=pre+box+'\n'+r'\input{figures/'+name+'.tikz}\n'+r'\end{minipage}\end{document}'
 src=R/'build'/f'figure_{name}.tex';src.write_text(tex,encoding='utf-8')
 proc=subprocess.run([exe,'-interaction=nonstopmode','-halt-on-error','-output-directory=build',str(src)],cwd=R,capture_output=True)
 (R/'build'/f'figure_{name}_console.txt').write_bytes(proc.stdout+proc.stderr)
 if proc.returncode:raise RuntimeError(name)
 shutil.copyfile(R/'build'/f'figure_{name}.pdf',R/'figures'/f'{name}.pdf')
print(f'{len(names)} separate vector PDFs exported')
