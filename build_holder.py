"""Parametric PCB holder (replacement for Whirlpool/Hotpoint W10367348). Run with freecadcmd.
Construction datum: X=0 inner face of snap-side wall, Y=0 inner face of trapezoid-end wall, Z=0 tray floor (inside);
the finished part PCB_Holder is the Y-mirror of the construction shape (see below)."""
import FreeCAD as App, Part, Mesh, MeshPart, os, sys
OUT=os.environ.get("OUT",os.getcwd())
doc=App.newDocument("PCB_holder")
doc.License="CC BY-NC 4.0"; doc.LicenseURL="https://creativecommons.org/licenses/by-nc/4.0/"; doc.CreatedBy="budenga"
V=App.Vector; R=App.Rotation
P=[ # alias, value, source, note
("pcb_l",210,"MEASURED","PCB length"),("pcb_w",58,"MEASURED","PCB width"),("pcb_t",1.6,"MEASURED","PCB thickness"),
("pin_h",4,"MEASURED","Solder pins below PCB"),
("n1",20,"MEASURED","Notch 1 centre from PCB end (15+5)"),("n2",74,"MEASURED","Notch 2 centre"),("n3",136,"MEASURED","Notch 3 centre"),("n4",199,"MEASURED","Notch 4 centre"),
("sup_h",4.5,"DESIGN","PCB support height. Original measured 3.5, but pins measured 4"),
("br_d",13.7,"MEASURED","Bracket depth outside wall"),("tr_base",35.4,"MEASURED","Trapezoid width at wall"),("tr_out",28,"MEASURED","Trapezoid outer width"),
("in_l",211,"PHOTO","Inner length"),("in_w",61.8,"MEASURED","Inner width"),("wall",2,"PHOTO","Wall thickness"),
("tr_c",25.3,"PHOTO","Trapezoid centre Y"),("bx_0",155.2,"PHOTO","Box bracket start Y"),("bx_l",17.8,"PHOTO","Box bracket length"),
("notch_d",1.5,"MEASURED","PCB notch depth: 1.5 to 2 measured, keep the minimum"),
("wall_h",10,"MEASURED","Wall height above inside floor"),("br_tot",19.6,"MEASURED","Bracket total height (underside assumed flush with tray underside)"),("br_h","=br_tot-floor","DERIVED","Bracket top above inside floor"),
("post_h",7.4,"MEASURED","Small hooks/pin/tab above bracket top"),("hook_head",2.4,"PHOTO","L-hook head thickness (from shadow)"),("pin_d",2.2,"PHOTO","Round pin diameter"),
("floor",2,"MEASURED","Floor thickness"),
("foot_h",3.5,"MEASURED","Height of the 6 ribs under the floor"),("hk_h",7.7,"MEASURED","End hook: total drop below tray underside (7.5 to 8 measured)"),("hk_gap",4.1,"MEASURED","End hook: gap between lip and tray underside (4 to 4.1 measured)"),("hk_l",4.9,"PHOTO","End hook: lip reach inwards from inner face of end wall"),
("scr_d",2.8,"PHOTO","Cover screw pilot hole diameter: check against the screw"),("scr_z",7.4,"PHOTO","Cover screw height above inside floor"),("boss_w",7.4,"PHOTO","Screw boss width"),
("rib",2,"DESIGN","Bracket wall/rib thickness"),("clr",0.4,"DESIGN","PCB side clearance"),("zclr",0.3,"DESIGN","PCB top clearance under hooks"),
("hook_w",6,"DESIGN","Hook width"),("hook_o",1.6,"DESIGN","Snap hook overhang"),("fix_o",2.1,"DESIGN","Fixed hook overhang"),("fix_z",0.1,"DESIGN","PCB top clearance under fixed hooks"),("arm_l",22,"DESIGN","Snap arm length"),("arm_t",1.6,"DESIGN","Snap arm thickness"),("slot",1.5,"DESIGN","Slot beside snap arm"),
]
s=doc.addObject("Spreadsheet::Sheet","p")
for c,h in zip("ABCD",("Parameter","Value (mm)","Source","Note")): s.set(c+"1",h)
for i,(a,v,src,n) in enumerate(P,2):
    s.set(f"A{i}",a);s.set(f"B{i}",str(v));s.setAlias(f"B{i}",a);s.set(f"C{i}",src);s.set(f"D{i}",n)
