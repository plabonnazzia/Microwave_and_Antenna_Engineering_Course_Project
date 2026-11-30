#!/usr/bin/env python3
"""Generate CST construction macros and original SVG drawings from project JSON.
Standard library only. Does not execute CST or compute electromagnetic results.
"""
import csv, json, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def patch_dimensions(f_ghz=0.9, er=4.4, h=1.6):
    c=299792458.0; f=f_ghz*1e9; hm=h/1000
    w=c/(2*f)*math.sqrt(2/(er+1))
    ee=(er+1)/2+(er-1)/2*(1+12*hm/w)**-0.5
    dl=.412*hm*((ee+.3)*(w/hm+.264))/((ee-.258)*(w/hm+.8))
    l=c/(2*f*math.sqrt(ee))-2*dl
    return round(w*1000,3),round(l*1000,3),ee

def validate(c):
    """Reject invalid source or override geometry before generating history."""
    if c.get('topology') not in {'rectangular', 'e_patch', 'triple_slot'}:
        raise ValueError('Unsupported antenna topology')
    p = c.get('parameters', {})
    def number(key, positive=False, nonnegative=False):
        value = p.get(key)
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError(f'{key} must be a finite number')
        if positive and value <= 0:
            raise ValueError(f'{key} must be positive')
        if nonnegative and value < 0:
            raise ValueError(f'{key} must be nonnegative')
        return value
    for key in ['Wp','Lp','Wf','Lf','h','tCu','epsR','sigmaCu','f0','fmin','fmax']:
        number(key, positive=True)
    for key in ['tanD','marginX','marginTop']:
        number(key, nonnegative=True)
    if not p['Wf'] < p['Wp']:
        raise ValueError('Feed width must be smaller than patch width')
    if not p['fmin'] < p['fmax'] or not p['fmin'] <= p['f0'] <= p['fmax']:
        raise ValueError('Require fmin < fmax and fmin <= f0 <= fmax')
    if not 0 < number('feedInsetPort', positive=True) < p['Lf']:
        raise ValueError('Discrete-feed position must lie inside the exposed feed')
    if c['topology'] != 'rectangular':
        number('Ws', positive=True)
    if c['topology'] == 'triple_slot':
        for key in ['g','slotY','L','Lout']:
            number(key, positive=True)
        if p['slotY'] + max(p['L'], p['Lout']) >= p['Lp']:
            raise ValueError('Enclosed slots must end inside the patch')
        if p['g'] + 1.5*p['Ws'] >= p['Wp']/2:
            raise ValueError('Outer slots must lie inside the patch width')
    elif c['topology'] == 'e_patch':
        if not 0 < number('Ls', positive=True) < p['Lp'] or not p['Ws'] < p['Wp']/3:
            raise ValueError('E-shaped slots overlap or exceed the patch')
    for frequency in c.get('farfield_monitors_ghz', []):
        if isinstance(frequency, bool) or not isinstance(frequency, (int,float)) or not math.isfinite(frequency) or not p['fmin'] <= frequency <= p['fmax']:
            raise ValueError('Farfield monitor must lie inside the frequency sweep')


def brick(name,material,x,y,z):
    return '\n'.join(['With Brick',' .Reset',f' .Name "{name}"',' .Component "Antenna"',f' .Material "{material}"',f' .Xrange "{x[0]}", "{x[1]}"',f' .Yrange "{y[0]}", "{y[1]}"',f' .Zrange "{z[0]}", "{z[1]}"',' .Create','End With'])

