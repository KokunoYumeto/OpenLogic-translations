# SPDX-License-Identifier: MIT
"""Verify the accepted native source, measure resources and certify a reader.
Usage: python -B links_launch.py BUILD_ROOT TARGET
"""
import sys,subprocess,json,gzip
from pathlib import Path
from links_geometry import dig
from links import make
from links_cites import details
def launch(build,target):
 assert target in ('complete','complete_machrek','debug')
 dest=Path('run/releases/ar/builds')/target
 gate=json.loads((dest/'NATIVE.json').read_text())
 name='open-logic-'+target.replace('_','-')+'-ar.pdf'
 assert gate['pdf']==name and gate['pages']>0
 src=build/target/'locale/ar'/name
 out=dest/name
 assert dig(src.read_bytes())==gate['sha256']
 assert dig(src.with_suffix('.log').read_bytes())==gate['engine_log']
 assert not out.exists()
 subprocess.run(['bash','run/scripts/resources.sh','Arabic native hyperlink certification '+target],check=True)
 make(src,out)
 cert=out.with_suffix('.olp-links.json.gz')
 a=json.loads(gzip.decompress(cert.read_bytes()))
 assert a['source_pdf_sha256']==gate['sha256']==dig(src.read_bytes())
 assert a['final_pdf_sha256']==dig(out.read_bytes())
 assert a['status']=='pass' and not a['unresolved'] and a['page_count']==gate['pages']
 assert a['all_glyphs_covered_and_foreign_ink_disjoint'] and a['both_complete_byte_inverses_verified']
 assert a['link_count']==sum(p['original_links']+p['added_links']for p in a['pages'])
 details(out,Path('run/records/ar/links')/target)
 print('certificate',dig(cert.read_bytes()),flush=True)
if __name__=='__main__':
 if len(sys.argv)!=3 or not __debug__:raise SystemExit(__doc__)
 launch(Path(sys.argv[1]),sys.argv[2])
