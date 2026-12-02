"""Offline documentation fixture: not an implementation of the proposed application."""
from pathlib import Path
import re

text = Path("docs/synthetic-walkthrough.md").read_text(encoding="utf-8")
adt, oru = re.findall(r"^\x60{3}hl7\n([\s\S]+?)^\x60{3}$", text, re.MULTILINE)


def inspect(display):
    lines = display.splitlines()
    payload = ("\r".join(lines) + "\r").encode("utf-8")
    assert payload.count(b"\r") == len(lines) and b"\n" not in payload
    return [line.split("|") for line in payload.decode("utf-8").split("\r")[:-1]]


msh, evn, pid, pv1 = inspect(adt)
# The field separator is MSH-1, so split index 8 is MSH-9.
assert (msh[8], msh[11]) == ("ADT^A01^ADT_A01", "2.5.1")
assert evn[0] == "EVN" and pid[3] == "SYN-P-ADT-001^^^BRIDGE-FIXTURE^PI"
assert pid[5] == "Fixture^Aster" and (pv1[2], pv1[19]) == (
    "I", "SYN-V-001^^^BRIDGE-FIXTURE^VN"
)

msh, pid, obr, *obx = inspect(oru)
assert (msh[8], msh[11]) == ("ORU^R01^ORU_R01", "2.5.1")
assert pid[3] == "SYN-P-ORU-001^^^BRIDGE-FIXTURE^PI" and obr[0] == "OBR"
assert all(row[0] == "OBX" for row in obx)
assert [(row[2], row[3], row[5], row[6], row[11]) for row in obx] == [
    ("NM", "GAUGE^Bench gauge^99BRIDGE", "12.5", "ticks", "F"),
    ("ST", "MODE^Bench mode^99BRIDGE", "standby", "", "F"),
]
print("ADT A01 and ORU R01: documented fields and CR separators match.")
