# SPDX-License-Identifier: MIT
"""For a clean replay with a complete new inspection. No previous observation or image required."""
from reader_common import *
from early_views import notes,save_same,verify
import reader_checks,pages
def bind(t):
 p,b,d=paths(t)
 assert b.parent==Path('fatables')
 root=b/'review'
 assert not (d/'READER_CHECKS.json').exists() and not (d/'RETAINED_VIEWS.tsv').exists()
 assert not (root/'notesMerged.txt').exists(), 'Use new physical observations for this mode.'
 images,_,h=verify(p,root)
 allnotes=notes(root.glob('notes*.txt'))
 assert images.keys()==allnotes.keys() and all(v=='pass' for _,_,v in allnotes.values())
 g=load(d/'GATES.json')
 assert g['automatic_gate'] and h==g['source_pdf_sha256']
 pages.bind(t)
 for file in [root/'SHEETS.tsv',*root.glob('notes*.txt'),*root.glob('sheets/*.png')]:
  save_same(file,d/file.relative_to(root))
 receipts=[[i,'','','',h,g['pdf_sha256'],im,'reviewed on converged rendering']for i,im in images.items()]
 dump(d/'RETAINED_VIEWS.tsv','page prior_pdf_sha256 prior_image_sha256 prior_verdict native_pdf_sha256 pdf_sha256 image_sha256 basis',receipts)
 clips=[]
 for group in ['qed','proof_order','math_tags']:
  folder=R/'structure'/group/t
  if group=='qed':folder=folder/'closeups'
  for file in sorted(folder.glob('*.png')):clips.append([group,file.name,'',sha(file)])
 dump(d/'RETAINED_DETAILS.tsv','group file prior_image_sha256 image_sha256',clips)
 reader_checks.gate(t)
if __name__=='__main__':
 assert __debug__
 for t in sys.argv[1:]:bind(t)
