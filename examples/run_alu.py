from arithmeticlogic.alu_engine import ALUEngine

engine = ALUEngine("rules/alu_rules_v1.json")

a = 0b00001111
b = 0b00000001

res = engine.execute("ADD8", a, b)
print(f"ADD8: {a:#010b} + {b:#010b} = {res.value:#010b}, flags={res.flags}")

res2 = engine.execute("XOR8", a, b)
print(f"XOR8: {a:#010b} ^ {b:#010b} = {res2.value:#010b}, flags={res2.flags}")
