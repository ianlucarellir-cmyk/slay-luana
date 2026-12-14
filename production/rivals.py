"""Syndicate collection. Use the same head, construction and binary format as the cast."""
import sys,os,json
sys.dont_write_bytecode=True
sys.path.insert(0,os.getcwd())
import elenco as e
from elenco import bpy,scene,cam,render,oval,box,loft,strand,group,gold,dark,white,red,pi,tau,sin,cos
from mathutils import Vector
jade='24dbaa'
plum='3a1954'
ice='a4eaff'
ruby='db2546'
profiles=[
 ('grunt','be7446','38243a','899234','482c41','f8aa31'),
 ('ajustinho','e0a477','ede6da','147769','47213d','ffcc46'),
 ('diretor','7f442f','151128','482565','211a38','e68428'),
 ('advogado','bc7552','532032','223760','272541','e94b50'),
 ('fiscal','854631','24172d','114c55','222138','24dfac'),
 ('aprovou','e8a075','782040','533289','30204b','29dfa8'),
 ('urgente','bf4845','4b1931','7a122f','341630','ff8626'),
 ('rei','b87752','f6e7c8','581780','301538','efb54a'),
 ('comite','da8d64','301537','242754','171b38','f45174'),
 ('premium','a86039','1d1325','661c34','201726','ffbe47'),
 ('briefing','b27b5c','29213a','344b91','1f214a','ffc143'),
 ('tribunal','78402a','f6eada','2e213e','281934','cc234b'),
 ('revisao','b46fa9','241438','32103f','210d32','ff397e')]
def gem(x,y,z,c,r):
    return oval('Pedra',c,x,y,z,r,r*.61,r,0,7,4)
def band(z,r,c,h=.045):
    loft('Aro',c,[(z,r,r),(z+h,r*.99,r*.99)],16)
def visor(x,z,r,tint):
    for c,y,m in [(gold,-.213,1),(tint,-.225,.86)]:
        oval('Lente',c,x,y,z,r*m,.015,r*m*.83,0,12,5).rotation_euler.z=x*2.6
    oval('Brilho',white,x-.009,-.239,z+.019,.022,.004,.004,-.62)
def crown(c):
    band(1.19,.251,gold,.079)
    for i in range(7):
        t=tau*i/7-pi/2
        x,y=.221*cos(t),.221*sin(t)
        loft('Diadema',gold,[(1.25,.113,.091,x,y),(1.38+.057*(i==0),.011,.011,x*1.2,y*1.2)],5)
        gem(x*1.2,y*1.2,1.38+.057*(i==0),c,.027)
    gem(0,-.26,1.249,c,.055)
def watch(x,y,z,r):
    for i,(t,c) in enumerate([(1,dark),(.91,gold),(.76,white)]):
        oval('Relógio',c,x,y-.017*i,z,r*t,.03,r*t,0,14,5)
    for a in (-.16,1.92):
        box('Ponteiro',dark,x+.27*r*sin(a),y-.067,z+.27*r*cos(a),.014,.011,r*.54,a)
    gem(x,y-.078,z,ruby,.016)
