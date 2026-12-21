# one sentence for the README of a language whose text still contains our proposals
EN=' This text still contains corrections of ours that the English text does not have yet (pull requests 470 to 484 and others). They are being taken out; %s.'
LIST='https://github.com/KokunoYumeto/%s/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv'

# Since Gemini's second passes of 20-21 Dec 2026 (merged in each edition) the texts carry none of our proposals any more, so the README
# sentences that said they did are dropped (fork 1, 21 Dec 2026): the English one and the paragraph in the edition's language.
import re as _re
_EN_RE = _re.compile(r' This text still contains corrections of ours that the English text does not have yet \(pull requests 470 to 484 '
                     r'and others\)\. They are being taken out(?:; \[list\]\([^)]*\))?\.')
def drop(r):
    r = _EN_RE.sub('', r)
    return '\n\n'.join(p for p in r.split('\n\n') if 'PROPOSED_CORRECTIONS_CARRIED.tsv' not in p)
