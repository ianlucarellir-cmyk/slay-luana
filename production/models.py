"""Blender 4.3. Coordinates supplied in game space, Y up."""
import bpy, json, os
from math import sin,cos,tau
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
cream='fff1ca'
brass='ffb94d'
ink='392443'
rose='ef346c'
def module(name,x):
    global group
    group=bpy.data.collections.new(name)
    scene.collection.children.link(group)
    group.instance_offset=(x,0,0)

def part(color,verts,faces):
    mesh=bpy.data.meshes.new(group.name)
    mesh.from_pydata([(x,-z,y) for x,y,z in verts],[],faces)
    mesh.validate()
    obj=bpy.data.objects.new(group.name,mesh)
    group.objects.link(obj)
    obj.location=group.instance_offset
    mat=bpy.data.materials.get(color) or bpy.data.materials.new(color)
    mat.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(color)]+[1]
    mesh.materials.append(mat)

def rings(c,x,y,z,n,levels,depth=1,tilt=0):
    vs=[]
    fs=[tuple(range(n))]
    for j,(h,r) in enumerate(levels):
        for i in range(n):
            a=tau*(i+.5)/n
            vs.append((x+r*cos(a),y+h+tilt*r*cos(a),z+r*depth*sin(a)))
            if j:
                k=(j-1)*n+i
                l=(j-1)*n+(i+1)%n
                fs.append((k,k+n,l+n,l))
    fs.append(tuple(reversed(range(len(vs)-n,len(vs)))))
    part(c,vs,fs)

def box(c,x,y,z,w,h,d,slope=0):
    part(c,[(x+a*w/2,y+b*h/2+slope*k,z+k*d/2) for b in (-1,1)
            for a,k in [(-1,-1),(1,-1),(1,1),(-1,1)]],
         [(0,1,2,3),(7,6,5,4)]+[(i,i+4,(i+1)%4+4,(i+1)%4) for i in range(4)])

module('Maison',0)
box('af5266',0,2.9,0,4.6,5.8,3)
box(cream,0,5.75,0,4.95,.32,3.3)
box(rose,0,5.99,0,4.65,.18,3.1)
for u in (-1.42,0,1.42):
    for h in (1.42,4.36):
        box(ink,u,h,-1.52,1.28,2.36,.13)
        box('47759a',u,h,-1.61,1.06,2.14,.08)
        box('9fe8f1',u-.31,h+.28,-1.66,.19,1.53,.03)
        box(brass,u,h+.44,-1.68,1.12,.07,.05)
        box(cream,u,h-1.13,-1.65,1.38,.16,.42)
for i in range(-4,5):
    c=cream if i%2 else rose
    box(c,i*.54,3,-2.04,.54,.13,1.19,.34)
    box(c,i*.54,2.51,-2.59,.54,.32,.12)
box(ink,0,5.92,0,3.85,.09,2.55)
box('ffd997',0,6.11,0,2.3,.17,1.5)
for i in (-1,0,1):
    box('74bfc8',i*.7,6.23,0,.61,.12,1.33)
module('Jardim',7)
rings(ink,0,0,0,8,[(-8.28,.36),(-.72,.24),(-.48,.66)])
rings(brass,0,0,0,8,[(-.49,.66),(-.36,.68)])
rings('185d56',0,0,0,9,[(-.36,.59),(.03,.78),(.37,.45)])
for i in range(6):
    a=tau*i/6
    rings('52bd7c' if i%2 else '219583',.47*cos(a),.12,.47*sin(a),5,[(-.16,.31),(.25,.25),(.5,.04)])
    rings(cream if i%2 else rose,.49*cos(a),.49,.49*sin(a),5,[(0,.15),(.15,.11)])
