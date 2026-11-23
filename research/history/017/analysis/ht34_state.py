"""A local replacement model that separates source status, association, and scope."""
from __future__ import annotations
from .ht118_models import nonnegative_integer

def interpret(h: dict, *, association: str='unknown', shared_scope: bool | None=None) -> dict:
    if association not in {'yes','no','unknown'}:
        raise ValueError('association must be yes, no, or unknown')
    if shared_scope is not None and type(shared_scope) is not bool:
        raise ValueError('shared_scope must be True, False, or None')
    entries={x['token']:x for x in h['critical_sequence']}
    if len(entries)!=len(h['critical_sequence']):
        raise ValueError('Duplicate tokens in this restricted fixture')
    for token in ('SA+MU+KU','PA3','KI-RO','7'):
        if token not in entries:
            raise ValueError(f'Missing required token: {token}')
        nonnegative_integer(entries[token]['quantity'],token)
    for token in ('SA+MU+KU','PA3','KI-RO'):
        if entries[token]['status'] not in {'written','written_current'}:
            raise ValueError('This model requires secure current reference, PA3 and base KI-RO')
    extra=entries['7']; status=extra['status']
    if status not in {'erased','written','written_current','unknown'}:
        raise ValueError('Unknown source-state label')
    visible_options=({'erased':{False},'written':{True},'written_current':{True},'unknown':{False,True}})[status]
    associated_options=({'yes':{True},'no':{False},'unknown':{False,True}})[association]
    base=entries['KI-RO']['quantity']; ref=entries['SA+MU+KU']['quantity']; pa=entries['PA3']['quantity']
    quantities=sorted({base+(extra['quantity'] if visible and associated else 0)
                       for visible in visible_options for associated in associated_options})
    conditional_closures={str(q):pa+q==ref for q in quantities}
    values=set(conditional_closures.values())
    if shared_scope is False:
        verdict='not_applicable_without_common_scope'; closes=None
    elif shared_scope is None:
        verdict='conditional_on_unconfirmed_common_scope'; closes=None
    elif len(values)==1:
        closes=next(iter(values)); verdict='closes' if closes else 'does_not_close'
    else:
        verdict='unresolved_source_state_or_association'; closes=None
    return {'reference':ref,'PA3':pa,'source_state_of_seven':status,
            'association_assumption':association,'shared_scope_assumption':shared_scope,
            'current_KI_RO_candidates':quantities,
            'closure_if_common_scope':conditional_closures,
            'closure_verdict':verdict,'current_closes':closes,
            'semantic_status':'No lexical meaning, participant role, or erasure chronology is established.'}