def head():
    start=set(e.collection.objects)
    e.face()
    for o in set(e.collection.objects)-start:
        if o.name.startswith('Sobrancelha'):
            for v in o.data.vertices:v.co.z+=(abs(v.co.x)-.095)*.29
        if o.name.startswith('Sorriso'):
            for v in o.data.vertices:v.co.z=1.787-v.co.z
    oval('Cabelo',hair,0,.064,1.061,.24,.167,.216,0,12,7)
    oval('Topo',hair,0,0,1.165,.235,.207,.112,0,14,7)
    for s in [-1,1]:
        oval('Têmpora',hair,s*.206,.01,1.053,.043,.126,.111)
    if key in ('ajustinho','tribunal','rei'):
        for s in [-1,1]:
            for j in range(3 if key!='tribunal' else 5):
                oval('Cacho',hair,s*.226,-.024,1.104-j*.073,.061,.13,.065)
    elif key not in ('grunt','premium','fiscal','urgente'):
        for i in range(2):
            strand('Franja',hair if i==0 else trim,[(.193,-.09,1.15,.04),(.102,-.164,1.257,.071),
                (-.041,-.18,1.235-i*.045,.059),(-.174,-.189,1.182-i*.046,.043),(-.232,-.121,1.129-i*.04,.003)],7)
    if key=='grunt':
        loft('Bucket',trim,[(1.08,.317,.311),(1.12,.305,.301),(1.185,.24,.237),(1.304,.21,.21),(1.328,.18,.18)],18)
        band(1.155,.254,dark)
        box('Patch',white,0,-.258,1.186,.099,.021,.066)
    if key in ('diretor','fiscal'):
        oval('Boina',trim,.039,-.022,1.229,.288,.251,.096,-.18,14,7)
        if key=='fiscal':oval('Aba',dark,0,-.184,1.125,.227,.143,.025)
        gem(.059,-.251,1.232,gold,.036)
    if key in ('diretor','advogado','premium','ajustinho','comite'):
        for s in [-1,1]:
            if s<0 and key=='premium':continue
            visor(s*.093,.962,.083 if key!='ajustinho' else .061,plum if key!='advogado' else '244569')
        if key!='premium':box('Ponte',gold,0,-.222,.965,.068,.012,.013)
    if key=='premium':
        band(1.135,.328,dark)
        loft('Cartola',dark,[(1.161,.229,.229),(1.25,.207,.207),(1.465,.239,.239),(1.485,.229,.229)],18)
        band(1.184,.232,trim,.069)
        gem(0,-.235,1.224,ruby,.04)
        for s in [-1,1]:oval('Bigode',hair,s*.052,-.194,.907,.061,.022,.017,-s*.23)
    if key in ('rei','revisao'):crown(ruby if key=='rei' else jade)
    if key=='urgente':
        for s in (-1,1):
            strand('Chifre',gold,[(s*.143,0,1.167,.083),(s*.238,0,1.282,.061),(s*.284,0,1.435,.003)],8)
        watch(0,-.182,1.233,.139)
    if key=='ajustinho':
        oval('Alfineteira',ruby,0,0,1.257,.152,.154,.082)
        for i in range(-2,3):
            strand('Agulha',white,[(i*.041,0,1.302,.005),(i*.068,0,1.413,.005)],4)
            gem(i*.068,0,1.416,gold if i%2 else jade,.017)
    if key=='briefing':watch(.012,-.129,1.322,.165)
    if key=='aprovou':
        for s,col in [(-1,ruby),(1,jade)]:
            oval('Fone',col,s*.239,0,.971,.046,.075,.084)
    if key=='comite':
        for s in (-1,1):
            x=s*.357
            oval('Conselheiro',skin,x,.017,.951,.153,.154,.166,0,12,7)
            oval('Penteado',hair if s<0 else '855599',x,.018,1.056,.166,.172,.088,s*.21)
            loft('Ombreira',shirt,[(.536,.094,.094,x*.86),(.746,.155,.112,x*.93),(.812,.115,.086,x)],10)
            box('Gravata',trim,x,-.098,.713,.057,.038,.16)
            box('Viseira',dark,x,-.126,.957,.261,.042,.058)
            box('Reflexo',trim,x,-.149,.953,.195,.009,.011)
            box('Boca',red,x,-.132,.88,.074,.016,.014)
