"""Run inside CAD. Approximate PETG grams using horizontal section areas, not a slicer."""
from pathlib import Path
import manifold3d as m, trimesh as tm, numpy as np,csv
d=Path(__file__).resolve().parent.parent
total=solid=0
with (d/'Filament.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f); w.writerow(['文件','名称','清单数量','实体单重 g','估算单重 g','按20板的默认用量','默认合计 g','P2S切片实测 g'])
 for row in list(csv.reader((d/'PrintList.csv').open(encoding='utf-8-sig')))[1:]:
  name=row[0];tr=tm.load(d.parent.parent/'R3'/'Print'/(name+'.stl'))
  a=m.Manifold(m.Mesh(np.array(tr.vertices,dtype=np.float32),np.array(tr.faces,dtype=np.uint32)))
  assert a.volume()>0
  secs=[a.slice(z) for z in np.arange(.1,tr.extents[2],.2)]
  outer=sum(s.area() for s in secs)
  assert abs(outer*.2/tr.volume-1)<.025
  inset=2.1 if name[:2] in ['19','20','21'] else 1.68
  interior=sum(((s.offset(-inset,quality=12)^secs[i-5])^secs[i+5]).area() for i,s in enumerate(secs) if 5<=i<len(secs)-5)
  weight=(outer-.8*interior)*.2*.00127
  qty=int(row[2]) if row[-1]=='主件' or name.startswith('20') else 0
  total+=qty*weight;solid+=qty*tr.volume*.00127
  w.writerow([row[0],row[1],row[2],round(tr.volume*.00127,1),round(weight,1),qty,round(qty*weight,1),''])
print('PETG estimate, solid mass in g',round(total,1),round(solid,1))
