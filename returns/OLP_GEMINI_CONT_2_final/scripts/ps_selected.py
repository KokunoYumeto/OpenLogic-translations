# SPDX-License-Identifier: MIT
"""Direct review of the selected 13 historical statements in the Pashto record."""
from events import *
a=obj(Path('trees/ps/evidence/SOURCE_CORRECTIONS.json'))['actions']
findings=[
(320,'23-39,70-76','23-39,70-78','accepted','Both the proposition and corollary still quantify over valuations and entailments without the historical shared-fragment restriction. The propositional variable has no added universal quantifier.'),
(362,'28-33','27-32','accepted',r'The countermodel at English line 31 and the translation at 30 both use \(\mSat/{M}{!A}[w]\). The negation is already in the accepted source.'),
(366,'40-42,222','40-42,236','repaired','Modal models and the two-premise heading are present. The missing final sentence about the proof after extending the definition is now supplied by ps2-OLNML-035.'),
(368,'35-36,70-75','37-38,72-77','accepted','The first diagram draws the reflexive edge on the second world. The corresponding edge is absent in the second diagram on both sides of the comparison.'),
(372,'40-44','39-43','retained','The fourth item narrows the used prefixes to those applicable to the rule. This matches the fourth-item correction in ES-FORM-13-02. The second item remains unchanged.'),
(401,'19-23','18-22','accepted','The intuitionistic countermodel uses the negative satisfaction command in both languages and leaves the premises true.'),
(410,'42-46','43-47','repaired','The historical replacement of false by negated is outside the errata and open diffs. The adjective was restored in ps2-OLCNT-002. The two displayed entailments still use negation.'),
(416,'67-74,98-109','69-77,102-113','accepted','The sentence applies to every inner sphere and still infers the innermost case. The following paragraph separately describes the infinite descent. No added antecedent condition remains.'),
(502,'60-70','49-51','accepted','The positive-height summary names cases C through D, with the same endpoints as the accepted line 70. The historical extension to the fifth case is absent.'),
(506,'84-107','81-105','repaired','The two strategies and ordinary Cut label agree. Repairs ps2-OLCMP-123a and ps2-OLCMP-123b restore the distinction introducing context-sharing cut and remove the separate gloss after its diagram.'),
(521,'60-73,111-128','56-68,98-122','accepted','Universal introduction uses the eigenvariable condition and preserves the open assumptions. Substitution at existential elimination retains the conclusion and labels recorded for 483-04.'),
(558,'38-40','48-53','accepted','The biography reports 11 August 1995 and age 92 in both versions. The earlier date correction has entered the source.'),
(559,'34-36,43-45','43-46,56-61','accepted','The undecidability result is called the theorem, while the two papers in the reading note refer to the thesis. The order and the paired citation are preserved.')]
rows=[]
for i,el,pl,result,reason in findings:
 x=a[i-1];n=x['source_path']
 key='history-'+str(i)
 def span(d,ranges):
  lines=(Path(d)/n).read_text().splitlines()
  return hashlib.sha256('\n'.join(s for span in ranges.split(',')for s in lines[int(span.split('-')[0])-1:int(span.split('-')[-1])]).encode()).hexdigest()
 rows.append([i,x['id'],n,el,pl,span('trees/en',el),span('work/locale/ps',pl),result,reason])
 add(key,'ps','historical source correction',x['id'],'records/ps/HISTORICAL_READINGS.tsv '+str(i)+', '+n+' English '+el+' Pashto '+pl,reason,kind=review)
write(D/'ps/HISTORICAL_READINGS.tsv','ordinal id file English_lines Pashto_lines English_span_sha256 Pashto_span_sha256 disposition reason',rows)