def macro(c,override=None):
    p=dict(c['parameters']);p.update(override or {})
    validate(dict(c, parameters=p))
    blocks=[]
    def add(title,body):blocks.append((title,body.strip()))
    add('Units and time-domain solver','''With Units
 .Geometry "mm"
 .Frequency "GHz"
 .Time "ns"
End With
ChangeSolverType "HF Time Domain"
With Solver
 .FrequencyRange "fmin", "fmax"
End With''')
    add('FR4 dielectric','''With Material
 .Reset
 .Name "FR4_Model"
 .Type "Normal"
 .Epsilon "epsR"
 .Mue "1"
 .TanD "tanD"
 .TanDFreq "f0"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Colour "0.12", "0.48", "0.39"
 .Create
End With''')
    add('Copper conductor','''With Material
 .Reset
 .Name "Copper_Model"
 .Type "Normal"
 .Epsilon "1"
 .Mue "1"
 .Kappa "sigmaCu"
 .Colour "0.85", "0.57", "0.23"
 .Create
End With''')
    xy=(('-Wp/2-marginX','Wp/2+marginX'),('-Lf','Lp+marginTop'))
    add('Substrate',brick('Substrate','FR4_Model',*xy,('0','h')))
    add('Full ground plane',brick('Ground','Copper_Model',*xy,('-tCu','0')))
    add('Radiating patch',brick('Patch','Copper_Model',('-Wp/2','Wp/2'),('0','Lp'),('h','h+tCu')))
    add('Connected feed',brick('Feed','Copper_Model',('-Wf/2','Wf/2'),('-Lf','1'),('h','h+tCu'))+'\nSolid.Add "Antenna:Patch", "Antenna:Feed"')
    slots=[]
    if c['topology']=='triple_slot':
        slots=[('LeftSlot',('-g-1.5*Ws','-g-0.5*Ws'),('slotY','slotY+Lout')),('CenterSlot',('-Ws/2','Ws/2'),('slotY','slotY+L')),('RightSlot',('g+0.5*Ws','g+1.5*Ws'),('slotY','slotY+Lout'))]
    elif c['topology']=='e_patch':
        slots=[('LeftOpenSlot',('-Wp/6-Ws/2','-Wp/6+Ws/2'),('Lp-Ls','Lp+1')),('RightOpenSlot',('Wp/6-Ws/2','Wp/6+Ws/2'),('Lp-Ls','Lp+1'))]
    for name,x,y in slots:
        add(name,brick(name,'Vacuum',x,y,('h-tCu','h+2*tCu'))+f'\nSolid.Subtract "Antenna:Patch", "Antenna:{name}"')
    add('Radiation boundary','''With Boundary
 .Xmin "expanded open"
 .Xmax "expanded open"
 .Ymin "expanded open"
 .Ymax "expanded open"
 .Zmin "expanded open"
 .Zmax "expanded open"
 .Xsymmetry "none"
 .Ysymmetry "none"
 .Zsymmetry "none"
End With''')
    add('Discrete feed - verify contacts before solving','''With DiscretePort
 .Reset
 .PortNumber "1"
 .Type "SParameter"
 .Impedance "50"
 .Voltage "1"
 .Current "1"
 .SetP1 "False", "0", "-Lf+feedInsetPort", "0"
 .SetP2 "False", "0", "-Lf+feedInsetPort", "h"
 .LocalCoordinates "False"
 .Radius "0"
 .Create
End With''')
    for f in c['farfield_monitors_ghz']:
        add(f'Farfield {f:g} GHz',f'''With Monitor
 .Reset
 .Name "farfield (f={f:g})"
 .Domain "Frequency"
 .FieldType "Farfield"
 .Frequency "{f:g}"
 .Create
End With''')
    add('Fit model view','Plot.ZoomToStructure')
    q=lambda s:'"'+s.replace('"','""')+'"'
    out=["' "+c['name'],"' CST construction macro; mm / GHz.","' Run once in a NEW EMPTY high-frequency 3D project.","' Geometry and feed definitions: see project README and technical notes.",'Option Explicit','','Sub Main()',' Dim hst As String',' If MsgBox("Build this design in the current EMPTY project?", vbOKCancel) <> vbOK Then Exit Sub']
    for k,v in p.items():out.append(f' StoreParameter "{k}", "{v:g}"')
    for title,b in blocks:
        lines=b.splitlines();out+=['',' hst = '+q(lines[0])]
        out+=[' hst = hst & vbCrLf & '+q(s) for s in lines[1:]]
        out+=[' AddToHistory '+q(title)+', hst']
    out+=['',' MsgBox "Construction complete. Inspect port contacts and mesh before simulation.", vbInformation','End Sub','']
    return '\n'.join(out)

