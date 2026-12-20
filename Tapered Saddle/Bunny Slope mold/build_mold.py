"""Regenerate with CadQuery 2.x. Dimensions are mm, CAD +Z points into inverted mold."""
from pathlib import Path
import math
import cadquery as cq

OUT = Path(__file__).resolve().parent
SOURCE = OUT.parent / "Bunny Slope attachment.step"
SHRINKAGE = 0.0          # Documented fractional linear shrinkage of the silicone
SIDE_LAND = 18
END_LAND = 12
FLOOR = 9
DOWEL_RADIAL_CLEARANCE = 0.15
COATING_ALLOWANCE = 0.0  # Nominal bare cavity. A coating needs separate calibration.
BRIDGE_Y = 72
BRIDGE_THICKNESS = 8
VENT_RADIUS = 0.8

def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1-x0, y1-y0, z1-z0, cq.Vector(x0,y0,z0))

def bore(x,y,z,r,length,axis=(0,0,1)):
    return cq.Solid.makeCylinder(r,length,cq.Vector(x,y,z),cq.Vector(*axis))

def volume(shape):
    from OCP.BRepGProp import BRepGProp
    from OCP.GProp import GProp_GProps
    props = GProp_GProps()
    BRepGProp.VolumeProperties_s(shape.wrapped, props, 1e-7)
    return props.Mass()

def build():
    source = cq.importers.importStep(str(SOURCE)).val().Solids()[0]
    b = source.BoundingBox()
    part = source.translate((-(b.xmin+b.xmax)/2,-(b.ymin+b.ymax)/2,-142.875))
    part = part.scale(1/(1-SHRINKAGE))
    base = max(part.Faces(), key=lambda f:f.Area())
    aperture, = base.innerWires()
    # Extend the exact rail mouth beyond its deepest tier. The only remaining
    # solid after subtracting the casting must be the stepped rail plug.
    prism = cq.Solid.extrudeLinear(aperture, [], cq.Vector(0,0,42/(1-SHRINKAGE)))
    core, = prism.cut(part).Solids()
    exterior = part.fuse(core).clean()
    if COATING_ALLOWANCE:
        raise ValueError("Bare cavity design. Requalify coated surface offsets before use.")
    b = exterior.BoundingBox()
    width = math.ceil(b.xlen/2 + SIDE_LAND)
    length = math.ceil(b.ylen/2 + END_LAND)
    depth = math.ceil(b.zlen + FLOOR)
    clamp_x = width-8
    tools = []
    stock_void = 0
    for name,lo,hi in [('Toe',-length,0),('Heel',0,length)]:
        stock = box(-width,width,lo,hi,0,depth)
        half = stock.cut(exterior)
        stock_void += volume(stock)-volume(half)
        for x in (-clamp_x,clamp_x):
            for z in (15,depth-16):
                half = half.cut(bore(x,lo-1,z,3.05,hi-lo+2,(0,1,0)))
            half = half.cut(bore(x,(-1 if lo else 1)*BRIDGE_Y,-1,1.65,15))
        # Asymmetric joint dowels and capped, external screwdriver notches.
        for x,z in [(-clamp_x,35),(clamp_x,47)]:
            half = half.cut(bore(x,-9,z,2.5+DOWEL_RADIAL_CLEARANCE,18,(0,1,0)))
        for x in (-width,width-4):
            half = half.cut(box(x,x+4,-1.5,1.5,60,71))
        tools.append((name,half))
    print("Volume audit",stock_void,volume(core),volume(part),volume(exterior),flush=True)
    assert abs(stock_void-volume(core)-volume(part)) < 30
    for y in (-BRIDGE_Y,BRIDGE_Y):
        for x in (-8,8):
            core = core.cut(bore(x,y,-1,1.65,12))
    # Pick the widest printable spot on each exact horizontal terrace, with
    # visible exits clear of both bridge straps. Distances are to terrace edges.
    faces = [f for f in core.Faces() if f.normalAt().z>.99 and f.Area()>100]
    assert len(faces)==6
    for f in faces:
        bb = f.BoundingBox()
        best = None
        vertices, triangles = f.tessellate(.025)
        for tri in triangles:
            center = sum((vertices[i] for i in tri), cq.Vector()) / 3
            x,y = center.x,center.y
            if abs(abs(y)-BRIDGE_Y)<12:
                continue
            point = cq.Vertex.makeVertex(x,y,center.z)
            clearance = min(w.distance(point) for w in f.Wires())
            if best is None or clearance>best[0]:
                best=(clearance,x,y)
        assert best and best[0]>.1
        _,x,y=best
        core=core.cut(bore(x,y,-1,VENT_RADIUS,f.Center().z+2))
        print("Rail vent at",x,y,"depth",round(f.Center().z,2))
    tools.append(('Rail core',core))
    for name,y in [('Toe bridge',-BRIDGE_Y),('Heel bridge',BRIDGE_Y)]:
        bridge=box(-width,width,y-8,y+8,-BRIDGE_THICKNESS,0)
        for x in (-clamp_x,-8,8,clamp_x):
            bridge=bridge.cut(bore(x,y,-BRIDGE_THICKNESS-1,2.2,BRIDGE_THICKNESS+2))
        tools.append((name,bridge))

    assembly=cq.Assembly(name='Bunny Slope mold')
    for name,shape in tools:
        assert shape.isValid() and len(shape.Solids())==1
        assembly.add(shape,name=name)
        if name=='Heel bridge': continue  # Identical tooling. Print two.
        if name in ('Toe','Heel'):
            shape=shape.rotate((0,0,0),(1,0,0),180)
        bb=shape.BoundingBox()
        shape=shape.translate((-bb.xmin,-bb.ymin,-bb.zmin))
        cq.exporters.export(shape,str(OUT/'Print'/((name if 'bridge' not in name else 'Bridge - print two')+'.stl')),tolerance=.035,angularTolerance=.075)
    assembly.save(str(OUT/'Mold assembly.step'))
    print('Cavity mL',volume(part)/1000,'stock half W,L,H',2*width,length,depth)

if __name__=='__main__':
    build()
