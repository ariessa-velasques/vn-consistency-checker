from src.checker_structural import check
from src.parser import parse


def cats(src):
    return sorted((a.category, a.node) for a in check(parse(src)))


def test_clean():
    assert cats('''
default x = False
label start:
    "Oi # não é comentário"
    menu:
        "A":
            $ x = True
            jump b
        "B" if x:
            jump b
label b:
    if x:
        "sim"
    else:
        "não"
    return
''') == []


def test_unreachable_and_dead_end():
    assert cats('''
label start:
    menu:
        "A":
            jump a
        "B":
            "nada"
label a:
    jump sumiu
label fim:
    return
''') == [("E1", "fim"), ("E2", "a"), ("E2", "start")]


def test_cycle():
    assert cats('''
label start:
    menu:
        "A":
            jump a
        "B":
            jump fim
label a:
    jump b
label b:
    jump a
label fim:
    return
''') == [("E3", "a")]


def test_cycle_with_exit_is_fine():
    assert cats('''
label start:
    menu:
        "fica":
            jump start
        "sai":
            jump fim
label fim:
    return
''') == []


def test_flags():
    assert cats('''
label start:
    $ inutil = 1
    menu:
        "A":
            $ y = True
            jump c
        "B":
            jump c
label c:
    if y:
        jump fim
    else:
        jump fim
label fim:
    return
''') == [("E4", "start"), ("E5", "c")]
