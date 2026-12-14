#!/bin/bash
# SPDX-License-Identifier: MIT
# Compare the inherited and corrected Arabic endmark macros using exactly the same 11 proof contexts.
# This probe compiles no chapter. Run from workspace root with a fresh scratch destination.
set -euo pipefail
base="$PWD"
root="$base/ar_temp/qed-replay"
mkdir "$root"
source runtime/work/tex-env.sh
cache="$TEXMFCACHE"
export PYTHON=python TEXMFCACHE=tex-cache PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
for phase in before after; do
 target="$root/$phase"
 src="$target/locale/ar"
 mkdir -p "$src/tex-cache"
 cp -a "$cache/luatex-cache" "$src/tex-cache/"
 for d in trees/en/*;do
  if [[ "${d##*/}" != locale ]];then ln -s "$base/$d" "$target/";fi
 done
 (cd work/locale/ar && tar -cf - content fonts include photocredits tools open-logic-*.sty open-logic-*.tex open-logic-*.lua latexmkrc COVERAGE.json) |
  tar -C "$src" -xf -
 if [[ $phase = before ]];then cp baseline/ar/open-logic-config.sty "$src/";fi
 x="probe-$phase"
 (
  cd "$src"
  python "$base/run/scripts/revision.py" .
  sha256sum open-logic-config.sty open-logic-complete.tex > ../../inputs.sha256
  sed '/^\\begin{document}/,$d' open-logic-complete.tex > "$x.tex"
  cat >> "$x.tex" <<'TEX'
\begin{document}
نص \textbf{مثال} \textsf{نموذج} \texttt{abc} $!A \land !B$ $x_2^{123}$.
\foreignlanguage{english}{Sample \textsf{sample} \texttt{sample}.}
\begin{proof}
حجة أولى $!A$.
\end{proof}
\begin{proof}
حجة ثانية
\[
 x_2^2=12.
\]
\end{proof}
\clearpage
\begin{proof}
حجة ثالثة
\begin{align*}
x&=2\\
y&=3
\end{align*}
\end{proof}
\begin{proof}
حجة رابعة
\begin{enumerate}
\item جملة.
\item جملة.
\end{enumerate}
\end{proof}
\begin{proof}
\[
a=b
\]
\end{proof}
\begin{proof}
حجة سادسة
\begin{multline*}
x=2\\
y=3
\end{multline*}
\end{proof}
\begin{proof}
حجة سابعة
\begin{align}
x&=2\\
y&=3\notag
\end{align}
\end{proof}
\begin{proof}
حجة ثامنة
\begin{eqnarray*}
x&=&2\\
y&=&3
\end{eqnarray*}
\end{proof}
\begin{proof}
حجة تاسعة
\begin{center}
$x = b$ 
\end{center}
\end{proof}
\begin{proof}
حجة عاشرة
\begin{prooftree}
\AxiomC{$!A$}
\UnaryInfC{$!B$}
\end{prooftree}
\end{proof}
\begin{proof}
حجة أخيرة
\begin{derivation}
1& $!A$ & 2
\end{derivation}
\end{proof}
\end{document}
TEX
  sha256sum "$x.tex" >> ../../inputs.sha256
  latexmk -g -e '$max_repeat=10' -interaction=nonstopmode -halt-on-error "$x.tex" >../../console 2>&1
  sha256sum "$x-ar."{pdf,aux,log} > ../../outputs.sha256
 )
 for f in st_qed st_qed_aux;do python -B "run/scripts/ar/$f.py" --trial "$src/$x-ar.pdf";done
 python -B run/scripts/ar/st_qed_notes.py magnify --trial "$src/$x-ar.pdf"
done
