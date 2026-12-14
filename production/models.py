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
