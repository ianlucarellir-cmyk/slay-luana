"""Model the cast from cross sections. Units in metres, front toward -Y."""
import json,sys,base64,struct,os
sys.dont_write_bytecode=True
sys.path.insert(0,os.getcwd())
from studio import *
from math import sin,cos,pi,tau
from mathutils import Euler
gold='ffb83e'
white='fff5e9'
dark='1c1323'
pink='ef216a'
denim='324573'
red='bc153f'
data={}
materials={}
def mesh(label,c,v,f):
    me=bpy.data.meshes.new(label)
    me.from_pydata(v,[],f)
    me.update()
    for face in me.polygons: face.use_smooth=True
    obj=bpy.data.objects.new(label,me)
    collection.objects.link(obj)
    obj.parent=pivot
    if c not in materials:
        mat=bpy.data.materials.new(c)
        mat.diffuse_color=[(k/255)**2.2 for k in bytes.fromhex(c)]+[1]
        mat.roughness=.32 if c in (gold,dark) else .54
        materials[c]=mat
    me.materials.append(materials[c])
    if len(v)>20:
        # The smooth studio surface is render-only. Reduce each game piece separately.
        smooth=obj.modifiers.new('Estúdio','SUBSURF')
        smooth.show_viewport=False
        smooth.render_levels=2
        low=obj.modifiers.new('Jogo','DECIMATE')
        low.show_render=False
        low.ratio=.83 if label in ('Rosto','Mecha','Topete','Franja') else .47

    return obj

def loft(label,c,rows,n=12):
    # z, horizontal and depth radii, optional centre x,y
    v=[];f=[]
    for j,row in enumerate(rows):
        z,a,b,x,y=(list(row)+[0,0])[:5]
        for i in range(n):
            t=tau*i/n
            v.append((x+a*cos(t),y+b*sin(t),z))
            if j:
                k=(j-1)*n+i;l=(j-1)*n+(i+1)%n
                f.append((k,l,l+n,k+n))
    f.extend([tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))])
    return mesh(label,c,v,f)

def oval(label,c,x,y,z,a,b,h,roll=0,n=8,m=5):
    rows=[]
    for i in range(m+1):
        u=pi*(i/m-.5)*.985
        rows.append((h*sin(u),a*cos(u),b*cos(u)))
    o=loft(label,c,rows,n)
    o.location=(x,y,z)
    o.rotation_euler.y=roll
    return o

def strand(label,c,points,n=6,flat=1):
    # Parallel sections along the guide, tapered at both ends.
    v=[];f=[]
    if label in ('Mecha','Coque lateral','Topete','Franja'):
        # Corner-cutting keeps the locks tangent to the forehead.
        points=[points[0]]+[tuple(a*t+b*(1-t) for a,b in zip(l,r))
                           for l,r in zip(points,points[1:]) for t in (.75,.25)]+[points[-1]]
    pts=[Vector(p[:3]) for p in points]
    axis=Vector((0,1,0))
    for j,p in enumerate(pts):
        r=points[j][3]
        tangent=(pts[min(j+1,len(pts)-1)]-pts[max(j-1,0)]).normalized()
        side=axis.cross(tangent).normalized()
        axis=tangent.cross(side).normalized()
        for i in range(n):
            a=i*tau/n
            v.append(p+r*(side*cos(a)+axis*sin(a)*flat))
            if j:
                k=(j-1)*n+i;l=(j-1)*n+(i+1)%n
                f.append((k,l,l+n,k+n))
    f.extend([tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))])
    return mesh(label,c,v,f)

def box(label,c,x,y,z,a,b,h,roll=0):
    v=[(i*a/2,j*b/2,k*h/2) for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    o=mesh(label,c,v,[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,4+(i+1)%4,i+4) for i in range(4)])
    for p in o.data.polygons:p.use_smooth=False
    o.location=(x,y,z);o.rotation_euler.y=roll
    return o

