# SPDX-License-Identifier: MIT
"""Bind pilot subset names to the same pass log, since a bibliography font may join later."""
from font_check import *
from st_binding import font_list,font_record
from trial_review import path
def trial(t):
 p=next(Path('ar_temp','pass2' if t=='debug' else 'fixed1',t).glob('*.pdf'))
 j=DATA/'first_pass'/f'ENGINE_FONTS_{t}.tsv'
 d=path/('ar-pass2' if t=='debug' else 'ar-fixed1')/t
 keys={(r['scope'],r['path']):r['sha256'] for r in read(j) if r['recorder_input']=='1'}
 src=Path('arbuilds' if t=='debug' else 'arfixed',t,'locale/ar',p.name)
 fonts=font_list(src,p.with_suffix('.log').read_text(),keys)
 font_record(d,t,fonts)
 a=inspect(p,d/f'ENGINE_FONTS_{t}.tsv')
 dump(d/'FONTS.tsv','object full_name source_name type format embedded_bytes embedded_sha256 pages ToUnicode map_sha256 input_file input_sha256'.split(),a)
if __name__=='__main__':
 for t in ['complete','complete_machrek','debug']:trial(t)
