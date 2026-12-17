from src.checker_state import check
from src.extractor import PassageState
from src.parser import parse


def run(src, facts):
    """facts: {label: {campo: [...]}}; cada fato é localizado pela evidência."""
    script = parse(src)
    states = {}
    for label, p in script.passages.items():
        d = facts.get(label, {})
        for group in d.values():
            for f in group:
                f["line"] = next(n for n, t in p.source if f["evidence"] in t)
        states[label] = PassageState.model_validate(d)
    return sorted((a.category, a.node) for a in check(script, states))


def here(c, ev, mode="physical"):
    return {"characters_present": [{"character": c, "mode": mode, "evidence": ev}]}


def emo(valence, ev):
    return {"emotions": [{"character": "Marco", "emotion": "x", "valence": valence, "intensity": "strong", "evidence": ev}]}


def dies():
    return {"life_status": [{"character": "Marco", "status": "dead", "kind": "event", "evidence": "Marco cai"}]}


LINEAR = '''
define m = Character("Marco")
label start:
    "Marco cai."
    jump b
label b:
    m "Oi."
    jump c
label c:
    m "Tchau."
    return
'''

FORK = '''
default vivo = True
label start:
    menu:
        "Empurrar":
            "Marco cai."
            $ vivo = False
            jump b
        "Poupar":
            jump b
label b:
%s
    return
'''


def test_dead_returns_flagged_once():
    assert run(LINEAR, {"start": dies(), "b": here("Marco", "Oi"), "c": here("Marco", "Tchau")}) == [("E6", "b")]


def test_ghost_is_fine():
    assert run(LINEAR, {"start": dies(), "b": here("Marco", "Oi", "memory")}) == []


def test_merge_is_e9():
    assert run(FORK % '    "Marco sorri."', {"start": dies(), "b": here("Marco", "Marco sorri")}) == [("E9", "b")]


def test_flag_guard_prunes_path():
    src = FORK % '    if vivo:\n        "Marco sorri."'
    assert run(src, {"start": dies(), "b": here("Marco", "Marco sorri")}) == []


def test_item_only_in_one_branch():
    src = '''
label start:
    menu:
        "Pegar":
            "Guardo a chave."
            jump b
        "Ignorar":
            jump b
label b:
    "Abro com a chave do porão."
    return
'''
    f = {"start": {"objects": [{"name": "chave do porão", "action": "acquire", "evidence": "Guardo a chave"}]},
         "b": {"objects": [{"name": "chave", "action": "use", "evidence": "Abro com"}]}}
    assert run(src, f) == [("E10", "b")]


def test_mood_only_next_passage():
    assert run(LINEAR, {"start": emo("negative", "Marco cai"), "b": emo("positive", "Oi")}) == [("E8", "b")]
    assert run(LINEAR, {"start": emo("negative", "Marco cai"), "c": emo("positive", "Tchau")}) == []


def test_counter_loop_terminates():
    src = '''
default n = 0
label start:
    $ n += 1
    menu:
        "De novo" if n < 5:
            jump start
        "Sair" if n >= 2:
            jump fim
label fim:
    return
'''
    assert run(src, {}) == []
