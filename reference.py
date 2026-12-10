"""Emit tuner reference frequencies in scientific pitch notation, C4 = MIDI 60."""
import argparse
import csv
import io
import json
import math
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def midi(note):
    m=re.fullmatch(r"([A-G])([#b]?)(-?\d+)",note)
    if not m:raise ValueError("Invalid scientific pitch: "+note)
    return 12*(int(m[3])+1)+{"C":0,"D":2,"E":4,"F":5,"G":7,"A":9,"B":11}[m[1]]+{"":0,"b":-1,"#":1}[m[2]]
def hz(note,a4=440):
    if not math.isfinite(a4) or a4<=0:raise ValueError("A4 must be positive and finite")
    return a4*2**((midi(note)-69)/12)
def render(a4):
    s=io.StringIO(newline="");w=csv.writer(s,lineterminator="\n")
    w.writerow(["instrument","string_low_to_high","sounding_note","midi","frequency_hz","reference_low","reference_high","hkco_low","hkco_high","hkco_extreme_high"])
    for item in json.loads((D/"instruments.json").read_text(encoding="utf-8")):
        lo,hi=item["reference_span"]
        strings=item["open_strings"]
        assert sorted(strings,key=midi)==strings and all(midi(lo)<=midi(n)<=midi(hi) for n in strings)
        for i,n in enumerate(strings,1):w.writerow([item["id"],i,n,midi(n),f"{hz(n,a4):.3f}",lo,hi,*item["hkco_sounding_range"],item["hkco_extreme_upper"] or ""])
    return s.getvalue()
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--a4",type=float,default=440)
    p.add_argument("--check",action="store_true");args=p.parse_args()
    assert midi("C4")==60 and midi("Bb3")==58 and hz("A4")==440 and hz("A3")==220
    assert abs(hz("D4")-293.664768)<0.0001
    if args.check:assert render(440)==(D/"tuning.csv").read_text(encoding="utf-8")
    else:print(render(args.a4),end="")
