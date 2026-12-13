"""Shichen R3. Millimetres. X = right, Y = front, ground Z = 0. Run python model.py in a fresh folder."""
import manifold3d as m, trimesh as tm, numpy as np, math, csv, json
from pathlib import Path
M=m.Manifold
root=Path('R3'); P=root/'Print';V=root/'Preview'; render=Path('render')
for d in (P,V,render):d.mkdir(parents=True,exist_ok=True)
def move(g,x=0,y=0,z=0):return g.translate([x,y,z])
def cyl(x,y,z,d,h,n=48):return move(M.cylinder(h,d/2,quality=n),x,y,z)
def box(x,y,z,w,d,h,r=0):
 if not r:return move(M.cube((w,d,h)),x-w/2,y-d/2,z)
 return M.batch_hull([cyl(x+i*(w/2-r),y+j*(d/2-r),z,2*r,h,32) for i in (-1,1) for j in (-1,1)])
def hole(x,y,d=3.5):return cyl(x,y,-70,d,350,32)
def hx(x,y,z,d,w):return move(cyl(0,0,-w/2,d,w).rotate([0,90,0]),x,y,z)
def hy(x,y,z,d,w):return move(cyl(0,0,-w/2,d,w).rotate([-90,0,0]),x,y,z)
def slot(x,y,l,d=3.6,rot=0):
 return move(M.batch_hull([hole((l-d)*s/2,0,d) for s in (-1,1)]).rotate([0,0,rot]),x,y)
def drill(g,pts,d=3.5):
 for x,y in pts:g-=hole(x,y,d)
 return g
def rect(x,y,a,b):return [(x+i*a,y+j*b) for i in [-1,1] for j in [-1,1]]
def mesh(g):
 raw=g.to_mesh64()
 return tm.Trimesh(raw.vert_properties[:,:3],raw.tri_verts,process=True)
def norm(g):
 b=g.bounding_box();return move(g,-b[0],-b[1],-b[2])
printparts={};parts=[];data=[]
def place(name,g,color='ice',kind='print'):
 assert not g.is_empty(),name
 parts.append((name,g,color,kind))
def new(name,g,amount,cn,style='flat',optional=False):
 assert name not in printparts
 if style=='invert': g=g.rotate([180,0,0])
 if style=='face':g=g.rotate([-90,0,0])
 if style=='side':g=g.rotate([0,90,0])
 g=norm(g);st=mesh(g)
 assert st.is_volume and st.body_count==1,(name,st.is_volume,st.body_count)
 size=st.extents
 assert max(size[:2])<=224 and size[2]<=230
 st.export(P/(name+'.stl'))
 check=tm.load(P/(name+'.stl'))
 assert check.is_volume and check.body_count==1,(name,'binary')
 printparts[name]=g
 data.append([name,cn,amount,*[round(float(v),1) for v in size],round(st.volume/1000,2),'选打' if optional and name[:2] not in ('15','21') else '三选一' if name[:2] in ('15','20','21') else '主件'])
def buy(n,g,c='black'):place(n,g,c,'reference')
def bolt(x,y,z,d=6):buy('bolt',cyl(x,y,z,d,2.4,6),'metal')
# Chassis panel, seams, attachment map
body=cyl(0,0,49,346,5,256)
sx=[-96,-66,66,96];sy=[-166,-53,26,121]
seam=[(x,y) for x in sx for y in [-11,11]]+[(x,y) for x in [-11,11] for y in sy]
dock=rect(0,74,54,45)
cast=[(x,y) for x in [-16,16] for y in [-150,145]]
nozzle=rect(59,-100,32,18)
ec=rect(-59,-100,36,31)
sonar=[(-12,164),(12,164)]
safety=[(x,y) for x in [-146,146] for y in [56,70]]
feel=[(x,150) for x in [-54,-36,36,54]]
pillars=[(i*x,y) for i in [-1,1] for x,y in [(129,99),(145,-42),(111,114),(33,-155)]]
brushholes=[(i*x,130) for i in (-1,1) for x in (65,105)]
for x in (-85,85):body-=hole(x,130,26)
body=drill(body,seam+dock+cast+nozzle+ec+sonar+safety+feel+pillars+brushholes)
for y in (-150,145):body-=hole(0,y,4.6)
for s in [-1,1]:
 body-=box(s*119.5,48,40,33,78,25,5)
 for x in [70,92]:
  for y in [34,62]:body-=slot(s*x,y,19,3.7,90)
 for y in [-57,-5]:body-=slot(s*39,y,16,4.2)
 body-=slot(s*78,84,18,8)
 body-=slot(s*121,-50,25,9,90)
