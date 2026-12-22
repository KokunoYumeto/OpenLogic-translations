"""Line breaks in the widest Tamil displays: the Tamil phrases (above all the
long 'iff', ஆக இருக்கும்போது, அப்போதும் அப்போது மட்டுமே) make some formulas wider
than the page. Only the layout changes: the same text and formulas, on two lines."""
import re
P='ஆக இருக்கும்போது, அப்போதும் அப்போது மட்டுமே'
def ml(a,b,ind='\t'):
    return '\\begin{multline*}\n%s%s\\\\\n%s%s\n\\end{multline*}'%(ind,a,ind,b)
def sub(pat,rep,t,n,flags=0):
    t2,k=re.subn(pat,rep,t,flags=flags)
    assert k==n,(pat[:60],k,n)
    return t2
def fix(p,t):
    if p.endswith('arithmetization/rationals.tex'):
        t=sub(r'\\\[\n\t(.*?) ?\\text\{ '+P+r', \} ?(.*?)\n\\\]',lambda m:ml(m.group(1)+' \\text{ '+P+',}',m.group(2)),t,2)
        t=sub(r'&\\text\{ '+P+r', \}',lambda m:'&\\text{ '+P+',}\\\\\n\t&\\qquad',t,1)
    elif p.endswith('arithmetization/integers.tex'):
        t=sub(r'\$\$(.*?) ?\\text\{ '+P+r', \} ?(.*?)\$\$',lambda m:ml(m.group(1)+' \\text{ '+P+',}',m.group(2)),t,2)
        t=sub(r'&\\text\{ '+P+r', \}',lambda m:'&\\text{ '+P+',}\\\\\n\t\t&\\qquad ',t,1)
    elif p.endswith('arithmetization/cuts.tex'):
        t=sub(r'\\begin\{align\*\}\n\t(.*?) ?\\text\{ '+P+r', \} ?(.*?)\n\\end\{align\*\}',lambda m:ml(m.group(1)+' \\text{ '+P+',}',m.group(2)),t,1)
    elif p.endswith('sets/unions-and-intersections.tex'):
        t=sub(r'\},\n\\text\{ அதாவது,\}\\\\',lambda m:'},\\\\\n& \\phantom{{}={}}\\text{அதாவது,}\\\\',t,2)
    elif p.endswith('ord-arithmetic/addition.tex'):
        t=sub(r'(\\tuple\{\\alpha_1, \\alpha_2\} \\rlexless \\tuple\{\\beta_1, \\beta_2\})\\text\{ எனில், எனில் மட்டுமே \}&\n(\s*)(\\text\{\$\\alpha_2 \\in \\beta_2\$ ஆகும்; அல்லது\}\\\\)\n(\s*)&(\\text)',
              lambda m:'&'+m.group(1)+'\\text{ எனில், எனில் மட்டுமே}\\\\\n'+m.group(2)+'&\\qquad'+m.group(3)+'\n'+m.group(4)+'&\\qquad'+m.group(5),t,1)
    elif p.endswith('replacement/strength.tex'):
        t=sub(r'\t(n \\lessdot m) \\text\{ அப்போதும் அப்போது மட்டும் \}&(\\text\{ஒன்று \}.*?\\\\)\n\t& (\\text)',
              lambda m:'\t&'+m.group(1)+' \\text{ அப்போதும் அப்போது மட்டும்}\\\\\n\t&\\qquad'+m.group(2)+'\n\t&\\qquad'+m.group(3),t,1)
    elif p.endswith('ordinals/vn.tex') or p.endswith('ordinals/ordtype.tex'):
        n=t.count('\\text{ எனில், எனில் மட்டுமே, }')
        t=sub(r'&\s*\\text\{ எனில், எனில் மட்டுமே, \}\s*',lambda m:'&\\text{ எனில், எனில் மட்டுமே,}\\\\\n\t&\\qquad ',t,n)
    elif p.endswith('basics/isomorphism.tex'):
        t=sub(r'\\\[\n  (\\tuple\{a_1, \\dots, a_n\}\\in \\Assign\{P\}\{M\}) \\quad\\text\{அப்போதும் அப்போது மட்டுமே\}\\quad\n  (.*?)\n  \\\]',
              lambda m:ml(m.group(1)+' \\quad\\text{அப்போதும் அப்போது மட்டுமே}',m.group(2),'  '),t,1)
    elif p.endswith('replacement/finiteaxiomatizability.tex'):
        t=sub(r'\\\[\n\t\t(\\theta\^X \\land X\\text\{ கடப்புப் பண்புடையது\}) (\\land \(\\forall Y \\in X\).*?)\n\t\\\]',
              lambda m:ml(m.group(1),m.group(2),'\t\t'),t,1)
    elif p.endswith('completeness/identity.tex'):
        t=sub(r'\n(\\text\{ \(\$\\Struct\{\\equivclass\{M\}\{\\approx\}\}\$ இன் வரையறையால்\)\}\\\\)',lambda m:'\\\\\n& \\qquad'+m.group(1),t,1)
        t=sub(r' (\\text\{ \(\$\\equivrep\{t\}\{\\approx\}\$ இன் வரையறையால்\)\}\\\\)',lambda m:'\\\\\n& \\qquad'+m.group(1),t,1)
        t=sub(r' (\\text\{ \(\$\\approx\$ இன் வரையறையால்\)\.\})',lambda m:'\\\\\n& \\qquad'+m.group(1),t,1)
    elif p.endswith('machines-computations/combining-machines.tex'):
        t=sub(r'& \\text\{\$q \\in Q\$ மற்றும்\n(\s*)(\$\\delta\(q,\\sigma\)\$ வரையறுக்கப்படவில்லை எனில்\})',lambda m:'& \\text{$q \\in Q$ மற்றும்}\\\\\n'+m.group(1)+'& \\text{'+m.group(2),t,1)
    elif p.endswith('recursive-functions/pr-relations.tex'):
        t=sub(r'& \\text\{\$R_1\(\\vec\{x\}\)\$ பொருந்தி (\$R_0\(\\vec\{x\}\)\$ பொருந்தாவிடில்\}) \\\\',lambda m:'& \\text{$R_1(\\vec{x})$ பொருந்தி}\\\\\n    & \\text{'+m.group(1)+' \\\\',t,1)
        t=sub(r'& \\text\{\$R_\{m-1\}\(\\vec\{x\}\)\$ பொருந்தி முந்தையவை\n(\s*)(எதுவும் பொருந்தாவிடில்\})',lambda m:'& \\text{$R_{m-1}(\\vec{x})$ பொருந்தி முந்தையவை}\\\\\n'+m.group(1)+'& \\text{'+m.group(2),t,1)
    elif p.endswith('replacement/refproofs.tex'):
        t=sub(r'\t(\(\\exists x \\psi_i\(\\overline\{a\}_i, x\)\)\^\{V_\\beta\})\n\t&',lambda m:'\t&'+m.group(1)+'\\\\\n\t&\\quad',t,1)
        t=sub(r'\\\\\n\t&\\text\{ அப்போதும் அப்போது மட்டும் \}',lambda m:'\\\\\n\t&\\quad\\text{ அப்போதும் அப்போது மட்டும் }',t,2)
    return t
