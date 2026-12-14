import bpy,os,math,shutil,tempfile
from mathutils import Vector
from math import radians
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=20
scene.cycles.sample_clamp_indirect=2
scene.cycles.use_denoising=False
scene.render.resolution_percentage=100
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.world=bpy.data.worlds.new('Lavanda')
scene.world.color=(.36,.27,.39)
def focus(o,target):
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def light(x,y,z,w,c):
    bpy.ops.object.light_add(type='AREA',location=(x,y,z))
    l=bpy.context.object
    l.data.energy=w
    l.data.color=c
    l.data.shape='DISK'
    l.data.size=4
    focus(l,(0,0,.65))
light(-2,-3,4,240,(1,.84,.73))
light(3,-2,2,110,(.76,.83,1))
light(0,2,3,350,(1,.66,.82))
bpy.ops.mesh.primitive_plane_add(size=200)
floor=bpy.context.object
m=bpy.data.materials.new('Fundo')
m.diffuse_color=(.45,.31,.46,1)
floor.data.materials.append(m)
bpy.ops.object.camera_add(location=(0,-7,1.7))
cam=scene.camera=bpy.context.object
cam.data.type='ORTHO'
focus(cam,(0,0,.66))
def render(name,w,h,span):
    cam.data.ortho_scale=span
    scene.render.resolution_x=w
    scene.render.resolution_y=h
    scene.render.filepath=os.path.abspath('review/'+name+'.png')
    bpy.ops.render.render(write_still=True)
if __name__=='__main__' and __file__.endswith('studio.py'):
    with tempfile.TemporaryDirectory() as d:
        path=d+'/luana.gltf'
        shutil.copy('../luana.json',path)
        bpy.ops.import_scene.gltf(filepath=path)
        obj=bpy.context.selected_objects[0]
        for i,angle in enumerate([0,35,90,180]):
            o=obj.copy()
            scene.collection.objects.link(o)
            o.scale=(1.3,)*3
            o.location=((i-1.5)*.86,0,.65)
            o.rotation_mode="XYZ"
            o.rotation_euler.z=radians(angle)
        bpy.data.objects.remove(obj,do_unlink=True)
        render('luana-ref',1200,540,3.55)