body-=box(38,-100,45,25,23,18,4)
for x,y in seam+dock+cast+nozzle+ec+sonar+safety+feel+pillars+brushholes:
 annulus=cyl(x,y,49,7.8,5)-hole(x,y,3.6)
 assert (annulus-body).volume()<0.01,(x,y,"missing seat")
for i,(s,t) in enumerate([(-1,1),(1,1),(-1,-1),(1,-1)]):
 name=['01_FL','02_FR','03_RL','04_RR'][i]
 q=body^box(90*s,90*t,45,180,180,14)
 new(name,q,1,['左前底板','右前底板','左后底板','右后底板'][i])
 place(name,q,'ice')
strap=drill(box(0,0,0,38,14,4,4),[(-11,0),(11,0)])
new('05_splice',strap,8,'拼接条')
for x in sx:place('05',move(strap.rotate([0,0,90]),x,0,54),'teal')
for y in sy:place('05',move(strap,0,y,54),'teal')
for x,y in seam:bolt(x,y,58)
# Wheels enclosed by shell
for s in [-1,1]:
 w=hx(120*s,48,32.5,65,22)
 buy('tyre',w,'rubber')
 buy('rim',hx(132.2*s,48,32.5,45,2.4),'teal')
 buy('hub',hx(134.4*s,48,32.5,21,2),'metal')
 for a in range(0,360,45):
  t=math.radians(a);buy('lug',hx(133.85*s,48+16*math.sin(t),32.5+16*math.cos(t),4,1),'black')
 buy('motor',hx(64*s,48,32.5,25,72),'metal')
 buy('shaft',hx(104.5*s,48,32.5,4,9),'metal')


# replaceable brush motor cup and face holes
cup=cyl(0,0,11,31.6,38)+box(0,0,44,50,10,5,4)
cup-=cyl(0,0,14,25.8,40)+hole(0,0,9)
cup=drill(cup,[(-20,0),(20,0)])
for a in [-1,1]:cup-=slot(9*a,0,6,3.3)
new("23_brush",cup,2,"边刷电机杯")
for i in (-1,1):
 x=85*i
 place('23',move(cup,x,130),'slate')
 buy('b_motor',cyl(x,130,14,25,33),'metal')
 buy('hub_b',cyl(x,130,4,13,6)+cyl(x,130,9,4,6),'black')
 for a in (0,120,240):
  for j in [-6,-3,0,3,6]:
   rod=M.batch_hull([box(4,0,5,2,1,2),box(52,0,.3,2,2,2)])
   buy('bristles',move(rod.rotate([0,0,90+i*(a+j-15)]),x,130),'amber')
# M4 ball casters require 22 mm fitted height
cs=drill(box(0,0,22,46,22,27,6),[(-16,0),(16,0)])-hole(0,0,4.6)
cs-=cyl(0,0,26.5,13,27)
new('08_caster',cs,2,'万向轮垫座')
for y in [-150,145]:
 place('08',move(cs,0,y),'slate')
 buy('ball',move(M.sphere(8,32),0,y,8),'metal')
 buy('cup',cyl(0,y,8,20,14)-move(M.sphere(8.1,32),0,y,8),'black')
