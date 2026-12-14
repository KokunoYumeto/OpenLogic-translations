# SPDX-License-Identifier: MIT
from events import *
h=Path('depot/OLP_FIVE_SYNC_hub_a5d32002_repo.zip')
msg=Path('depot/OLP_GEMINI_CONT_2_in_001.md')
assert sha(msg)=='59ccc6a66fec415c808585f01145d05d977ada648c469bf4052ea9aaeb723ce2'
assert h.stat().st_size==130506216 and sha(h)=='e59298bd973dcdbb8dd8b43dfa4335af62d4b372f752b7afbc7a6d41cba88b03'
m=obj(Path('depot/hub2/REPO.json'));d=Path('trees/hub2')
files=read(Path('depot/hub2/FILE_LIST.tsv'))
assert len(files)==m['files']==6565 and m['commit'].startswith('a5d32002')
assert {str(x.relative_to(d))for x in d.rglob('*') if x.is_file()}==set(x['path'] for x in files)
for r in files:
 f=d/r['path']
 assert f.stat().st_size==int(r['bytes']) and sha(f)==r['sha256']
write(D/'TELEGRAM_001.tsv','file bytes sha256 purpose',[[msg.name,msg.stat().st_size,sha(msg),'Correct the source of hub patches and replace the old base'],[h.name,h.stat().st_size,sha(h),'Hub revision '+m['commit']+' with 6,565 verified files']])
add('in001-source','shared','telegram 001 item 2','hub '+m['commit'],'records/TELEGRAM_001.tsv and hub FILE_LIST.tsv '+sha(Path('depot/hub2/FILE_LIST.tsv')),'The 130,506,216-byte archive matches the message. All 6,565 entries agree by path, length and digest. Use this hub for all new card changes.')
add('in001-mr','shared','telegram 001 item 3','prior Marathi work','OLP_GEMINI_CONT_2_in_001.md dated 13 December 2026, item 3','The publishing team reports the Marathi tag, manifest and readback are complete. No Marathi work belongs to this run.',kind='carried as background without fault found')
add('in001-change','shared','telegram 001 item 1','maintained legacy catalogue records','OLP_GEMINI_CONT_2_in_001.md and scripts/generate-catalogue.mjs at a5d32002','The publishing team reported a catalogue check rejecting hand edits. Only the maintained card is a patch target. Generated expectations are separate checks.',kind=carry)
print('Verified',m['files'],'hub files at',m['commit'])
