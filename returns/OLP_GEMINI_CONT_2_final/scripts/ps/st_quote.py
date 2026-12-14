# SPDX-License-Identifier: MIT
"""Recover missing quotations from the edition's own historical alignment.
Keep current identifiers, citation locators and typography. Never write to source trees.
"""
from pathlib import Path as P
import json,re,csv,collections
R=P('run/records/ps/structure')
def read(p):
 with open(p,encoding='utf8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,h,rows):
 with p.open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
flags=[r for r in read(R/'base/STRUCTURE.tsv') if r['flags']]
a=collections.defaultdict(list)
for line in open('trees/ps/evidence/ALIGNMENT.jsonl'):
 row=json.loads(line)
 a[row['source_path']].append(row)
def text(i):
 return '\n\n'.join(r['target'].replace('\r','') for r in a[flags[i]['file']])
def quote(i,k=0):
 return re.findall(r'\\begin\{quote\}.+?\\end\{quote\}',text(i),re.S)[k]
def extract(t,b,e):
 return '\n'.join(t.splitlines()[b-1:e])
edits=[]
def add(i,b,e,m,n,s,reason,ltrim='',rtrim=''):
 path=flags[i]['file']
 en=P('trees/en',path).read_text()
 ps=P('trees/ps',path).read_text()
 old=extract(ps,b,e)
 if ltrim:old=old[old.index(ltrim):]
 if rtrim:old=old[:old.index(rtrim)+len(rtrim)]
 assert ps.count(old)==1 and old!=s and len(old)>2,(i,old)
 p=ps.index(old)
 assert '\r' not in s and 'OLCNT' not in s
 edits.append(dict(file=path,start=p,end=p+len(old),en_start=m,en_end=n,english=extract(en,m,n),before=old,after=s,reason=reason,ps_start=b,ps_end=e))
def prefix(i,k=1,j=0):
 t=text(i);idx=t.index(quote(i,j))
 return '\n'.join(t[:idx].splitlines()[-k:])+'\n'
add(0,21,30,22,28,prefix(0).split('د اېډمز')[1].join(['د اېډمز',''])+quote(0),
    'The explanatory substitute discusses two alternative histories but never states the two contrasting Oswald conditionals. The earlier Pashto pair has their distinct verbal moods.','د اېډمز')
add(1,14,22,14,20,'د کراټزر دا بېلګه وګورئ:\n'+quote(1),
    'Kratzer gives two conditional sentences about Goethe. The second has a false consequent, which the following paragraph explains. The summary had already supplied the verdict.','د کراټزر')
add(2,15,27,15,24,prefix(2,2)+quote(2).split(' د نسخې')[0]+'\n'+r'\end{quote}',
    'The question about transitivity and the stated premises and conclusion require all three occurrences of Hoover’s name. The old note on doubled verbs no longer applies to the accepted text.')
add(5,72,78,75,80,'وګورئ چې کواين وړاندې کړې ده:\n'+quote(5),
    'The syntax of the paradox depends on an identical phrase occurring inside and outside the quotation. The added external reference and directions for constructing a sentence displaced that sentence.')
add(6,103,109,103,106,prefix(6,1,1)+quote(6,1),
    'The snow example must repeat the sentence once with quotation marks and once without. The article link and two conditional glosses had replaced this English-language example.')
add(7,20,30,20,36,quote(7),
    'Restore the first-person Warsaw argument with both contrary hypotheses, the specific time and the third value. The abridgment and its separate edition link had replaced the original quotation.')
add(12,53,60,48,57,prefix(12,2)+quote(12),
    'The article opens by calling the cardinal large to a newcomer and questioning any theory asserting that many objects. The paraphrase instead compared the fixed point with traditional large cardinals.')
add(12,61,68,58,68,prefix(12,1,1)+quote(12,1)+'\n'+text(12).split(quote(12,1))[1].strip().split('لار برابروي')[0].rstrip(),
    'The closing question invokes wheels spinning and the subsequent sentence explicitly assigns blame to Replacement. Both had been replaced by a general question of justification.')
add(13,164,174,119,133,'خو د همدې خبرې\n'+prefix(13,2)+quote(13).replace('په عمل کښې انتخاب','په عمل کښې ټاکنه'),
    'Russell’s example begins with the millionaire’s buying habit and ends with a conditional claim about the existence of a class. Both qualifications were lost in the summary.','خو د همدې خبرې')
add(14,246,256,208,216,prefix(14,2)+quote(14),
    'The concluding algebraic aside and Weston’s emphasis on the key step belong before the comparison with three-dimensional space. The replacement had added details about recovering exceptional points.')
add(15,21,28,19,27,'پاټر هم دغه څرګند تعريف کاروي او سمدستي ورپسې داسې وايي:\n'+quote(15),
    'Potter discusses why this ordering was chosen and how hard it is to picture. The discussion of successor and limit stages inserted into that statement is absent in the quotation.','پاټر')
add(16,175,180,160,167,prefix(16)+quote(16),
    'Van Heijenoort characterizes Burali-Forti’s own use of reductio. The missing attribution lead-in and named form of reasoning are present in the aligned Pashto statement.')
add(17,9,16,9,18,'بولوس ئې داسې وړاندې کوي:\n'+quote(17),
    'Boolos qualifies both the absence of undesirable consequences and the adequacy of the theory of infinite numbers. The abridged list lost the distinction between satisfactory and ideal.')
add(18,10,16,10,16,quote(18),
    'Shoenfield explicitly begins with formation in stages and ends with an exclusion clause. The explanatory form began with a choice of predecessors, omitting the opening assertion.')
add(19,21,33,22,38,quote(19).replace('[p.~37]','[pp.~39--40]'),
    'The two paragraphs derive the vicious circles, state both wordings and explain the name of the principle. The shorter account omitted the opening analysis and naming argument. The accepted page range is retained.')
add(20,65,70,61,68,re.sub(r'(?m)^\s*%But if.*\n','\n',quote(20)),
    'Kunen gives a foundational premise and two specific examples of excluded objects. The summary replaced cows and pigs by animals generally. The commented-out example is not reader text.')
add(21,15,49,15,53,prefix(21,2)+quote(21).replace(r'$4$، $5$، \dots ولري',r'\OLPLatinPhrase{$4$, $5$, \dots{}} ولري'),
    'The original invitation to imagine the hotel, both occupancy constraints, the arrival of a guest and the source translation credit were abbreviated. The existing shift diagram and direction control are retained.')
def emit():
 assert len(edits)==17
 assert all(z['after'].count(r'\begin{quote}')==z['after'].count(r'\end{quote}')==1 for z in edits)
 (R/'QUOTES.json').write_text(json.dumps(edits,ensure_ascii=False,indent=1)+'\n')
 print(len(edits),'quotations')
if __name__=='__main__':emit()