# TCRT brackets, tape or cable ties
clip=box(0,0,4,20,30,45,3)-box(0,0,2,14,34,43)
clip=drill(clip,[(0,-7),(0,7)])
for z in [13,32]:clip-=box(0,0,z,28,9,4)
new('09_cliff',clip,2,'防跌探头架','invert')
for x in [-146,146]:
 place('09',move(clip,x,63),'teal');buy('infrared',box(x,63,5,12,24,9,2),'black')
# Sensor pod Y+ is front
pod=box(0,0,54,54,14,30,3)-box(0,-2,56.5,49,13,29)
for x in [-13,13]:pod-=hy(x,4,70,17,19)
pod=drill(pod,[(-12,0),(12,0)])-box(0,-6,63,15,6,15)
new('10_sonar',pod,1,'超声波支架')
place('10',move(pod,0,164),'teal')
for x in [-13,13]:
 buy('sonar',hy(x,170,70,16,15),'metal');buy('cone',hy(x,178,70,13,1),'black')
# replaceable lever switch holders
bum=drill(box(0,0,54,32,18,3,4),[(-9,0),(9,0)])
for x in [-5,5]:bum-=slot(x,0,10,2.9,90)
new('11_switch',bum,2,'触须固定片')
for s in [-1,1]:
 place('11',move(bum,45*s,150),'metal')
 buy('switch',box(45*s,150,57,20,8,10,1),'black')
 buy('whisker',box(45*s,165,62,2,32,2),'metal')
 buy('bumper',box(45*s,180.5,57,28,3,12,1).rotate([0,0,0]),'rubber')
# battery straps. Storage tray
buy('battery',box(0,-31,16,116,43,30,4),'slate')
for x in [-39,39]:buy('tie',box(x,-31,14,12,54,34,1)-box(x,-31,15.9,16,49,31),'amber')
def spacer(h):return cyl(0,0,0,11,h)-hole(0,0)
# Separate optional floor bin, outside the robot
tray=box(0,0,0,208,108,60,12)-box(0,0,3,202,102,60,9)
new('13_bin',tray,1,'场外投放筐','flat',True)
ecase=box(-59,-100,54,88,78,29,9)-box(-59,-100,57,82,72,29,6)
ecase=drill(ecase,ec)
for x in [-86,-69,-51,-34]:ecase-=slot(x,-100,33,4,90)
for x in [-74,-44]:ecase-=box(x,-62,65,18,10,22)
new('14_controls',ecase,1,'电控托盘')
place('14',ecase,'slate')
buy('MCU',box(-59,-100,63,43,69,16,2),'jade')
# Robot electronics space allowance. Nonconductive pads and ties required.
buy("tb6612",box(79,-33,58,28,21,16,2),"jade")
buy("buck",box(121,-9,61,23,46,16,2),"jade")
for x in [-123,122]:buy("mos",box(x,-70,58,28,31,16,2),"jade")
# suction duct: transition formed by convex hull; inspect and support the long outside slope when printing flange down
def cone(a):
 return M.batch_hull([box(0,-100,3,108+a,10+a,0.5,3),box(38,-100,45,24+a,22+a,.5,3)])
funnel=cone(5)+box(59,-100,45,78,48,4,5)
funnel-=cone(0)+box(0,-100,0,108,10,4,3)+box(38,-100,44,24,22,8,3)
# Flat strip on trailing edge for adhesive flexible skirt
funnel+=box(0,-107.9,3,102,2.4,3.4)
funnel=drill(funnel,nozzle)
new('16_intake',funnel,1,'吸口与过渡管','invert');place('16',funnel,'teal')
dust=box(59,-100,54,88,78,16,9)-box(59,-100,57,82,72,22,6)
dust-=box(38,-100,50,25,23,12,4)
# Raised collar to retain particles and land a thin hinged film
collar=box(38,-100,56.8,29,27,2.7,5)-box(38,-100,55,25,23,8,4)
dust=drill(dust+collar,nozzle)
new('17_dust',dust,1,'浅尘盒');place('17',dust,'ice')
top=box(59,-100,70,90,80,3,8)
top+=box(59,-100,67,81,71,3.3,6)-box(59,-100,66,76,66,8,5)
top-=hole(69,-100,36)
for x in [51,87]:
 for y in [-132,-68]:top-=slot(x,y,8,3)
