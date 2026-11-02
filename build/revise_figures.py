from pathlib import Path
R=Path(__file__).resolve().parents[1]
def put(n,s): (R/'figures'/f'{n}.tikz').write_text(s.strip()+'\n',encoding='utf-8')
put('graphical_abstract',r'''
\resizebox{\linewidth}{!}{%
\begin{tikzpicture}[font=\sffamily\small,>=Latex,b/.style={draw=navy,rounded corners,fill=lightblue,text width=2.5cm,align=center,minimum height=1.5cm,inner sep=6pt}]
\node[b] (p) at (0,0) {\textbf{Textbook PDF}\\Text, layout\\and illustrations};
\node[b] (e) at (3.6,0) {\textbf{Extraction}\\Native text + vision\\Structured exercise};
\node[b] (c) at (7.2,0) {\textbf{Classification}\\Adaptation category\\for the exercise};
\node[b] (a) at (10.8,0) {\textbf{Adaptation}\\Interactive JSON\\and HTML resource};
\draw[->,thick,teal] (p)--(e);\draw[->,thick,teal] (e)--(c);\draw[->,thick,teal] (c)--(a);
\node[draw=teal,rounded corners,text width=12.3cm,align=center,inner sep=7pt] at (5.4,-2.1) {\textbf{Human review across stages}\\Preserve source content and learning demand; verify accessible interaction.};
\end{tikzpicture}}
''')
put('evolution',r'''
\resizebox{\linewidth}{!}{%
\begin{tikzpicture}[font=\sffamily\small,>=Latex,e/.style={draw=navy,rounded corners,fill=lightblue,text width=9.8cm,align=left,inner sep=8pt,minimum height=1.3cm}]
\draw[very thick,teal,->] (0,.3)--(0,-7.5);
\foreach \y/\year in {0/2023,-2.2/2025,-4.4/2025,-6.6/2026}{\fill[teal] (0,\y) circle(3pt);\node[anchor=east,text=teal,font=\sffamily\bfseries] at (-.3,\y){\year};}
\node[e] at (5.8,0) {\textbf{Represent and recover the activity}\\Native PDF words, fonts and coordinates; semantic page model.\\\textcolor{amber}{Limitation: transfer across unfamiliar collections.}};
\node[e] at (5.8,-2.2) {\textbf{Localize visual structure}\\Exercise/element detection, text association and JSON.\\\textcolor{amber}{Limitation: geometry does not ensure complete content.}};
\node[e] at (5.8,-4.4) {\textbf{Use visual--language reasoning}\\Flexible interpretation of exercise fields and visual relations.\\\textcolor{amber}{Limitation: generated text can alter source characters.}};
\node[e] at (5.8,-6.6) {\textbf{Anchor hybrid structuring in source evidence}\\Native text/styles + identified image crops + VLM organization.\\\textcolor{teal}{Current published evaluation: connected extraction task.}};
\end{tikzpicture}}
''')
put('hybrid_extraction',r'''
\resizebox{\linewidth}{!}{%
\begin{tikzpicture}[font=\sffamily\small,>=Latex,b/.style={draw=navy,rounded corners,fill=lightblue,text width=3.3cm,align=center,minimum height=1.1cm,inner sep=7pt},out/.style={b,fill=teal!8},note/.style={font=\sffamily\scriptsize,text=amber,align=center}]
\node[b] (pdf) at (5,0) {\textbf{PDF page}};
\node[b] (text) at (0,-1.9) {\textbf{Native text branch}\\PDFMiner: text and\\typographic metadata};
\node[b] (render) at (5,-1.9) {\textbf{Visual branch}\\Render the page\\with Ghostscript};
\node[b] (det) at (5,-3.8) {\textbf{Illustration detection}\\YOLOv11x + OpenCV\\Crops and identifiers};
\node[out] (map) at (0,-3.8) {\textbf{Text--style map}\\Content, fonts, colors\\and local overrides};
\node[out] (ann) at (10,-3.8) {\textbf{Annotated page}\\Visible bounding boxes\\and crop identifiers};
\node[b,text width=5.2cm] (vlm) at (5,-6.1) {\textbf{Vision--language structuring}\\Organize exercises into instruction, statement,\\labels, hint, example and references};
\node[b,text width=5.2cm] (val) at (5,-8.1) {\textbf{Post-processing}\\Validate crop references; align source text\\and reconstruct style annotations};
\node[out,text width=5.2cm] (json) at (5,-10) {\textbf{Structured exercise JSON}\\Source text + semantic fields + image links\\Input to downstream processing};
\draw[->,thick,navy] (pdf.west)-|(text.north);\draw[->,thick,navy] (pdf)--(render);
\draw[->,thick,navy] (text)--(map);\draw[->,thick,navy] (render)--(det);\draw[->,thick,navy] (det)--(ann);
\draw[->,thick,teal] (map.south)|-(vlm.west);\draw[->,thick,teal] (ann.south)|-(vlm.east);
\draw[->,thick,navy] (vlm)--(val);\draw[->,thick,navy] (val)--(json);
\node[note,text width=3.2cm] at (0,-1) {Native text available};
\node[note,text width=3.3cm] at (10,-1.9) {Without native text:\\visual recognition and\\structuring; fidelity must\\be evaluated separately.};
\end{tikzpicture}}
''')
put('architecture',r'''
\resizebox{\linewidth}{!}{%
\begin{tikzpicture}[font=\sffamily\small,>=Latex,b/.style={draw=navy,rounded corners,fill=lightblue,text width=3.5cm,align=center,minimum height=1.25cm,inner sep=7pt}]
\node[b] (pdf) at (0,0) {\textbf{1. Source acquisition}\\Native / scanned PDF};
\node[b] (ext) at (5,0) {\textbf{2. Extract exercises}\\Semantic fields, text/styles,\\image assets and identifiers};
\node[b] (cls) at (10,0) {\textbf{3. Classify}\\Adaptation category\\from recovered content};
\node[b] (gen) at (10,-2.6) {\textbf{4. Adapt}\\Category-specific prompt\\and constrained JSON};
\node[b] (html) at (5,-2.6) {\textbf{5. Render}\\Interactive HTML\\for the learner};
\node[b] (check) at (0,-2.6) {\textbf{6. Verify output}\\Content, task preservation\\and usable interaction};
\draw[->,thick,navy] (pdf)--(ext);\draw[->,thick,navy] (ext)--(cls);\draw[->,thick,navy] (cls)--(gen);\draw[->,thick,navy] (gen)--(html);\draw[->,thick,navy] (html)--(check);
\node[draw=teal,rounded corners,text width=13.7cm,align=center,inner sep=9pt] (review) at (5,-4.9) {\textbf{Expert supervision: inspect, correct and validate intermediate outputs}\\Platform forms expose follow-up options; examples pair adapted JSON with browser rendering.};
\node[font=\sffamily\scriptsize,text=amber,align=center,text width=13cm] at (5,-6.1) {Final-output effectiveness requires evaluation; no new full-chain benchmark is reported here.};
\end{tikzpicture}}
''')
put('worked_example',r'''
\resizebox{\linewidth}{!}{%
\begin{tikzpicture}[font=\sffamily\small,>=Latex]
% An original educational example; no protected textbook fragment is reproduced.
\node[anchor=north west,font=\sffamily\bfseries,text=navy] at (0,0) {A. Source activity};
\draw[navy,rounded corners] (0,-.5) rectangle (6.5,-3.9);
\fill[lightblue] (.15,-.65) rectangle (6.35,-1.05);
\node[anchor=west,font=\sffamily\scriptsize,text=teal] at (.3,-.85) {AUTHORED SCHEMATIC TEXTBOOK EXERCISE};
\node[anchor=west,font=\sffamily\bfseries] at (.4,-1.5) {7. Souligne le verbe.};
\node[anchor=west] at (.4,-2.3) {Le chat dort.};
\draw[gray!55] (.4,-3.1)--(5.9,-3.1);
\node[anchor=west,font=\sffamily\scriptsize,text=amber] at (.4,-3.55) {Original response action: underline by hand};

\node[anchor=north west,font=\sffamily\bfseries,text=navy] at (7.5,0) {B. Recovered information};
\node[draw=navy,rounded corners,fill=lightblue,anchor=north west,text width=5.8cm,align=left,inner sep=9pt] at (7.5,-.5) {\texttt{number: "7"}\\[3pt]\texttt{instruction:}\\\texttt{\ "Souligne le verbe."}\\[3pt]\texttt{statement: "Le chat dort."}\\[3pt]\texttt{hint: null; example: null}};
\draw[->,thick,teal] (6.65,-2.1)--(7.3,-2.1);

\node[draw=teal,rounded corners,text width=12.5cm,align=center,inner sep=8pt] (route) at (6.8,-5.05) {\textbf{C. Adaptation routing}\\Choose a word-selection response; retain all words and the identification task.};
\draw[->,thick,teal] (10.7,-4.05)--(10.7,-4.45);

\node[anchor=north west,font=\sffamily\bfseries,text=navy] at (0,-6.1) {D. Schematic adapted browser view};
\draw[navy,rounded corners] (0,-6.65) rectangle (13.8,-9.8);
\fill[lightblue] (.15,-6.8) rectangle (13.65,-7.2);
\node[anchor=west,font=\sffamily\scriptsize,text=teal] at (.4,-7) {INTERACTIVE RESPONSE -- NO ANSWER PRESELECTED};
\node[anchor=west,font=\sffamily\bfseries] at (.5,-7.8) {Clique sur le verbe.};
\foreach \x/\w in {1.2/Le,3.3/chat,5.4/dort}{\node[draw=teal,rounded corners,minimum width=1.6cm,minimum height=.65cm,text=navy] at (\x,-8.65) {\w};}
\node[anchor=west] at (6.5,-8.65) {.};
\node[anchor=west,font=\sffamily\scriptsize,text=amber] at (.5,-9.4) {Changed response action; unchanged sentence and target operation.};
\draw[->,thick,teal] (6.8,-5.65)--(6.8,-6.4);
\end{tikzpicture}}
''')
p=R/'build/export_figures.py';s=p.read_text(encoding='utf-8').replace("['graphical_abstract','evolution','architecture','evaluation']","['graphical_abstract','evolution','hybrid_extraction','architecture','worked_example','evaluation']").replace("Four separate vector PDFs exported","Six separate vector PDFs exported")
p.write_text(s,encoding='utf-8')
print('Six original vector diagrams prepared; no DigiCPA branch.')
