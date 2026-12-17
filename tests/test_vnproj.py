import json

import pytest

from src.checker_structural import check
from src.parser import ParseError, parse, parse_file


def cena(id, title, *falas, vai=None, opcoes=None):
    d = [{"type": "line", "speakerId": q, "text": t} for q, t in falas]
    if opcoes is not None:
        d.append({"type": "choice", "text": "E agora?", "options": [{"text": t, "targetSceneId": x} for t, x in opcoes]})
    return {"id": id, "title": title, "dialogue": d, "nextSceneId": vai}


def abrir(tmp_path, *cenas, start="a"):
    f = tmp_path / "x.vnproj"
    f.write_text(json.dumps({"version": 3, "story": {"startSceneId": start, "scenes": list(cenas)}}), encoding="utf-8")
    return parse_file(f)


def cats(script):
    return sorted((a.category, a.node) for a in check(script))


def test_limpo(tmp_path):
    s = abrir(tmp_path, cena("a", "Início", ("ana_maria", 'Ela disse "não" # e\nsaiu.'), opcoes=[("Ir", "b"), ("Ficar", "c")]),
              cena("b", "Praça", ("", "Sol."), vai="c"), cena("c", "Praça", ("", "")))
    assert list(s.passages) == ["start", "praça", "praça_2"]
    assert list(s.characters.values()) == ["Ana maria"]
    assert s.passages["start"].body[0].text == "Ela disse “não” # e saiu."
    assert len(s.graph()["edges"]) == 3
    assert cats(s) == []


def test_ligacoes_quebradas(tmp_path):
    s = abrir(tmp_path, cena("a", "A", opcoes=[("Sem destino", ""), ("Vai", "b"), ("Vai 2", "c")]),
              cena("b", "B", ("", "x"), vai="sumiu"), cena("c", "C", opcoes=[]), cena("d", "Solta", ("", "x")))
    assert cats(s) == [("E1", "solta"), ("E2", "b"), ("E2", "c"), ("E2", "start")]


@pytest.mark.parametrize("texto", ["{", "{}", '{"story": {"scenes": [], "startSceneId": "a"}}', '{"story": 3}'])
def test_invalido(texto):
    with pytest.raises(ParseError):
        parse(texto)