new('18_filter_lid',top,1,'滤盖与风机座','invert');place('18',top,'slate')
buy('filter',box(69,-100,64,48,53,3,3),'teal')
buy('blower',cyl(69,-100,73,60,20)+box(84,-115,73,30,30,20,2),'slate')
buy('exhaust',box(84,-131,78,19,2,11,1),'black')
for y in [-110,-105,-100,-95,-90]:buy('fanrib',box(69,y,93,28,1.4,1,.6),'metal')
# Arm risers, four 4.5 mm x 45 deg radial slots, plain alternative
for x,y in dock:place('19',move(spacer(39),x,y,54),'black');bolt(x,y,99)
new('19_post',spacer(39),4,'转接板隔柱')
base=drill(box(0,74,93,126,110,6,10),dock)-hole(0,74,20)
for s in [-1,1]:base-=slot(52*s,74,28,5,90)
ad=base
for i in [-1,1]:
 for j in [-1,1]:ad-=slot(31*i,74+31*j,math.sqrt(2)*22+4.6,4.6,45*i*j)
new('20_mount',ad,1,'外购臂方孔转接板')
new('21_custom',base,1,'替代用自钻板',optional=True)
place('20',ad,'slate')
blank=drill(box(0,74,93,126,110,6,10),dock)
new('15_blank',blank,1,'无臂平盖',optional=True)
# Four shell quarters. Top face on print bed.
def disc(d,z,h):return cyl(0,0,z,d,h,256)
shell=disc(360,12,83)-disc(353.6,10,88)
shell+=disc(360,95,2)+disc(358,97,1)+disc(356,98,1)
for z,h,d in [(15,2,358),(89,2,358),(93,1,358)]:
 shell-=disc(365,z,h)-disc(d,z-.1,h+.2)
shell-=disc(345,98.45,2)-disc(342,98,3)
shell-=box(0,74,87,127.4,111.4,20,10.7)
for x,y in pillars:
 shell+=cyl(x,y,54,13,42)
 shell-=hole(x,y,3.6)+cyl(x,y,96.6,7.1,5)
 bolt(x,y,96.6,6)
# Sensor aperture, whisker exits and cooling outlets
shell-=box(0,179,56,58,24,29,4)
for i in [-1,1]:
 shell-=box(45*i,175,55,15,24,16)
 for j in range(13):shell-=box(i*(26+6*j),-162,62,3,47,26)
radar=rect(0,-62,25,23)
shell=drill(shell,radar)-hole(0,-62,14)
rad=drill(box(0,-62,0,90,84,4,8),radar)-hole(0,-62,14)
new('24_radar',rad,1,'雷达自钻底板',optional=True)
shell-=hole(-94,-36,7.2)+box(-61,-36,90,21.2,13.2,14,1)
buy('start',cyl(-94,-36,99,11,2.5),'amber')
buy('rocker',box(-61,-36,99,24,16,2.5,2),'black')
for i,(a,b) in enumerate([(-1,1),(1,1),(-1,-1),(1,-1)]):
 name=['06_shell_FL','07_shell_FR','12_shell_RL','22_shell_RR'][i]
 q=shell^box(a*91,b*91,0,181.6,181.6,120)
 new(name,q,1,['左前外壳','右前外壳','左后外壳','右后外壳'][i],'invert')
 place(name,q,'graphite')