def drawing(c):
    p=c['parameters']; w,l,lf=p['Wp'],p['Lp'],p['Lf'];bw=w+2*p['marginX']; bh=l+lf+p['marginTop']
    scale=min(380/bw,420/bh);cx=275;bottom=565
    X=lambda x:cx+x*scale
    Y=lambda y:bottom-(y+lf)*scale
    def rect(x,y,ww,hh,color,stroke='none'):
        return f'<rect x="{X(x):.3f}" y="{Y(y+hh):.3f}" width="{ww*scale:.3f}" height="{hh*scale:.3f}" fill="{color}" stroke="{stroke}"/>'
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="740" viewBox="0 0 1100 740">','<rect width="1100" height="740" fill="#f5f7fb"/>','<rect width="1100" height="105" fill="#142b43"/>','<g font-family="Arial,sans-serif">',f'<text x="38" y="45" font-size="25" font-weight="bold" fill="white">{c["name"]}</text>','<text x="38" y="77" font-size="15" fill="#c8d9eb">Geometry definition · top view · dimensions in mm · nominal target 0.9 GHz</text>',rect(-bw/2,-lf,bw,bh,'#248373','#145b52'),rect(-w/2,0,w,l,'#d79b40'),rect(-p['Wf']/2,-lf,p['Wf'],lf,'#d79b40')]
    if c['topology']=='triple_slot':
        for x,le in [(-p['g']-p['Ws'],p['Lout']),(0,p['L']),(p['g']+p['Ws'],p['Lout'])]:s.append(rect(x-p['Ws']/2,p['slotY'],p['Ws'],le,'#248373'))
    if c['topology']=='e_patch':
        for x in [-w/6,w/6]:s.append(rect(x-p['Ws']/2,l-p['Ls'],p['Ws'],p['Ls'],'#248373'))
    yp=Y(l)-14
    s += [f'<path d="M{X(-w/2):.2f},{yp+7:.2f} V{yp:.2f} H{X(w/2):.2f} V{yp+7:.2f}" fill="none" stroke="#344b61"/>',f'<text x="{cx}" y="{yp-8:.2f}" text-anchor="middle" font-size="14" fill="#233d57">Wp = {w:g}</text>',f'<circle cx="{cx}" cy="{Y(-lf+p["feedInsetPort"]):.2f}" r="4" fill="#d62f42"/>','<text x="550" y="155" font-size="21" font-weight="bold" fill="#142b43">DESIGN PARAMETERS</text>']
    lines=[f'Patch: {w:g} × {l:g}',f'Board: {bw:g} × {bh:g}',f'Feed width / exposed length: {p["Wf"]:g} / {lf:g}',f'FR-4: εr = {p["epsR"]:g}, tanδ = {p["tanD"]:g}',f'Substrate / copper thickness: {p["h"]:g} / {p["tCu"]:g}','Ground: continuous bottom copper','Feed: 50 Ω discrete port (idealized)']
    if c['topology']=='e_patch':lines += [f'Open slots: width {p["Ws"]:g}, length {p["Ls"]:g}','Slot centers: x = ±Wp/6; open at +y edge']
    if c['topology']=='triple_slot':lines += [f'Center slot: {p["L"]:g}; outer slots: {p["Lout"]:g}',f'Slot width: {p["Ws"]:g}; edge gap: {p["g"]:g}',f'Slot lower endpoints: y = {p["slotY"]:g}']
    for i,t in enumerate(lines):s.append(f'<text x="550" y="{190+29*i}" font-size="15" fill="#344b61">{t}</text>')
    s+=['<path d="M38 635 H1062" stroke="#c9d6e3"/>','<text x="38" y="661" font-size="12" font-weight="bold" fill="#344b61">GEOMETRY OVERVIEW · DIMENSIONS IN mm</text>','<text x="38" y="684" font-size="12" fill="#52677c">Coordinate system, materials and feed configuration: see project documentation.</text>','</g></svg>']
    return '\n'.join(s)

def main():
    folders=sorted(ROOT.glob('0[1-3]_*'))
    for folder in folders:
        c=json.loads((folder/'config/design.json').read_text(encoding='utf-8')); validate(c)
        (folder/'macros/build_antenna.mcs').write_text(macro(c), encoding='utf-8')
        (folder/'figures/geometry.svg').write_text(drawing(c), encoding='utf-8')
        with (folder/'config/parameters.csv').open('w',newline='',encoding='utf-8') as f:
            wr=csv.writer(f);wr.writerow(['parameter','value','unit'])
            for k,v in c['parameters'].items():
                unit='GHz' if k in ['f0','fmin','fmax'] else 'S/m' if k=='sigmaCu' else 'dimensionless' if k in ['epsR','tanD'] else 'mm'
                wr.writerow([k,v,unit])
        if c['topology']=='triple_slot':
            for le in [75,76.5,83.65]:
                (folder/f'macros/build_L{str(le).replace(".","p")}.mcs').write_text(macro(c,{'L':le}), encoding='utf-8')
    print(f'Generated {len(folders)} projects. No CST execution performed.')
if __name__=='__main__':main()