s.setColumnWidth("D",420); doc.recompute()
import re
names=[a for a,*_ in P]
def ex(e):
    e=str(e)
    return re.sub(r"\b([a-z_]\w*)\b",lambda m:"p."+m[1] if m[1] in names else m[1],e)
def box(n,x0,x1,y0,y1,z0,z1):
    o=doc.addObject("Part::Box",n)
    for k,a,b in(("Length",x0,x1),("Width",y0,y1),("Height",z0,z1)): o.setExpression(k,ex(f"({b})-({a})")+" + 0")
    for k,a in zip("xyz",(x0,y0,z0)): o.setExpression("Placement.Base."+k,ex(a)+" + 0")
    return o
def wedge(n,rot,**k):
    o=doc.addObject("Part::Wedge",n)
    o.Placement=App.Placement(V(),rot)
    # valid, large defaults before the expressions take over
    for a,v in k.items(): o.setExpression(a,ex(v)+" + 0")
    return o
def wz(n,bot,top,yb,yt,z0,z1):   # prism tapering along global Z
    return wedge(n,R(V(1,0,0),90),Ymin=z0,Ymax=z1,Xmin=bot[0],Xmax=bot[1],X2min=top[0],X2max=top[1],
        Zmin=f"-({yb[1]})",Zmax=f"-({yb[0]})",Z2min=f"-({yt[1]})",Z2max=f"-({yt[0]})")
def wx(n,x0,x1,c,w0,w1,z0,z1):   # trapezoid tapering along global X
    return wedge(n,R(V(0,0,1),-90),Ymin=x0,Ymax=x1,Xmin=f"-({c})-({w0})/2",Xmax=f"-({c})+({w0})/2",X2min=f"-({c})-({w1})/2",X2max=f"-({c})+({w1})/2",Zmin=z0,Zmax=z1,Z2min=z0,Z2max=z1)
def fuse(n,L): o=doc.addObject("Part::MultiFuse",n);o.Shapes=L;return o
def cut(n,a,b): o=doc.addObject("Part::Cut",n);o.Base=a;o.Tool=b;return o
zb="-floor"; xo="in_w+wall"; pl="(in_l-pcb_l)/2"
# --- tray
shell=cut("Tray_shell",box("Outer","-wall",xo,"-wall","in_l+wall",zb,"wall_h"),box("Cavity",0,"in_w",0,"in_l",0,"wall_h+1"))
A=[shell]
A.append(wz("Raised_wall",("in_w",xo),("in_w",xo),("-0.3","50"),("4.7","45"),"wall_h-0.5","br_h"))
# --- PCB supports, positions from photo
for i,(a,b) in enumerate([(51,57),(80,90.5),(147.2,152),(185.5,193.5)],1): A.append(box(f"Support_snap{i}",-0.5,3.3,a,b,-0.5,"sup_h"))
for i,(a,b) in enumerate([(14.8,17),(78.8,81),(130.5,133),(201.5,204)],1): A.append(box(f"Support_hook{i}",54.1,"in_w+0.5",a,b,-0.5,"sup_h"))
A.append(box("Ledge_trap_end",14.3,49.3,-0.5,4,-0.5,"sup_h")); A.append(box("Ledge_far_end",1.5,50,207.3,"in_l+0.5",-0.5,"sup_h"))
A.append(box("Support_blade",38.4,53.3,176.2,178,-0.5,"sup_h"))
# --- brackets
X0=f"{xo}-0.5"; X1=f"{xo}+br_d"
ti=cut("Trap_frame",wx("Trap_outer",xo,X1,"tr_c","tr_base","tr_out",zb,"br_h"),
  wx("Trap_inner",xo,f"{X1}-rib","tr_c","tr_base-2*rib*1.04","tr_out-2*rib*1.04+(tr_base-tr_out)*rib/br_d","-floor-1","br_h+1"))