def costume():
    if key in ('rei','tribunal','revisao'):
        loft('Manto',shirt,[(.025,.318,.191),(.077,.309,.18),(.531,.168,.119),(.753,.201,.126)])
        loft('Bainha',gold,[(.029,.324,.197),(.074,.317,.191)])
        for s in [-1,1]:
            strand('Gola',trim,[(0,-.144,.567,.022),(s*.149,-.14,.741,.051),(s*.273,.007,.893,.013)])
    else:
        width=.385 if key=='comite' else .173
        loft('Paletó',shirt,[(.35,width,.119),(.523,width*.91,.108),(.705,width*1.12,.106),(.765,width*.86,.077)])
        for s in (-1,1):
            box('Lapela',trim,s*.061,-.109,.674,.049,.025,.192,s*.36)
    for z in [.421,.49,.559]:gem(0,-.126,z,gold,.014)
    if key=='grunt':
        box('Pochete',dark,.019,-.133,.476,.246,.073,.113,-.14)
        box('Zíper',trim,.018,-.174,.492,.202,.014,.017,-.14)
    if key=='urgente':watch(0,-.122,.568,.15)
    if key=='aprovou':
        for s,c in [(-1,ruby),(1,jade)]:box('Veredito',c,s*.075,-.134,.553,.126,.03,.32)
    if key=='ajustinho':
        for s in [-1,1]:
            box('Fita métrica',trim,s*.096,-.133,.589,.044,.013,.341)
            for j in range(6):box('Marca',dark,s*.096,-.143,.462+.044*j,.026,.006,.008)
    if key=='revisao':box('Arquivo',white,0,-.19,.381,.506,.041,.165)
    if key=='tribunal':
        for z in [.74,.693,.646]:oval('Jabô',white,0,-.15,z,.082,.036,.042)
def accessory():
    if key in ('advogado','premium','diretor'):
        box('Pasta',dark,.282,-.11,.363,.209,.095,.178)
        box('Fecho',gold,.282,-.162,.392,.076,.014,.027)
    if key in ('fiscal','comite','briefing','revisao'):
        box('Ficha',trim,.266,-.083,.437,.207,.042,.284,.14)
        box('Papel',white,.266,-.108,.437,.179,.019,.244,.14)
        for i in range(4):box('Texto',dark,.271-i*.005,-.121,.496-i*.039,.119,.009,.012,.14)
        gem(.306,-.126,.373,ruby,.029)
    if key=='tribunal':
        box('Cabo',dark,.26,-.073,.426,.041,.04,.34)
        box('Martelo','894520',.26,-.079,.262,.25,.114,.125)
        box('Selo',gold,.26,-.079,.262,.065,.119,.13)

for i,(key,skin,hair,shirt,pants,trim) in enumerate(profiles):
    e.key=key;e.skin=skin;e.hair=hair;e.brow=dark;e.iris='843923'
    e.shirt=shirt;e.pants=pants;e.trim=trim;e.shoe=dark
    e.collection=bpy.data.collections.new(key)
    scene.collection.children.link(e.collection)
    root=group(key)
    # Two rows on staggered studio risers.
    row=i//7
    root.location=((i%7-3+row*.5)*1.13,row*1.6,row*1.54)
    root.rotation_euler.z=.13
    e.pivot=group('Corpo');e.pivot.parent=root
    head();e.outfit();costume()
    for o in e.collection.objects:
        if o.name.split('.')[0] in ('Braço','Manga','Polegar','Mão'):
            o['arm']=1 if sum(v.co.x+o.location.x for v in o.data.vertices)>0 else -1
    fixed=set(e.collection.objects)
    accessory()
    for o in set(e.collection.objects)-fixed:o['arm']=1
    bpy.context.view_layer.update()
    sections=[]
    parts=[e.export(sections)]
    for s in (-1,1):
        e.pivot=group('Perna');e.pivot.parent=root;e.pivot.location=(s*.09,0,.34)
        e.leg()
    bpy.context.view_layer.update()
    parts.append(e.export())
    e.data[key]=parts+[sections]
with open('../sindicato.js','w') as out:
    out.write('const SINDICATO='+json.dumps(e.data,separators=(',',':'))+';\n')
cam.location=(0,-8,2.67)
e.focus(cam,(0,.8,1.55))
cam.data.ortho_scale=8
scene.cycles.samples=10
scene.render.resolution_x=1680
scene.render.resolution_y=780
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('sindicato.blend'),compress=True)
render('sindicato',1680,780,8)