def face():
    loft('Rosto',skin,[(.802,.03,.042,0,-.042),(.817,.103,.11,0,-.037),(.858,.17,.162,0,-.023),(.919,.212,.19,0,-.01),(.995,.224,.2),(1.09,.218,.193),(1.17,.174,.162),(1.219,.096,.105),(1.231,.02,.02)],20)
    oval('Nariz',skin,0,-.201,.926,.019,.016,.014)
    for s in (-1,1):
        oval('Orelha',skin,s*.214,-.008,.921,.039,.03,.052)
        oval('Brinco',gold,s*.223,-.035,.889,.016,.015,.02)
        # Almond-shaped sclera follows the curvature of each cheek.
        for color,dx,depth,z,a,b,h in [(white,.091,-.186,.971,.065,.018,.034),
                (iris,.084,-.205,.974,.033,.009,.033),(dark,.084,-.212,.976,.021,.006,.026),
                (white,.074,-.219,.989,.007,.004,.007)]:
            eye=oval('Olhar',color,s*dx,depth,z,a,b,h,-s*.12,10,5)
            eye.rotation_euler.z=s*.43
        strand('Pálpebra',dark,[(s*.029,-.203,.973,.002),(s*.06,-.211,1.002,.007),(s*.104,-.196,1.008,.008),(s*.145,-.175,.998,.008),(s*.169,-.156,1.009,.001)],5)
        strand('Sobrancelha',brow,[(s*.036,-.202,1.042,.009),(s*.075,-.19,1.05,.016),(s*.119,-.17,1.056,.012),(s*.16,-.141,1.056,.002)],6)
    oval('Lábio','b85648',0,-.188,.888,.042,.01,.012)
    strand('Sorriso','732339',[(-.056,-.178,.898,.002),(-.024,-.195,.895,.004),(.012,-.197,.893,.004),(.049,-.182,.903,.001)],5)

def hairdo():
    oval('Nuca',hair,0,.075,1.051,.246,.177,.21,0,14,8)
    oval('Coroa',hair,0,.004,1.16,.243,.222,.129,0,16,7)
    for s in (-1,1):
        oval('Costeleta',hair,s*.211,0,1.07,.04,.128,.113,s*.10)
    if key=='produtora':
        for i in range(13):
            t=i*tau/13
            oval('Cacho',hair if i%3 else '341e28',.21*cos(t),.18*sin(t),1.173+.022*sin(4*t),.083,.081,.099,t,9,6)
        for i in range(5):
            oval('Cacho alto',hair,(i-2)*.075,-.05,1.27-.012*(i-2)**2,.086,.126,.081,i*.5)
    elif key=='intern':
        for i in range(4):
            y=-.17+i*.053
            strand('Topete',shine if i==1 else hair,[(.199,y*.54,1.083,.029),(.19,y,1.178,.065),
                (.122,y,1.266,.082),(-.012,y,1.293,.079),(-.142,y,1.232,.071),(-.201,y,1.19,.044),
                (-.25,y,1.198,.014),(-.271,y,1.226,.001)],8)
    elif key=='fashionista':
        for i in range(3):
            strand('Franja',shine if i==1 else hair,[(-.178,-.086,1.16,.045),(-.137,-.144,1.265,.064),
                (-.042,-.183,1.27-i*.026,.076),(.096,-.209,1.211-i*.03,.068),(.189,-.166,1.19-i*.027,.05),
                (.234,-.116,1.14-i*.036,.031),(.221,-.1,1.062-i*.018,.003)],9,.92)
    else:
        for s in (-1,1):
            for i in range(3):
                x=part+s*.009*i
                z=1.259-i*.027
                tip=(1.04 if s<0 else 1.09)-.025*i
                strand('Mecha',hair,[(x,-.095,z,.037),(x+s*.066,-.161,z+.014,.068),(s*.164,-.17,z-.035,.066),(s*.219,-.14,tip+.035,.045),(s*.257,-.125,tip,.02),(s*.283,-.112,tip+.021,.002)],9,.91)
        if key=='dra':
            for s in (-1,1):
                strand('Coque lateral',hair,[(s*.188,.06,1.18,.052),(s*.235,.048,1.06,.067),(s*.25,.03,.913,.081),(s*.212,.03,.838,.054),(s*.14,.03,.849,.01)],9,1.65)
            oval('Coque',hair,.04,.17,1.26,.139,.13,.116)
        if key=='stylist':
            hat=oval('Boina',red,.034,0,1.287,.295,.267,.104,-.16,18,8)
            oval('Botão',gold,.021,0,1.395,.019,.018,.021)
            box('Broche',gold,.147,-.235,1.316,.05,.018,.05,.78)