# window in the outer face with a tongue (photo 22): a tab of the outer cover appears to sit behind the tongue
A+=[ti]
win=[box("Win_main",f"{X1}-rib-0.1",f"{X1}+1","tr_c-3.3","tr_c+9.7","0.65","br_h-2.7"),
     box("Win_slot_low",f"{X1}-rib-0.1",f"{X1}+1","tr_c-9.3","tr_c-3.2","0.65","2.55"),
     box("Win_slot_high",f"{X1}-rib-0.1",f"{X1}+1","tr_c-9.3","tr_c-3.2","br_h-4.6","br_h-2.7")]
bi=cut("Box_frame",box("Box_outer",X0,X1,"bx_0","bx_0+bx_l",zb,"br_h"),box("Box_inner",xo,f"{X1}-rib","bx_0+rib","bx_0+bx_l-rib","-floor-1","br_h+1"))
A+=[bi,box("Box_divider",f"{xo}+5.5",f"{xo}+7.2","bx_0+rib-0.2","bx_0+bx_l-rib+0.2",zb,"br_h")]
# V ribs of the trapezoid: sheared prisms (taper along X with moving centre)
def vrib(n,c0,c1):
    return wedge(n,R(V(0,0,1),-90),Ymin=X0,Ymax=f"{X1}-rib+0.3",Xmin=f"-({c0})-rib/2",Xmax=f"-({c0})+rib/2",X2min=f"-({c1})-rib/2",X2max=f"-({c1})+rib/2",Zmin=zb,Zmax="br_h",Z2min=zb,Z2max="br_h")
A+=[vrib("V_rib1","tr_c-7.8","tr_c-tr_out/2+rib"),vrib("V_rib2","tr_c+4","tr_c+tr_out/2-rib")]
# --- small parts above the brackets (plan position from photo, height measured)
zt="br_h+post_h"; hx0=f"{xo}-0.5"; hx1=f"{xo}+1.3"
A+=[box("L_hook1_neck",hx0,hx1,"tr_c-8.7","tr_c-6.5","br_h-2",zt),box("L_hook1_head",hx0,hx1,"tr_c-8.7","tr_c-3.1",f"{zt}-hook_head",zt),
    box("L_hook2_neck",hx0,hx1,"tr_c+3.6","tr_c+5.8","br_h-2",zt),box("L_hook2_head",hx0,hx1,"tr_c-0.3","tr_c+5.8",f"{zt}-hook_head",zt)]
pin=doc.addObject("Part::Cylinder","Box_pin"); pin.setExpression("Radius",ex("pin_d/2")); pin.setExpression("Height",ex("br_h+post_h+floor"))
for k,e in zip("xyz",(f"{xo}-1.2","bx_0+pin_d/2",zb)): pin.setExpression("Placement.Base."+k,ex(e)+" + 0")
A+=[pin,box("Pin_web",f"{xo}-1.2",f"{xo}+0.2","bx_0+0.1","bx_0+rib-0.1","wall_h-0.5","br_h"),
    # outward L-hook (photos 15-20): neck on the tray wall, head pointing away from the tray
    box("Box_hook_neck",f"{xo}-1.7",f"{xo}+0.2","bx_0+12.9","bx_0+15","wall_h-0.5",zt),
    box("Box_hook_head",f"{xo}-1.7",f"{xo}+3.7","bx_0+12.9","bx_0+15",f"{zt}-hook_head",zt),
    box("Box_hook_web",f"{xo}-1.7",f"{xo}+0.2","bx_0+12.9","bx_0+bx_l","wall_h-0.5","br_h")]
