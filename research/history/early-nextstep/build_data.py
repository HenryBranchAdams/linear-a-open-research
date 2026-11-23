"""Recreate the manually curated excerpts. This is not a corpus downloader."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = 'https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/'

def seq(text: str, doubtful: tuple[int, ...] = ()) -> list[dict[str, str]]:
    return [{'sign': s, 'status': 'D' if i in doubtful else 'P'}
            for i, s in enumerate(text.split('-'))]

sources = {
    'IO16': {'url': BASE+'IOZa16.html', 'author': 'John G. Younger',
             'edition': 'Karetsou/Godart/Olivier 2002–2003, pp. 443–444, cited by the mirror',
             'access': 'Transcription and linked low-resolution facsimile inspected. Original two-page article not retrieved.'},
    'IO16_IMAGE': {'url': 'https://raw.githubusercontent.com/mwenge/lineara.xyz/master/images/IOZa16-Facsimile.jpg',
                   'access': 'Rendered in browser; no high-resolution autopsy or fracture measurement.'},
    'IO16_ORIGINAL': {'url': 'https://revistas.usal.es/dos/index.php/0544-3733/article/view/16498/17135',
                      'access': 'Located, but repeated retrieval timed out; content NOT inspected.'},
    'HT9': {'url': BASE+'HT9.html', 'author': 'John G. Younger', 'edition': 'GORILA I, pp. 18–19', 'access': 'Transcription and commentary inspected.'},
    'HT39': {'url': BASE+'HT39.html', 'author': 'John G. Younger', 'edition': 'GORILA I, pp. 74–75', 'access': 'Full mirrored commentary retrieved through Exa.'},
    'HT47': {'url': BASE+'HT47.html', 'author': 'John G. Younger', 'edition': 'GORILA I, pp. 90–91', 'access': 'Transcription and commentary inspected.'},
    'HT119': {'url': BASE+'HT119.html', 'author': 'John G. Younger', 'edition': 'GORILA I, pp. 202–203', 'access': 'Full mirrored commentary retrieved through Exa.'},
    'AP2': {'url': BASE+'APZa2.html', 'author': 'John G. Younger', 'edition': 'GORILA IV, pp. 4–5', 'access': 'Transcription and commentary inspected; no new autopsy.'},
    'DV2020': {'url': 'https://www.researchgate.net/publication/352343395_Names_and_designations_of_people_in_Linear_A_A_contextual_study_of_tablets_HT_85_and_117',
               'doi': '10.2307/j.ctv1q26kwq.9', 'author': 'Brent Davis and Miguel Valério',
               'title': 'Names and Designations of People in Linear A: A Contextual Study of Tablets HT 85 and 117',
               'year': 2020, 'access': 'Author-posted full-text HTML extraction inspected. Linear B comparison is this paper’s proposal, not independently collated here.'},
    'MONTI': {'url': 'https://www.degruyterbrill.com/document/doi/10.1515/kadmos-2022-0005/html',
              'author': 'Orazio Monti', 'title': 'Some observations on the language of Linear A',
              'access': 'Publisher abstract/metadata; not full article.'},
    'THOMAS': {'url': 'https://www.degruyterbrill.com/de/document/doi/10.1515/kadmos-2020-0001/html',
               'author': 'Rose Thomas', 'title': 'Some reflections on morphology in the language of the Linear A libation formula',
               'access': 'Publisher abstract/metadata; not full article.'},
    'DAVIS2026': {'url': 'https://www.cambridge.org/core/books/abs/undeciphered-aegean-scripts/linear-a-syntax-and-orthography/2A6AFD14486F04532021EBBB3557FA1B',
                  'author': 'Brent Davis', 'access': 'Chapter summary only; detailed current prior-art audit incomplete.'}
}

# Only selected complete, multi-sign groups are entered into the search lexicon.
# Broken neighboring groups and one-sign labels are not silently repaired.
lexical_occurrences = []
def add(surface: str, object_id: str, locus: str, source: str, quantity: str | None = None, doubtful: tuple[int, ...] = ()) -> None:
    lexical_occurrences.append({'id': f'{object_id}:{locus}:{surface}', 'object': object_id,
         'locus': locus, 'signs': seq(surface, doubtful), 'left_complete': True,
         'right_complete': True, 'source': source, 'quantity_as_edited': quantity,
         'semantic_role': 'unassigned'})

for text,locus,q in [
    ('SA-RO','a.1',None),('PA-DE','a.2','5JE'),('*306-TU','a.2–3','10'),
    ('DI-NA-U','a.3','4'),('QE-PU','a.3–4','2'),('*324-DI-RA','a.4','2J'),
    ('TA-I-*123','a.4–5','2J'),('A-RU','a.5–6','4E'),('KU-RO','a.6','31JE')]:
    add(text,'HT 9',locus,'HT9',q)
add('TA-I-*123','HT 9','b.4','HT9','2',doubtful=(1,))
add('TA-I-*123','HT 39','.1','HT39','10')
add('KU-PA3-NA-TU','HT 47','a.1–2','HT47','20')
for text,locus,q in [
    ('RI-MI-SI','.2','13'),('KO-JA','.2','10'),('KU-PA3-NA-TU','.3','7'),
    ('JA-*345','.4','10'),('*306-TU','.4','2'),('*327-JU','.4','8'),('KU-RO','.5','160')]:
    add(text,'HT 119',locus,'HT119',q)

fragments = [
    {'id': 'IO Za 16:a:first_group', 'object': 'IO Za 16', 'source': 'IO16',
     'signs': seq('*123'), 'left_complete': False, 'right_complete': True,
     'printed_excerpt': ']*123 • JA-SA-SA-RA-ME • U-NA-RU-KA[',
     'notes': 'Left fracture is not a witnessed word boundary. Final NA-SI of the UNA sequence is restored in the mirror and omitted here. This entry does not presume a commodity or personal name.'},
    {'id': 'AP Za 2:extended_group', 'object': 'AP Za 2', 'source': 'AP2',
     'signs': seq('I-KU-PA3-NA-TU-NA-TE', doubtful=(0,)),
     'left_complete': False, 'right_complete': False,
     'printed_excerpt': ']I?-KU-PA3-NA-TU-NA-TE[',
     'notes': 'Initial I doubtful. The six following signs survive in the consulted transcription. No surviving final boundary after TE. Proposed reordering of fragments is not recorded as an observation.'}
]

# These are candidate readings, NOT extra inscription occurrences.
countermodels = [
    {'id': 'IO16_LOGOGRAM', 'target': fragments[0]['id'], 'signs': seq('*123'),
     'interpretation': 'Standalone sign, possibly the logogram conventionally labelled AROM.',
     'status': 'existing interpretation; semantic value not newly established'},
    {'id': 'IO16_TAI123_ENDING', 'target': fragments[0]['id'], 'signs': seq('TA-I-*123'),
     'interpretation': 'Lost TA-I followed by surviving *123, ending the group attested in HT 9 and HT 39.',
     'status': 'newly investigated counterhypothesis, NOT an attested restoration or priority claim'}
]

# Positions / types are generous hypothetical grants, not inferred ancient syntax.
role_models = [
    {'id': 'GIVE', 'english_template': 'X gives Y', 'layout': ['P','X','Y'],
     'x_type': 'person', 'y_type': 'material', 'x_role': 'source', 'compatible_x_roles': ['agent','source'],
     'relation': 'transfer', 'theme_changes_owner': True,
     'ritual_context_compatible': True, 'requires_sacral_status_change': False},
    {'id': 'RECEIVE', 'english_template': 'X receives Y', 'layout': ['P','X','Y'],
     'x_type': 'person', 'y_type': 'material', 'x_role': 'goal', 'compatible_x_roles': ['goal'],
     'relation': 'transfer', 'theme_changes_owner': True,
     'ritual_context_compatible': True, 'requires_sacral_status_change': False},
    {'id': 'CONSECRATE', 'english_template': 'X consecrates Y', 'layout': ['P','X','Y'],
     'x_type': 'person', 'y_type': 'material', 'x_role': 'agent', 'compatible_x_roles': ['agent','source'],
     'relation': 'sacral_status_change', 'theme_changes_owner': None,
     'ritual_context_compatible': True, 'requires_sacral_status_change': True},
    {'id': 'OWN', 'english_template': 'X owns Y', 'layout': ['P','X','Y'],
     'x_type': 'person', 'y_type': 'material', 'x_role': 'possessor', 'compatible_x_roles': ['possessor'],
     'relation': 'possession', 'theme_changes_owner': False,
     'ritual_context_compatible': True, 'requires_sacral_status_change': False}
]

obj = {
 'metadata': {
   'title': 'Linear A: boundary-aware cross-register counterhypothesis',
   'research_date': '2026-09-04', 'curation': 'Manual, selected primary-edition excerpts; not a complete corpus.',
   'status_legend': {'P': 'preserved according to consulted transcription', 'D': 'doubtful reading',
                     'R': 'restored, not surviving', 'G': 'gap'},
   'quantity_policy': 'Numbers/fraction labels retained as printed strings; no quantities converted into number of named people.',
   'not_done': ['No full-corpus scan', 'No new English sentence deciphered', 'No p-values or likelihood estimates',
                'No blind hold-out experiment', 'No object autopsy', 'No claim of global research priority'],
   'dependency_note': 'Different mirrored pages share an editorial tradition; they are not independent editions.'},
 'sources': sources, 'lexical_occurrences': lexical_occurrences, 'fragments': fragments,
 'countermodels': countermodels,
 'linear_b_comparison': {'source': 'DV2020', 'linear_a': seq('KU-PA3-NA-TU'),
                        'linear_b': seq('KA-PA3-NA-TO'), 'linear_b_object': 'KN As 1516',
                        'classification': 'personal name in cited study',
                        'status': 'published proposed correspondence; two sign labels differ; not the same historical person established'},
 'role_models': role_models,
 'assumed_observations': {'layout': ['P','X','Y'], 'x_type': 'person', 'y_type': 'material',
                         'ritual_context_compatible': True},
 'assumed_observations_status': 'Strong hypothetical grants used for an identifiability check, not verified facts about AP Za 2 or IO Za 16.',
 'conditional_new_evidence': {
    'X_independently_identified_as_source': {'independent_x_role': 'source'},
    'X_independently_identified_as_goal': {'independent_x_role': 'goal'},
    'action_independently_identified_as_consecration': {'requires_sacral_status_change': True}
 },
 'strict_caveat': 'Survival in these small tests means compatibility with encoded constraints, not archaeological truth.'
}
(ROOT/'evidence.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'Wrote {len(lexical_occurrences)} manually curated account occurrences and {len(fragments)} fragments.')
