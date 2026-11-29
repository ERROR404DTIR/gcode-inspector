#!/usr/bin/env python3
"""Read-only G-code motion summary; no device connection or control."""
import argparse,json,re,sys,math
WORD=re.compile(r"([A-Z])\s*(-?\d+(?:\.\d+)?)",re.I)
def analyze(text,filament_diameter=1.75):
    if filament_diameter<=0: raise ValueError("filament diameter must be positive")
    pos={"X":0.0,"Y":0.0,"Z":0.0,"E":0.0}; unit=1.0; xyz_abs=True; e_abs=True; feed=0.0
    extruded=travel=seconds=0.0; layers=set(); moves=0; warnings=[]
    for line_no,line in enumerate(text.splitlines(),1):
        m=re.search(r";LAYER:\s*(-?\d+)",line)
        if m: layers.add(int(m.group(1)))
        clean=line.split(";",1)[0].split("(",1)[0].strip().upper()
        if not clean: continue
        words={k:float(v) for k,v in WORD.findall(clean)}
        cmd=re.match(r"^([GMT])\s*(\d+)",clean)
        if not cmd: continue
        code=cmd.group(1)+cmd.group(2)
        if code=="G20": unit=25.4; continue
        if code=="G21": unit=1.0; continue
        if code=="G90": xyz_abs=True; continue
        if code=="G91": xyz_abs=False; continue
        if code=="M82": e_abs=True; continue
        if code=="M83": e_abs=False; continue
        if code not in ("G0","G1"): continue
        old=pos.copy()
        for axis in "XYZ":
            if axis in words:
                v=words[axis]*unit; pos[axis]=v if xyz_abs else pos[axis]+v
        if "E" in words:
            v=words["E"]*unit; new_e=v if e_abs else pos["E"]+v
            extruded+=max(0.0,new_e-pos["E"]); pos["E"]=new_e
        distance=math.sqrt(sum((pos[k]-old[k])**2 for k in "XYZ"))
        travel+=distance; moves+=1
        if "F" in words: feed=words["F"]*unit
        if distance and feed>0: seconds+=distance/feed*60
        elif distance and feed<=0: warnings.append(f"line {line_no}: move has no feed rate")
    area=math.pi*(filament_diameter/2)**2
    return {"layers":len(layers),"moves":moves,"extruded_mm":round(extruded,2),"filament_volume_mm3":round(extruded*area,2),"xyz_travel_mm":round(travel,2),"estimated_move_seconds":round(seconds,1),"warnings":warnings}
def main(argv=None):
    p=argparse.ArgumentParser(description="Summarize a G-code file without sending commands to hardware.")
    p.add_argument("file"); p.add_argument("--filament-diameter",type=float,default=1.75); p.add_argument("--json",action="store_true"); a=p.parse_args(argv)
    try: r=analyze(open(a.file,encoding="utf-8",errors="replace").read(),a.filament_diameter)
    except (OSError,ValueError) as e: print(f"error: {e}",file=sys.stderr); return 2
    if a.json: print(json.dumps(r,indent=2))
    else:
        for k,v in r.items(): print(f"{k.replace('_',' ').title():26} {v}")
    return 0
if __name__=="__main__": raise SystemExit(main())
