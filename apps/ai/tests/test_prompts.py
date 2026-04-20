from app.prompts import parse_soap


def test_parse_soap_full() -> None:
    raw = (
        "### Subjective\nPatient reports cough.\n"
        "### Objective\nT 37.2.\n"
        "### Assessment\nViral URI.\n"
        "### Plan\nRest, fluids.\n"
    )
    out = parse_soap(raw)
    assert out["subjective"].startswith("Patient")
    assert "Viral" in out["assessment"]
    assert out["plan"] == "Rest, fluids."


def test_parse_soap_missing() -> None:
    out = parse_soap("no sections here")
    assert all(v == "Not documented" for v in out.values())