def outfit():
    loft('Pescoço',skin,[(.735,.064,.066),(.84,.057,.055)],10)
    loft('Camisa',shirt,[(.493,.108,.072),(.545,.098,.066),(.64,.103,.073),(.712,.13,.079),(.752,.111,.067),(.781,.056,.053)])
    loft('Cós',pants,[(.442,.13,.086),(.48,.123,.083),(.528,.104,.072)])
    loft('Cinto',dark,[(.487,.124,.085),(.527,.113,.079)])
    box('Fivela',gold,0,-.084,.505,.059,.013,.038)
    box('Couro',dark,0,-.093,.505,.04,.009,.021)
    for s in (-1,1):
        x=s*.088
        loft('Quadril',pants,[(.315,.084 if key=='intern' else .076,.082,x),(.371,.083,.085,x*.93),(.466,.072,.079,x*.7),(.485,.054,.065,x*.63)],10)
        if key=='intern':
            loft('Barra','85a8d5',[(.306,.086,.084,x),(.331,.087,.086,x)],10)
        strand('Braço',skin,[(s*.121,0,.713,.04),(s*.156,0,.621,.042),(s*.184,-.006,.552,.039),(s*.226,-.029,.437,.026)],8)
        strand('Manga',shirt,[(s*.096,0,.742,.026),(s*.133,0,.705,.055),(s*.157,0,.636,.048)]+([(s*.204,-.02,.501,.039)] if key in ('produtora','dra') else []),9)
        oval('Mão',skin,s*.231,-.03,.426,.038,.035,.068,-s*.21)
        oval('Polegar',skin,s*.204,-.054,.433,.016,.016,.034,s*.2,6,4)
        if key in ('dra','produtora','fashionista'):
            box('Lapela',trim,s*.064,-.071,.673,.047,.034,.17,s*.36)
    if key=='intern':
        strand('Alça',red,[(-.104,-.049,.756,.016),(-.041,-.085,.651,.017),(.089,-.092,.513,.017)],5,.44)
        box('Bolsa',red,.064,-.107,.512,.169,.063,.093,-.12)
        box('Fecho',gold,.064,-.144,.531,.043,.015,.025)
        box('Prancheta',denim,-.237,-.077,.44,.155,.028,.211,-.22)
        box('Papel',white,-.237,-.094,.44,.134,.008,.182,-.22)
        for i,c in enumerate([pink,gold,'168994']):
            box('Amostra',c,-.244-i*.007,-.101,.488-i*.032,.088,.012,.021,-.22)
    if key=='fashionista':
        for s in (-1,1):
            for c,d,w in [(gold,-.218,.091),('271934',-.229,.082)]:
                lens=oval('Óculos',c,s*.098,d,.972,w,.015,w*.83,-s*.14,14,6)
                lens.rotation_euler.z=s*.26
            oval('Reflexo','895883',s*.103,-.246,.994,.042,.005,.007,-.46)
        box('Ponte',gold,0,-.232,.981,.057,.013,.013)
        strand('Alça de mão',gold,[(-.32,-.071,.415,.009),(-.309,-.068,.466,.01),(-.254,-.043,.465,.01),(-.211,-.074,.42,.01)])
        box('Clutch',red,-.262,-.075,.372,.166,.074,.122)
        box('Trava',gold,-.262,-.116,.398,.043,.01,.03)
    if key=='produtora':
        for s in (-1,1):
            oval('Fone',dark,s*.25,-.013,.969,.052,.087,.096)
            oval('Fone dourado',gold,s*.283,-.016,.969,.03,.061,.068)
        strand('Microfone',dark,[(.274,-.049,.938,.008),(.236,-.157,.882,.008),(.114,-.207,.889,.008)])
        oval('Cápsula',dark,.113,-.207,.889,.023,.016,.016)
        box('Tablet',dark,-.238,-.079,.447,.161,.031,.219,.18)
        box('Tela','64bfd1',-.238,-.098,.447,.14,.008,.185,.18)
    if key in ('stylist','dra'):
        oval('Gola',trim,0,-.022,.756,.112,.084,.039)
        strand('Lenço',trim,[(.024,-.086,.76,.031),(.043,-.1,.696,.027),(.077,-.11,.631,.004)])
        strand('Alça de mão',dark,[(.322,-.071,.415,.009),(.307,-.068,.466,.01),(.254,-.043,.465,.01),(.211,-.074,.42,.01)])
        box('Maleta',red,.268,-.065,.36,.172,.084,.15)
        box('Trava',gold,.268,-.112,.383,.041,.014,.031)

