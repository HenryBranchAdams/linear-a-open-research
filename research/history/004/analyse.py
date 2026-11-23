"""Reproduce descriptive tests, not deciphered meanings or significance claims.
Uses Python's standard library only. All input observations are manually curated.
"""
from __future__ import annotations
import csv
import itertools
import json
from collections import defaultdict, deque
from pathlib import Path
from typing import Any, Iterable
ROOT=Path(__file__).resolve().parent

def load() -> dict[str,Any]:
    return json.loads((ROOT/'data/evidence.json').read_text())

def normalized_sign(s: str) -> str:
    # Only *164 lettered editorial variants are grouped; no semantic synonym merges.
    if s in ('*164a','*164b','*164c','*164d','*164e'):
        return '*164'
    return s

def incidence(records: Iterable[dict], aggregates: Iterable[dict]=()) -> dict[str,set[str]]:
    graph: dict[str,set[str]]=defaultdict(set)
    def link(seal: str, sign: str) -> None:
        a='seal:'+seal; b='sign:'+normalized_sign(sign)
        graph[a].add(b); graph[b].add(a)
    for r in records:
        if r['seal'] and not r['label_uncertain']:
            for label in r['labels']: link(r['seal'],label)
    for a in aggregates: link(a['seal'],a['sign'])
    return dict(graph)

def path(graph: dict[str,set[str]], start: str, goal: str,
         removed: Iterable[str]=()) -> list[str] | None:
    banned=set(removed)
    if start in banned or goal in banned:return None
    q=deque([(start,[start])]);seen={start}
    while q:
        node,p=q.popleft()
        if node==goal:return p
        for nxt in sorted(graph.get(node,())):
            if nxt not in seen and nxt not in banned:
                seen.add(nxt);q.append((nxt,p+[nxt]))
    return None

def single_seal_cuts(graph:dict[str,set[str]], start:str, goal:str) -> list[str]:
    if path(graph,start,goal) is None:return []
    return [n for n in sorted(graph) if n.startswith('seal:') and path(graph,start,goal,[n]) is None]

def one_insertion(a: str,b: str) -> dict | None:
    x=a.split('-'); y=b.split('-')
    if len(x)>len(y): x,y=y,x; a,b=b,a
    if len(y)!=len(x)+1:return None
    positions=[i for i in range(len(y)) if y[:i]+y[i+1:]==x]
    if not positions:return None
    return dict(shorter=a,longer=b,insertions=[dict(index=i,sign=y[i]) for i in positions])

def hand_map(records:list[dict], uncertain_hands:bool=False, uncertain_labels:bool=False) -> dict:
    chosen=[r for r in records if r['seal']=='CMS II.6 142' and r['hand']
            and (uncertain_hands or not r['hand_uncertain'])
            and (uncertain_labels or not r['label_uncertain'])]
    mapping:dict[str,set[str]]=defaultdict(set)
    for r in chosen:mapping[r['hand']].add(r['labels'][0])
    return dict(n_records=len(chosen),mapping={k:sorted(v) for k,v in sorted(mapping.items())},
                violations={k:sorted(v) for k,v in sorted(mapping.items()) if len(v)>1},
                selected_ids=[r['id'] for r in chosen])

def analyse(data:dict) -> dict:
    rs=data['records']; byid={r['id']:r for r in rs}
    if len(byid)!=len(rs):raise ValueError('Duplicate object IDs would inflate counts.')
    graph=incidence(rs,data['aggregate_edges'])
    family=[r for r in rs if r['seal']=='CMS II.6 142']
    unique=sorted({r['labels'][0] for r in family if not r['label_uncertain']})
    contrasts=[]
    for a,b in itertools.combinations(unique,2):
        hit=one_insertion(a,b)
        if hit:
            related=[r for r in family if r['labels'][0] in (a,b)]
            hit.update(records=[r['id'] for r in related],impression_counts=[r['count'] for r in related],
                       secure_same_seal=True,secure_same_hand=all(not r['hand_uncertain'] and r['hand'] for r in related))
            contrasts.append(hit)
    allocations={s['seal']:sum(s['ones_per_impression']) for s in data['allocation']['seals']}
    for s in data['allocation']['seals']:
        if len(s['ones_per_impression'])!=s['impressions']:raise ValueError('Number marks do not match impression count.')
    # Two explicitly constructed direction models retain all measured quantities.
    # They are not an exhaustive model space and are not assigned probabilities.
    direction_models=[]
    for direction in ('inbound_to_recordkeeper','outbound_from_recordkeeper'):
        direction_models.append(dict(direction=direction,allocated_units=allocations,
            total_units=sum(allocations.values()),matches_numeric_observations=True))
    handtests={'strict':hand_map(rs),'accept_doubtful_label':hand_map(rs,uncertain_labels=True),
               'accept_doubtful_hands':hand_map(rs,uncertain_hands=True)}
    withheld_body=sorted(set(data['search_audit']['failed_plain_paths']))
    second_connections=[r['id'] for r in rs if r['kind']=='roundel' and r['seal']=='CMS II.6 110']
    return dict(scope=dict(core_objects=len(rs),auxiliary_records=len(data['auxiliary']),
                ht_roundels_read=len([r for r in rs if r['id'].startswith('HTWc')]),failed_paths=withheld_body),
        fixed_seal=dict(seal='CMS II.6 142',documents=len(family),distinct_primary_labels=len(unique),labels=unique,
                        strict_seal_equals_one_invariant_label=False),
        hand_tests=handtests,
        minimal_pair_search=dict(distinct_labels=len(unique),pairs_examined=len(unique)*(len(unique)-1)//2,
                                 one_sign_insertion_pairs=contrasts,selection_warning='Post-hoc selected seal family; no p-value or discovery-priority claim.'),
        textile_connections={s:dict(path=path(graph,'sign:'+s,'sign:*164'),
                         single_seal_cuts=single_seal_cuts(graph,'sign:'+s,'sign:*164')) for s in ('*301','*74')},
        category_control=dict(seal='CMS V Supp.1A 170',categories=sorted(normalized_sign(x) for r in rs if r['seal']=='CMS V Supp.1A 170' for x in r['labels']),
                              inference='Shared seal establishes association, not lexical equivalence; no unconditional sign-to-name mapping.'),
        allocation=dict(by_seal_as_tabulated=allocations,total=sum(allocations.values()),
                        swapped_seal_assignment_also_tested={k:v for k,v in zip(allocations,reversed(list(allocations.values())))},
                        incoming_and_outgoing_models=direction_models,
                        not_recovered=['commodity','action','direction','names','English sentence']),
        search_for_replication=dict(target_seal='CMS II.6 110',matching_roundels_in_selected_records=second_connections,
             negative_result_is_not_global_absence=True,other_target='CMS II.6 33',
             other_target_result='TELA roundel located, but no *301/*74 nodule for this seal established in the targeted search.'),
        verdict=dict(independently_deciphered_sentence=False,new_word_meaning_established=False,
                     priority_established=False,positive_output='Matched sign contrast and a reproducible dependency audit.'))

def main()->None:
    data=load(); result=analyse(data)
    (ROOT/'results').mkdir(exist_ok=True)
    (ROOT/'results/results.json').write_text(json.dumps(result,indent=2)+'\n')
    with (ROOT/'data/record_index.csv').open('w',newline='') as f:
        fields=['id','kind','labels','seal','count','hand','hand_uncertain','label_uncertain','source','note']
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for r in data['records']:
            row={k:r[k] for k in fields};row['labels']=' | '.join(row['labels']);w.writerow(row)
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