rings(ink,0,0,0,6,[(.2,.08),(1.24,.065)])
rings(brass,0,0,0,8,[(1.12,.13),(1.23,.29)])
rings('ffedac',0,0,0,8,[(1.23,.25),(1.68,.34)])
rings(ink,0,0,0,8,[(1.68,.41),(1.92,.1)])
rings(brass,0,0,0,6,[(1.92,.09),(2.06,.02)])
module('Boina',10)
rings(ink,0,1.13,0,12,[(-.046,.23),(.02,.24)],1,-.27)
rings(rose,-.035,1.15,0,12,[(-.03,.237),(.039,.289),(.115,.19),(.134,.06)],1,-.27)
rings(brass,-.045,1.29,0,6,[(0,.026),(.05,.023)])
box(brass,.105,1.145,-.223,.072,.056,.035)
module('Bolsa',11)
box(rose,0,.48,.171,.31,.21,.115)
box('ffa2b8',0,.534,.237,.314,.11,.025)
box(brass,0,.485,.256,.064,.054,.022)
# Lança-Estrelas. A winged, enamelled jewellery box with a rotating star.
module('Palco',14)
rings(ink,0,0,0,28,[(0,1.19),(.12,1.25),(.26,1.16)])
rings(brass,0,0,0,28,[(.22,1.21),(.31,1.21),(.36,1.11)])
rings('77215a',0,0,0,28,[(.35,1.1),(.4,1.04),(.41,.65)])
rings(rose,0,0,0,16,[(.4,.59),(.58,.44),(.87,.38)])
for i in range(12):
    a=i*tau/12
    rings(cream,.974*cos(a),.397,.974*sin(a),6,[(0,.069),(.065,.056),(.085,.022)])

module('Estrela',17)
def axial(c,levels,n=24):
    rings(c,0,0,0,n,levels)
    obj=list(group.objects)[-1]
    obj.rotation_euler.x=tau/4
axial(rose,[(-.88,.27),(-.8,.48),(-.64,.58),(-.31,.594),(.28,.5),(.75,.64),(.9,.64)])
axial(cream,[(-.725,.56),(-.655,.6),(-.486,.606)])
axial(brass,[(-.49,.611),(-.422,.611)])
axial(brass,[(.336,.54),(.416,.57)])
axial(cream,[(.654,.625),(.85,.685)])
axial(brass,[(.84,.69),(.99,.69),(1.035,.64)])
axial(ink,[(1.036,.514),(1.044,.51)])
for s in (-1,1):
    for j in range(3):
        x=s*(.825-j*.062)
        z=.07-j*.26
        # Rounded feathers each have a high ridge and a gold lower edge.
        for c,dy,r in [(brass,-.063,1.07),(cream,0,1)]:
            rings(c,x,.15+dy,z,10,[(-.09,.28*r),(.018,.48*r),(.11,.42*r),(.158,.19*r)],.35,.26*s)
            o=list(group.objects)[-1]
            for v in o.data.vertices:
                v.co.y-=(v.co.x-x)*s*.46
    rings(brass,s*.54,.358,-.25,10,[(-.15,.19),(.036,.192),(.07,.165)])
    rings(rose,s*.54,.433,-.25,8,[(0,.125),(.066,.08)])
rings(brass,0,.493,-.062,20,[(-.09,.42),(.06,.439),(.11,.388)])
rings(ink,0,.606,-.062,20,[(0,.359),(.025,.342)])
rings('e42c76',0,.632,-.062,16,[(0,.322),(.042,.301)])

# Themed emblems seen from the high mobile camera.
module('Folha',20)
for i in range(8):
    a=i*tau/8
    rings('3cad76' if i%2 else '15765f',0,0,0,6,[(-.105,.62),(.025,.74),(.14,.39)],.36,.27)
    o=list(group.objects)[-1]
    for v in o.data.vertices:v.co.x+=.68
    o.rotation_euler.z=a
for x,z in [(-.28,0),(.22,.17),(.1,-.25)]:
    rings('ed9b33',x,.12,z,7,[(0,.22),(.22,.224),(.34,.11)])
