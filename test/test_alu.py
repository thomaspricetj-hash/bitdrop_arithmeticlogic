from arithmeticlogic.alu_engine import ALUEngine


def test_add8_basic():
    engine = ALUEngine("rules/alu_rules_v1.json")
    res = engine.execute("ADD8", 1, 1)
    assert res.value == 2
    assert res.flags["Z"] is False


def test_add8_zero_flag():
    engine = ALUEngine("rules/alu_rules_v1.json")
    res = engine.execute("ADD8", 0, 0)
    assert res.value == 0
    assert res.flags["Z"] is True