# --- three small ribs outside the trapezoid-end wall (position from photo, thickened to 1 mm to print)
for i,x in enumerate((1.9,7.4,12.9),1): A.append(box(f"End_rib{i}",f"{x}-0.5",f"{x}+0.5","-wall-1.4","-wall+0.5","-floor-hk_h","wall_h"))
# V ribs are part of the bracket, so the window is cut after everything is fused
# --- screw boss for the outer cover, solid down to the underside so it prints without support; blind at the divider
A.append(box("Screw_boss",f"{xo}+7",f"{X1}-rib+0.2","bx_0+bx_l/2-boss_w/2","bx_0+bx_l/2+boss_w/2",zb,"scr_z+boss_w/2"))
scr=doc.addObject("Part::Cylinder","Screw_hole"); scr.Placement=App.Placement(V(),R(V(0,1,0),90))
scr.setExpression("Radius",ex("scr_d/2")); scr.setExpression("Height",ex("br_d-7.2+1"))
for k,e in zip("xyz",(f"{xo}+7.2","bx_0+bx_l/2","scr_z")): scr.setExpression("Placement.Base."+k,ex(e)+" + 0")
# --- ribs under the floor (photo 23, +-0.5 mm in plan), keep the tray off the oven sheet
zf="-floor-foot_h"
for i,(a,b,c,d) in enumerate([(39.4,51.4,198,200),(47.3,49.3,125.5,146),(48.7,50.7,40.6,61),(20,32.8,10,12),(19.6,21.6,96.3,116.4),(11.9,13.9,137.5,182.9)],1):
    A.append(box(f"Foot{i}",a,b,c,d,zf,"-floor+0.5"))
# --- end hook below the floor (enters the square hole of the oven sheet); three outer ribs run its full height
zh="-floor-hk_h"
A+=[box("End_hook_plate",1.4,13.4,"-wall","0",zh,"-floor+0.5"),box("End_hook_lip",1.4,13.4,"-wall","hk_l",zh,"-floor-hk_gap")]
body=cut("Body",fuse("Body_solid",A),fuse("Bracket_cuts",win+[scr]))
# --- fixed hooks, sitting in the PCB notches (45 deg underside: no support material)
zc=f"(sup_h+pcb_t+fix_z)"; xp="(clr+pcb_w-notch_d+0.3)"; H=[]
for i in range(1,5):
    y0=f"{pl}+n{i}-hook_w/2"; y1=f"{pl}+n{i}+hook_w/2"
    H.append(box(f"Hook_post{i}",xp,"in_w+0.5",y0,y1,-0.5,f"{zc}"))
    H.append(wz(f"Hook_slope{i}",(xp,"in_w+0.5"),(f"{xp}-fix_o","in_w+0.5"),(y0,y1),(y0,y1),zc,f"{zc}+fix_o"))
    H.append(box(f"Hook_top{i}",f"{xp}-fix_o","in_w+0.5",y0,y1,f"{zc}+fix_o",f"{zc}+fix_o+1.2"))
# --- snap arms: bend in the layer plane, separated from the floor by a slot
zc="(sup_h+pcb_t+zclr)"; C=[];S=[]
for i,d in zip(range(1,5),(1,-1,-1,-1)):      # d: direction from free end to root
    y0=f"({pl}+n{i}-hook_w/2)"; y1=f"({pl}+n{i}+hook_w/2)"
    a,b=(y0,f"({y0}+arm_l)") if d==1 else (f"({y1}-arm_l)",y1)
    g0,g1=(f"{y0}-1",y0) if d==1 else (y1,f"{y1}+1")
    lo=f"{y0}-1" if d==1 else a; hi=b if d==1 else f"{y1}+1"
    C.append(box(f"Slot{i}",0,"slot",lo,hi,"-floor-1","wall_h+1"))
    C.append(box(f"Gap{i}","-wall-1","0.1",g0,g1,"-floor-1","wall_h+1"))
    C.append(box(f"Thin{i}","-wall-1","-arm_t",a,b,"-floor-1","wall_h+1"))
    S.append(wz(f"Snap_under{i}",("-1","0.01"),("-1","hook_o"),(y0,y1),(y0,y1),zc,f"{zc}+hook_o"))
    S.append(wz(f"Snap_lead{i}",("-1","hook_o"),("-1","0.2"),(y0,y1),(y0,y1),f"{zc}+hook_o","max(wall_h;%s+hook_o+1.2)"%zc))
