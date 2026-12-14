import qrcode, numpy as np, trimesh, cv2
from shapely.geometry import box
from shapely.ops import unary_union
URL='https://thai-panditech.github.io/refuge/'
qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q,border=0,box_size=1)
qr.add_data(URL);qr.make(fit=True)
M=np.array(qr.get_matrix(),dtype=bool);n=M.shape[0]
CELL=2.2;QUIET=2;BASE_T=2.0;CODE_H=1.0;R=4.0
side=(n+2*QUIET)*CELL
print('version',qr.version,'modules',n,'plaque',side,'mm')
# base with rounded corners
base_poly=box(R,R,side-R,side-R).buffer(R,resolution=24)
base=trimesh.creation.extrude_polygon(base_poly,BASE_T)
# modules (y flipped so the top view reads correctly)
E=0.02
boxes=[]
for r in range(n):
    for c in range(n):
        if M[r,c]:
            bx=trimesh.creation.box(extents=[CELL+E,CELL+E,CODE_H]);bx.apply_translation([(QUIET+c+.5)*CELL,(QUIET+(n-1-r)+.5)*CELL,BASE_T+CODE_H/2]);boxes.append(bx)
code=trimesh.boolean.union(boxes,engine='manifold')
one=trimesh.boolean.union([base,code],engine='manifold')
base.export('refuge-qr-socle.stl');code.export('refuge-qr-code.stl');one.export('refuge-qr-une-piece.stl')
scene=trimesh.Scene();scene.add_geometry(base,node_name='socle_clair');scene.add_geometry(code,node_name='code_fonce')
try:
    scene.export('refuge-qr-bicolore.3mf');print('3mf ok')
except Exception as e: print('3mf failed',e)
print('watertight base/code', base.is_watertight, code.is_watertight, 'bounds', one.bounds.tolist())
# top-view render + decode check (as printed: light base, dark modules)
px=10;img=np.full((int(side*px),int(side*px)),235,np.uint8)
for r in range(n):
    for c in range(n):
        if M[r,c]:
            x=int((QUIET+c)*CELL*px);y=int((QUIET+r)*CELL*px);img[y:y+int(CELL*px),x:x+int(CELL*px)]=40
pad=cv2.copyMakeBorder(img,60,60,60,60,cv2.BORDER_CONSTANT,value=255)
cv2.imwrite('apercu-dessus.png',pad)
data,_,_=cv2.QRCodeDetector().detectAndDecode(cv2.cvtColor(pad,cv2.COLOR_GRAY2BGR))
print('decoded:',data,'| match:',data==URL)
# degraded check: blur + perspective like a phone photo
h,w=pad.shape;src=np.float32([[0,0],[w,0],[w,h],[0,h]]);dst=np.float32([[40,20],[w-10,60],[w-50,h-30],[10,h-5]])
warp=cv2.warpPerspective(cv2.GaussianBlur(pad,(9,9),0),cv2.getPerspectiveTransform(src,dst),(w,h),borderValue=255)
d2,_,_=cv2.QRCodeDetector().detectAndDecode(cv2.cvtColor(warp,cv2.COLOR_GRAY2BGR))
print('decoded after blur+angle:',d2==URL)
