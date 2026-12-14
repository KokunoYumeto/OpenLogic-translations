# SPDX-License-Identifier: MIT
"""Two English passages found by the Latin-word scan. Preserve citations and Newton's Latin."""
from st_repair import *
if __name__=='__main__':
 f='content/history/set-theory/infinitesimals.tex'
 rp(f,(62,68),(68,74),r"""أُسلّم بأننا قد نجعل العلامات تدل على أي شيء أو لا تدل على شيء،
وبأن~$\beta$ في الترميز الأصلي $c + \beta$ قد تدل، تبعًا لذلك،
على زيادة أو لا تدل على شيء. ولكن أيًا كان المعنى الذي تجعلها تدل
عليه، وجب أن تلتزمه في استدلالك وألا تبني حجتك على معنيين،
فذلك مغالطة بيّنة. (\citealt[\S{}XIII]{Berkeley1734}،
غُيّرت المتغيرات لتوافق النص السابق)""",'The entire first Berkeley quotation and its editorial parenthesis remained in English between the Arabic introduction and the defenders’ response. Render the contrast between an increment and nothing, and the objection to equivocation.')
 rp(f,(76,78),(83,85),r"""يقال لنا إن \foreignlanguage{english}{\emph{in rebus mathematicis errores qu\`{a}m minimi
non sunt contemnendi}}. [في الرياضيات، حتى أصغر الأخطاء لا يجوز
إهمالها.] \citep[\S{}IX]{Berkeley1734}""",'The paragraph before the second quotation introduces a reply, and the paragraph after it attributes the italic words to Newton. Neither supplied Berkeley’s English introduction or the gloss on his Latin. Translate both while retaining the Latin text and source reference.')
 emit('_QUOTES','ST-Q-')
