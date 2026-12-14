import qrcode, numpy as np, trimesh, cv2
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union
from shapely import affinity
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
URL='https://thai-panditech.github.io/refuge/'
qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q,border=0,box_size=1);qr.add_data(URL);qr.make(fit=True)
M=np.array(qr.get_matrix(),dtype=bool);n=M.shape[0]
CELL=1.55;QZ=2;PANEL=(n+2*QZ)*CELL
BODY_T,WHITE_T,DARK_T=3.0,0.6,1.0
CX=75;PY0=22;PX0=CX-PANEL/2
# silhouette du massif + mat du drapeau
sil=Polygon([(0,0),(150,0),(150,70),(138,78),(126,72),(112,96),(100,88),(75,128),(52,92),(40,100),(24,74),(12,82),(0,66)])
sil=sil.buffer(1.2,join_style=1).buffer(-1.2,join_style=1)
pole=box(CX-0.9,120,CX+0.9,141)
body=unary_union([sil,pole])
assert body.contains(box(PX0,PY0,PX0+PANEL,PY0+PANEL)),'panel outside'
# éléments blancs : panneau, neige, drapeau, texte
panel=box(PX0,PY0,PX0+PANEL,PY0+PANEL).buffer(1.5,join_style=1)
def cap(px,py,lx,ly,rx,ry,d):
    tl=d/(py-ly);tr=d/(py-ry)
    L=(px+(lx-px)*tl,py-d);Rr=(px+(rx-px)*tr,py-d)
    zz=[Rr]
    for i,k in enumerate([.2,.4,.6,.8]):
        x=Rr[0]+(L[0]-Rr[0])*k;zz.append((x,py-d+(d*0.22 if i%2==0 else d*0.04)))
    zz.append(L)
    return Polygon([(px,py)]+zz).buffer(0)
snow=unary_union([cap(75,128,52,92,100,88,15),cap(112,96,100,88,126,72,8),cap(40,100,24,74,52,92,8),cap(138,78,126,72,150,70,5)]).intersection(sil.buffer(-0.6))
flag=Polygon([(CX+0.9,140.5),(CX+14,136.5),(CX+0.9,132.5)])
fp=FontProperties(family='DejaVu Sans',weight='bold')
tp=TextPath((0,0),'LE REFUGE',size=10,prop=fp)
polys=[Polygon(p) for p in tp.to_polygons() if len(p)>2]
txt=Polygon()
for p in polys: txt=txt.symmetric_difference(p)
b=txt.bounds;sc=7.0/(b[3]-b[1])
txt=affinity.scale(txt,sc,sc,origin=(0,0));b=txt.bounds
txt=affinity.translate(txt,CX-(b[0]+b[2])/2,8.5-b[1])
white=unary_union([panel,snow,txt,flag])
def ext(poly,h,z):
    gs=poly.geoms if hasattr(poly,'geoms') else [poly]
    m=trimesh.util.concatenate([trimesh.creation.extrude_polygon(g,h) for g in gs if g.area>0.01]);m.apply_translation([0,0,z]);return m
body_m=ext(body,BODY_T,0)
white_m=ext(white,WHITE_T,BODY_T)
E=0.02;boxes=[]
for r in range(n):
    for c in range(n):
        if M[r,c]:
            bx=trimesh.creation.box(extents=[CELL+E,CELL+E,DARK_T]);bx.apply_translation([PX0+(QZ+c+.5)*CELL,PY0+(QZ+(n-1-r)+.5)*CELL,BODY_T+WHITE_T+DARK_T/2]);boxes.append(bx)
dark_m=trimesh.boolean.union(boxes,engine='manifold')
# pied : socle + fente
SLOT=BODY_T+0.35;L=80;W=34;BT=4;WH=14;WALL=5
base=trimesh.creation.box(extents=[L,W,BT]);base.apply_translation([0,0,BT/2])
w1=trimesh.creation.box(extents=[L,WALL,WH]);w1.apply_translation([0,-(SLOT/2+WALL/2),BT+WH/2])
w2=trimesh.creation.box(extents=[L,WALL,WH]);w2.apply_translation([0,(SLOT/2+WALL/2),BT+WH/2])
foot=trimesh.boolean.union([base,w1,w2],engine='manifold')
all1=trimesh.boolean.union([body_m,white_m,dark_m],engine='manifold')
body_m.export('massif-1-corps.stl');white_m.export('massif-2-blanc.stl');dark_m.export('massif-3-code.stl');all1.export('massif-une-piece.stl');foot.export('massif-pied.stl')
sc_=trimesh.Scene();sc_.add_geometry(body_m,node_name='corps_violet');sc_.add_geometry(white_m,node_name='blanc');sc_.add_geometry(dark_m,node_name='code_fonce')
sc_.export('massif-multicouleur.3mf')
for nm,m in [('corps',body_m),('blanc',white_m),('code',dark_m),('une piece',all1),('pied',foot)]:print(nm,'watertight',m.is_watertight,'bounds',np.round(m.bounds,1).tolist())
# aperçu dessus en couleurs + lecture
px=8;H=int(145*px);Wd=int(150*px);img=np.full((H+80,Wd+80,3),255,np.uint8)
def draw(poly,col):
    gs=poly.geoms if hasattr(poly,'geoms') else [poly]
    for g in gs:
        ext_=np.array([[ (x)*px+40, (H-(y)*px)+40] for x,y in g.exterior.coords],np.int32)
        cv2.fillPoly(img,[ext_],col,lineType=cv2.LINE_AA)
        for it in g.interiors:
            pts=np.array([[x*px+40,(H-y*px)+40] for x,y in it.coords],np.int32);cv2.fillPoly(img,[pts],(255,255,255) if col!=(250,250,250) else (196,143,133),lineType=cv2.LINE_AA)
draw(body,(196,143,133))
draw(white,(250,250,250))
for r in range(n):
    for c in range(n):
        if M[r,c]:
            x0=PX0+(QZ+c)*CELL;y1=PY0+(QZ+(n-1-r)+1)*CELL
            cv2.rectangle(img,(int(x0*px)+40,int(H-y1*px)+40),(int((x0+CELL)*px)+40,int(H-(y1-CELL)*px)+40),(69,33,42),-1)
cv2.imwrite('massif-apercu.png',img)
d,_,_=cv2.QRCodeDetector().detectAndDecode(img);print('decoded ok:',d==URL)
