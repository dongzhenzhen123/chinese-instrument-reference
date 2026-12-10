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

def nearest_pitch(frequency,a4=440):
    """Return a sharp-spelled sounding note and its signed cents deviation."""
    if any(not math.isfinite(v) or v<=0 for v in (frequency,a4)):
        raise ValueError("Frequency and A4 must be positive and finite")
    position=69+12*(math.log2(frequency)-math.log2(a4))
    nearest=math.floor(position+0.5)
    names=("C","C#","D","D#","E","F","F#","G","G#","A","A#","B")
    return names[nearest%12]+str(nearest//12-1),(position-nearest)*100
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
    mode=p.add_mutually_exclusive_group()
    mode.add_argument("--check",action="store_true")
    mode.add_argument("--measured-hz",type=float,help="Compare a sounding frequency to the nearest equal-tempered note")
    args=p.parse_args()
    assert midi("C4")==60 and midi("Bb3")==58 and hz("A4")==440 and hz("A3")==220
    assert abs(hz("D4")-293.664768)<0.0001
    if args.check:
        assert render(440)==(D/"tuning.csv").read_text(encoding="utf-8")
        assert nearest_pitch(442,442)==("A4",0) and nearest_pitch(261.626)[0]=="C4"
        assert abs(nearest_pitch(440*2**(-13/1200))[1]+13)<1e-8
    elif args.measured_hz is not None:
        try:note,cents=nearest_pitch(args.measured_hz,args.a4)
        except ValueError as exc:p.error(str(exc))
        print(f"{note} {cents:+.2f} cents")
    else:print(render(args.a4),end="")