module('Pata',24)
rings(cream,0,0,0,12,[(-.27,.76),(0,.94),(.24,.82)])
for s in (-1,1):
    rings(cream,s*.59,0,.59,3,[(0,.49),(.23,.48)],1.27)
    rings(rose,s*.59,.235,.59,3,[(0,.29),(.013,.28)],1.3)
    rings(ink,s*.32,.242,0,7,[(0,.09),(.052,.08)],1.45)
rings(rose,0,.242,-.18,3,[(0,.137),(.026,.126)])
module('Flor',27)
for i in range(6):
    a=tau*i/6
    rings(rose,.52*cos(a),0,.52*sin(a),8,[(-.18,.22),(.035,.416),(.235,.315),(.31,.12)])
rings(brass,0,.211,0,9,[(0,.356),(.18,.271),(.24,.13)])
module('Cristal',30)
rings(brass,0,0,0,8,[(-.18,.63),(.02,.82),(.16,.76)])
rings('56ceff',0,0,0,8,[(.16,.686),(.51,.445),(.63,.22)])

# Landmarks. All share the footprint of the boutique, facing the player.
module('Forum',34)
box('ae735e',0,2.51,.37,4.43,5.02,2.47)
box(cream,0,.28,0,4.78,.56,3.4)
for x in (-1.78,-.61,.61,1.78):
    rings(cream,x,.56,-1.29,10,[(0,.36),(.26,.36),(.4,.25),(4.31,.22),(4.52,.34)])
    box(brass,x,4.98,-1.29,.71,.16,.71)
box(cream,0,5.28,0,4.95,.45,3.63)
box(brass,0,5.57,0,4.98,.18,3.69)
part(rose,[(-2.5,5.64,-1.82),(2.5,5.64,-1.82),(0,7,-1.82),(-2.5,5.64,1.82),(2.5,5.64,1.82),(0,7,1.82)],
     [(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)])
for x in (-1.26,1.26):
    box(brass,x,6.39,-1.845,2.91,.13,.14)
    o=list(group.objects)[-1]
    for v in o.data.vertices:v.co.z-=(v.co.x-x)*(.54 if x>0 else -.54)
module('Studio',40)
box(ink,0,2.88,0,4.62,5.76,3.12)
for i in range(3):
    box('427d91',0,1.26+i*1.65,-1.57,4.25,1.29,.09)
    box(cream,0,1.87+i*1.65,-1.72,4.57,.13,.44)
for x in (-1.93,1.93):
    box(rose,x,3.33,-1.68,.16,5.2,.17)
box(rose,0,5.86,0,4.85,.24,3.33)
box(ink,0,6.26,0,3.52,.64,2.21)
box(brass,1.11,6.73,.78,.69,.36,.45)
for c,y,r in [(cream,6.56,1.02),(ink,6.74,.85),('4373bc',6.87,.63),('1c1735',6.91,.4)]:
    rings(c,0,y,0,16,[(0,r),(.16,r*.95)])
rings(cream,-.28,7.07,.21,8,[(0,.14),(.04,.14)])
module('Coroa',46)
rings(brass,0,0,0,10,[(0,.79),(.3,.88),(.49,.92)])
for j in range(5):
    x,z=cos(j*tau/5)*.743,sin(j*tau/5)*.743
    rings(brass,x,.41,z,5,[(0,.405),(.78,.025)])
    rings(rose,x,1.14,z,6,[(0,.118),(.18,.08)])
rings(rose,0,.48,0,10,[(0,.61),(.37,.45),(.51,.16)])

bpy.context.view_layer.update()
data={}
for g in scene.collection.children:
    data[g.name]=[]
    for o in g.objects:
        vs=[]
        for v in o.data.vertices:
            x,y,z=o.matrix_world@v.co-g.instance_offset
            vs.extend(round(a,5) for a in (x,z,-y))
        data[g.name].append(['#'+o.data.materials[0].name,vs,[i for t in o.data.loop_triangles for i in t.vertices]])
with open('../atelier.js','w') as f:
    f.write('const ATELIER='+json.dumps(data,separators=(',',':'))+';\n')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath("atelier.blend"),compress=True)
