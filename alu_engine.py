import json
from dataclasses import dataclass
from typing import Dict, Any, Optional


@dataclass
class ALUResult:
    value: int
    flags: Dict[str, bool]
    meta: Dict[str, Any]


class ALUEngine:
    def __init__(self, rule_file: str):
        with open(rule_file, "r") as f:
            self.rules = json.load(f)

        self.ops = self.rules["operations"]
        self.width = self.rules["width"]

        self.mask = (1 << self.width) - 1

    def execute(self, op_name: str, a: int, b: Optional[int] = None) -> ALUResult:
        if op_name not in self.ops:
            raise ValueError(f"Unknown operation: {op_name}")

        op = self.ops[op_name]
        kind = op["kind"]

        a &= self.mask
        if b is not None:
            b &= self.mask

        if kind == "ADD":
            raw = a + (b or 0)
            value = raw & self.mask
            carry = raw >> self.width
            flags = {
                "Z": value == 0,
                "C": bool(carry),
            }

        elif kind == "SUB":
            raw = (a - (b or 0)) & (self.mask * 2 + 1)
            value = raw & self.mask
            borrow = a < (b or 0)
            flags = {
                "Z": value == 0,
                "B": borrow,
            }

        elif kind == "XOR":
            value = (a ^ (b or 0)) & self.mask
            flags = {
                "Z": value == 0,
            }

        elif kind == "AND":
            value = (a & (b or 0)) & self.mask
            flags = {
                "Z": value == 0,
            }

        elif kind == "OR":
            value = (a | (b or 0)) & self.mask
            flags = {
                "Z": value == 0,
            }

        elif kind == "NOT":
            value = (~a) & self.mask
            flags = {
                "Z": value == 0,
            }

        else:
            raise ValueError(f"Unsupported kind: {kind}")

        meta = {
            "op": op_name,
            "kind": kind,
            "width": self.width,
        }

        return ALUResult(value=value, flags=flags, meta=meta)