def leg():
    cloth=skin if key=='intern' else pants
    loft('Perna',cloth,[(-.275,.039,.039),(-.192,.059,.055),(-.134,.066,.061),(-.078,.06,.057),(.026,.079,.078)],10)
    if key=='intern':loft('Meia',white,[(-.297,.043,.047),(-.214,.052,.054)],10)
    loft('Sola',dark,[(-.34,.059,.091,0,-.022),(-.322,.064,.097,0,-.022),(-.305,.063,.097,0,-.022)],12)
    loft('Calçado',shoe,[(-.312,.065,.098,0,-.022),(-.281,.062,.094,0,-.022),(-.262,.053,.069,0,-.011),(-.246,.047,.048)],12)
    box('Fita',gold if key!='intern' else pink,0,-.069,-.267,.094,.018,.014)

def export():
    verts={};indices=[]
    deps=bpy.context.evaluated_depsgraph_get()
    for o in collection.objects:
        if o.parent!=pivot:continue
        me=o.evaluated_get(deps).data
        mat=o.matrix_basis
        rgb=bytes.fromhex(me.materials[0].name)
        for t in me.loop_triangles:
            for idx in t.vertices:
                v=me.vertices[idx]
                x,y,z=mat@v.co
                a,b,c=mat.to_3x3()@(v.normal if me.polygons[t.polygon_index].use_smooth else t.normal)
                packed=struct.pack('<3h3b3s',*[round(k*16000) for k in (-x,z,y)],*[round(k*127) for k in (-a,c,b)],rgb)
                indices.append(verts.setdefault(packed,len(verts)))
    raw=b''.join(verts)+struct.pack('<%dH'%len(indices),*indices)
    return [len(verts),base64.b64encode(raw).decode()]

def group(label):
    obj=bpy.data.objects.new(label,None)
    collection.objects.link(obj)
    return obj

cast=[
 ('intern','c67d56','462130','6f3935','682e21',pink,denim,white,white,.056),
 ('fashionista','a65b3e','181321','33243c','5d281e','261c31','191423','683755',red,-.069),
 ('produtora','814127','261622','482329','48241f','dc1958','281c2c','8c1644',dark,0),
 ('stylist','e6a47c','e6b96d','ffe196','377478','fff6e8','e8d7ca',red,red,-.045),
 ('dra','bf724d','211420','402438','682e21','272032','21192b',white,red,.016)]
for i,(key,skin,hair,shine,iris,shirt,pants,trim,shoe,part) in enumerate(cast):
    brow=hair if key!='stylist' else '784836'
    collection=bpy.data.collections.new(key)
    scene.collection.children.link(collection)
    root=group(key)
    root.location.x=(i-2)*.855
    root.rotation_euler.z=(2-i)*.113
    pivot=group('Tronco')
    pivot.parent=root
    face();hairdo();outfit()
    bpy.context.view_layer.update()
    data[key]=[export()]
    for s in (-1,1):
        pivot=group('Perna')
        pivot.parent=root
        pivot.location=(s*.09,0,.34)
        leg()
    bpy.context.view_layer.update()
    data[key].append(export())
with open('../elenco.js','w') as f:
    f.write('const ELENCO='+json.dumps(data,separators=(',',':'))+';\n')
bpy.context.preferences.filepaths.save_version=0
cam.data.ortho_scale=4.42
scene.render.resolution_x=1800
scene.render.resolution_y=700
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('elenco.blend'),compress=True)
render('elenco',1440,550,4.42)
