# SPDX-License-Identifier: MIT
"""Bind each adjusted PDF title to its previous string, physical page and named destination."""
from reader_common import *
import checks,outline_titles,gzip
from outline_archive import ROOT
REASONS={
'5.1':'The first set letter carries a raised zero. The second is a single set letter following the Arabic preposition.',
'5.2':'The second step starts with the set symbol that ended the first and distinguishes its target by the next letter.',
'5.4':'The argument and target of this passage are two distinct set letters with no numeral suffix.',
'16.4':'The satisfaction heading has two empty article positions, before the words for formula and structure. Both leave single spaces.',
'17.4':'The expression of relations heading now has just one space before the last word.',
'30.4':'All three lowercase identifiers of the theorem keep their hyphens without the type declarations.',
'36.3':'The consistency condition now includes omega next to its hyphen in the undecidability heading.',
'36.7':'The last technical term of the extension heading expands to the same Arabic phrase as in the configuration.',
'42.6':'The conversion heading retains the Greek letter alpha without its alphabet selector.',
'42.8':'Equivalence of terms is now qualified by the same alpha as the conversion heading.',
'42.9':'The ordinary reduction label now ends with beta where the title had a trailing space.',
'42.10':'The conversion entry after reduction ends in eta and remains distinct from the earlier alpha conversion.',
'43.2':'Beta precedes the adjective for parallel in the first parallel reduction title.',
'43.3':'The shorter reduction heading below the parallel case has beta at its end.',
'43.4':'The second parallel heading keeps beta and eta together between the noun and its adjective.',
'43.5':'The ordinary composite reduction uses both letters in the same order as the preceding parallel heading.',
'52.2':'The missing capital sigma gives the consistency condition on complete sets, with the hyphen retained.',
'67.1':'The stage symbol keeps its capital identifier and the alpha index, with one underscore separating them in the panel.',
'70.4':'Two Arabic commas now divide the finite, enumerable and uncountable cases.',
'71.5':'The aleph is present between the two words of the fixed-point heading.',
'79.2':'The induction heading includes the set letter and its raised zero after the preposition.',
'84.1':'The representability heading keeps the single capital class identifier and the name of the arithmetic theory.',
'84.2':'The class-of-functions heading retains just its capital class identifier after the Arabic noun phrase.'}
def bind(t):
 p,b,d=paths(t)
 old=ROOT/t/'builds'/p.name;new=d/p.name
 g=load(d/'OUTLINE.json')
 assert sha(d/'OUTLINE.tsv')==g['changes_sha256']
 assert sha(old)==g['previous_sha256'] and sha(new)==g['final_sha256']
 table=read(d/'OUTLINE.tsv');affected=set()
 with fitz.open(old)as a,fitz.open(new)as z:
  former=a.get_toc(False);current=z.get_toc(False)
  assert len(former)==len(current)
  changes=outline_titles.outline(a,p.with_suffix('.toc'))
  assert len(changes)==g['title_count']
  for i,(entry,r)in enumerate(zip(changes,table,strict=True),1):
   assert list(map(str,entry))==list(r.values())
   n,x,sec,key,page,prior,after,why=entry
   previous=former[n-1];revised=current[n-1]
   code='.'.join(str(int(k))for k in sec.split('.'))
   assert previous[1]==prior and revised[1]==after and previous[2:]==revised[2:]
   assert previous[0]==revised[0]and previous[2]==page and revised[3]['nameddest']==key
   assert revised[3]['xref']==x and z.xref_get_key(x,'Title')==('string',after)
   affected.add(n)
   basis=f"builds/{t}/OUTLINE.tsv row {i}, section {code}, object {x}, PDF "+g['final_sha256']
   checks.log(f'nav-title-{t}-{n}','navigation title and destination',p.name+' p. '+str(page),basis,REASONS[code]+f" Entry {n} still resolves to {key} on physical page {page}.")
  assert affected=={i for i,(u,v)in enumerate(zip(former,current,strict=True),1)if u!=v}
  count=a.xref_length()-1
 raw=new.read_bytes()
 priorcert=old.with_suffix('.olp-links.json.gz')
 report=json.loads(gzip.decompress(priorcert.read_bytes()))
 assert sha(priorcert)==g['previous_certificate_sha256']
 assert raw[:g['previous_bytes']]==old.read_bytes()
 assert raw[:report['source_bytes']]==p.read_bytes()
 assert hashlib.sha256(raw[:report['marked_bytes']]).hexdigest()==report['marked_pdf_sha256']
 assert g['all_existing_objects_identical_except_listed_titles'] and g['unchanged_link_actions_and_108dpi_images']
 checks.log('nav-inverses-'+t,'reversible navigation metadata',p.name,f"builds/{t}/OUTLINE.json and OUTLINE.tsv, prior PDF "+g['previous_sha256'],f"Of {count:,} original object slots only {len(affected)} bookmark dictionaries change, exclusively in their title strings. All {g['pages']} page streams, 108 dpi renders and link actions agree. The bytes up to offset {g['previous_bytes']} reproduce the projected PDF. Both shorter prefixes restore the marked and native forms.",kind=checks.auto)
 print(t,len(table),'title entries and object receipt')
if __name__=='__main__':
 for t in sys.argv[1:]:bind(t)