final0=fuse("Holder_construction",[cut("Body_slotted",body,fuse("Slots",C))]+H+S); 
# --- reference PCB
pc=box("PCB_board","clr","clr+pcb_w",pl,f"{pl}+pcb_l","sup_h","sup_h+pcb_t")
nt=[box(f"Notch{i}","clr+pcb_w-notch_d","clr+pcb_w+1",f"{pl}+n{i}-5",f"{pl}+n{i}+5","sup_h-1","sup_h+pcb_t+1") for i in range(1,5)]
pcb0=cut("PCB_construction",pc,fuse("Notches",nt))
# Construction coordinates come from photos (Y grows DOWN the image = left-handed frame), so mirror to the real part.
def mirror(n,src):
    o=doc.addObject("Part::Mirroring",n);o.Source=src;o.Normal=V(0,1,0);o.setExpression("Base.y",ex("in_l/2"));return o
final=mirror("PCB_Holder",final0); pcb=mirror("PCB_reference",pcb0)
doc.recompute()
# Handedness: seen from above (component side) with brackets/notches on the right (+X), the trapezoid end and the 15 mm PCB end are at the TOP (+Y).
def solid_at(sh,x,y,z): return sh.isInside(V(x,y,z),1e-4,True)
g=lambda a: float(s.get(a))
xr=g("in_w")+g("wall")+g("br_d")-0.5
assert solid_at(final.Shape,xr,g("in_l")-26,-1) and not solid_at(final.Shape,xr,26,-1),"holder is mirrored"
xe=g("clr")+g("pcb_w")-0.5; top=(g("in_l")+g("pcb_l"))/2; zz=g("sup_h")+.8
assert solid_at(pcb.Shape,xe,top-14,zz) and not solid_at(pcb.Shape,xe,top-16,zz) and solid_at(pcb.Shape,xe,top-26,zz),"PCB is mirrored"
print("handedness OK")
bad=[o.Name for o in doc.Objects if not o.isValid() or (hasattr(o,"Shape") and o.Shape.isNull())]
print("BAD",bad)
sh=final.Shape
print("valid",sh.isValid(),"solids",len(sh.Solids),"bbox",sh.BoundBox,"vol cm3",round(sh.Volume/1000,1))
print("PCB interference mm3",round(sh.common(pcb.Shape).Volume,4))
up=pcb.Shape.copy();up.translate(V(0,0,1.5));print("PCB lifted 1.5 mm hits hooks mm3",round(sh.common(up).Volume,2))
for o in doc.Objects: o.Visibility=o.Name in("PCB_Holder","p")
doc.saveAs(os.path.join(OUT,"pcb_holder_W10367348.FCStd"))
sh2=sh.removeSplitter(); sh2.exportStep(os.path.join(OUT,"pcb_holder_W10367348.step"))
m=MeshPart.meshFromShape(Shape=sh2,LinearDeflection=0.03,AngularDeflection=0.2)
m.write(os.path.join(OUT,"pcb_holder_W10367348.stl"))
print("mesh solid",m.isSolid(),"nonmanifold",m.hasNonManifolds(),"selfint",m.hasSelfIntersections(),m.CountFacets)
if os.environ.get("TMPV"): pcb.Shape.exportStl(os.path.join(os.environ["TMPV"],"pcb.stl"))
