from src.checker_structural import check
from src.importar import convert
from src.parser import parse


def test_roteiro_real():
    s = parse(convert('''
init python:
    viu = False
define b = Character ("Bia", color="#fff")
image x = "x.png"
label start:
    scene rua:
        zoom 2
    play music "a.ogg"
    b"Oi.{w} Tudo
    bem?" with dissolve
    "???""Quem é?"
    scene casa
    with fade
    menu ajuda:
        "Ajudar?"
        "Sim":
            $viu = True
            $ renpy.pause(1)
            jump fim
        "Não" if not viu:
            pass
    "Ela ficou."
label  meio:
    while viu != True:
        "Espera."
label fim:
    "Fim."
return
'''))
    assert list(s.passages) == ["start", "start_2", "ajuda", "meio", "fim"]
    assert [(x.speaker, x.text) for x in s.passages["start"].body[:2]] == [("b", "Oi. Tudo bem?"), ("x1", "Quem é?")]
    assert s.characters == {"b": "Bia", "x1": "???"}
    assert s.defaults == {"viu": "False"}
    # sem destino, a cena continua na seguinte
    assert [(e["from"], e["to"]) for e in s.graph()["edges"]] == [
        ("start", "start_2"), ("start_2", "ajuda"), ("ajuda", "fim"), ("ajuda", "meio"), ("meio", "fim")]
    assert check(s) == []