# Optional small fixtures reproduce the actual 5 mm plate interfaces
airtest=drill(box(59,-100,49,87,56,5,6),nozzle)-box(38,-100,45,25,23,18,4)
brushfit=drill(box(0,0,0,57,36,5,4),[(-20,0),(20,0)])-hole(0,0,26)
new('25_airbench',airtest,1,'风道台架试板',optional=True)
new('26_brushbench',brushfit,1,'边刷台架试板',optional=True)
# Exact-pattern drill sample
test=box(0,0,0,46,21,4,3)-hole(-14,0)-hole(0,0,4.6)-slot(13,0,13,4.6,45)
new('00_coupon',test,1,'孔径试片',optional=True)
# Reference envelope for a purchased arm, not a printable component
buy('pedestal',cyl(0,74,99,82,7),'black')
buy('turntable',cyl(0,74,106,70,6),'metal')
buy('shoulder',box(0,74,112,42,38,39,6),'slate')
def link(p,q,w,d,c):
 buy('arm_link',M.batch_hull([hx(0,y,z,d,w) for y,z in (p,q)]),c)
p,q,r=(74,149),(116,264),(-12,342)
link(p,q,28,25,'slate');link(q,r,24,22,'black')
for y,z in (p,q,r):
 buy('joint',hx(0,y,z,34,38),'black')
 for i in [-1,1]:
  buy('pivot',hx(i*19,y,z,25,3),'metal')
  buy('cap',hx(i*21,y,z,21,2),'slate')
buy('palm',box(0,-34,342,46,37,20,4),'slate')
for i in [-1,1]:
 buy('finger',M.batch_hull([box(16*i,-50,342,7,9,13),box(31*i,-70,342,7,9,13),box(30*i,-95,342,7,9,13)]),'black')
 buy('grip',box(25*i,-87,342,4,18,11,1),'rubber')
# Simple full tire+1 mm allowance. Market parts still need caliper verification.
for i in (-1,1):
 roll=hx(i*120,48,32.5,67,24)
 for name,g,_,kind in parts:
  if kind=="print":assert (roll^g).volume()<0.001,("wheel",name)
# Check a full 360-degree brush envelope including 1 mm radial clearance.
for x in [-85,85]:
 sweep=cyl(x,130,0,110,8,128)
 for name,g,_,kind in parts:
  if name in ('bristles','hub_b'):continue
  assert (sweep^g).volume()<0.001,("brush sweep",x,name)
# Leave a continuous vertical path through nozzle flange, deck and box.
passage=box(38,-100,45.1,21,19,14.5,4)
for name,g,_,kind in parts:
 assert (passage^g).volume()<0.001,("throat",name)
# Check that nuts can seat against bottom flange outside duct
for x,y in nozzle:
 assert (cyl(x,y,39,8,6)^funnel).volume()<0.001,("nut",x,y)
print('PASS 360 brush, tire, inlet and nut clearances')
# Inspection and outputs
with open(root/'PrintList.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['编号','部件','数量','X mm','Y mm','Z mm','实体体积 cm3','用途']);w.writerows(data)
clashes=[]
for i,(a,g,c,k) in enumerate(parts):
 for b,q,_,l in parts[:i]:
  if l==k=='reference':continue
  if (g^q).volume()>.001:clashes.append((a,b,round((g^q).volume(),2)))
print('clashes',clashes,flush=True)
assert not clashes
noarm=parts[:next(i for i,v in enumerate(parts) if v[0]=="pedestal")]
car=mesh(M.batch_boolean([g for _,g,_,_ in noarm],m.OpType.Add))
car.export(V/"Shichen-R3-body.stl")
assert tm.load(V/"Shichen-R3-body.stl").is_volume
out=[]
for i,(a,g,c,k) in enumerate(parts):
 fn=str(i)+'_'+c+'_'+a+'.stl';mesh(g).export(render/fn)
 out.append(dict(file=fn,kind=k))
(render/'parts.json').write_text(json.dumps(out))
merged=M.batch_boolean([g for _,g,_,_ in parts],m.OpType.Add)
scene=mesh(merged);print('merged',scene.is_volume,scene.extents,scene.body_count,scene.volume)
scene.export(V/'Shichen-R3-assembly.stl')
print('reload',tm.load(V/'Shichen-R3-assembly.stl').is_volume)
