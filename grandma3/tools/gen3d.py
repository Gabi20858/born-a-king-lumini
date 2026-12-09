import math
FRONT=[['Z1',-8.0,[-5.2,.9,-4.2]],['ST1',-6.75,[-5,.9,-4]],['Z2',-6.16,[-3,1.9,-7.4]],['Z3',-5.0,[-4.5,1.3,-1.4]],['ST2',-4.43,[-3.4,.9,-3.8]],['ST3',-3.66,[-2,1.3,-1.3]],['Z4',-3.13,[-1,1.9,-7.4]],['Z5',-2.0,[-2.7,1.3,-1.2]],['Z6',-.83,[-.9,1.3,-1.1]],['Z7',1.3,[.9,1.3,-1.1]],['Z8',2.41,[2.7,1.3,-1.2]],['Z9',3.49,[1,1.9,-7.4]],['ST4',4.05,[2,1.3,-1.3]],['ST5',4.74,[3.6,.9,-3.6]],['Z10',5.19,[4.5,1.3,-1.4]],['Z11',6.35,[3,1.9,-7.4]],['ST6',6.95,[5.4,.9,-4.8]],['Z12',8.0,[5.4,.9,-4.8]]]
F=[]  # name, pos(three), target(three), beam
for n,x,t in FRONT: F.append((n,(x,8.15,6),tuple(t),25 if n.startswith('ST') else 12))
for i,(x,t) in enumerate([(-6,[-5.4,.3,-4.4]),(-4,[-3.6,.3,-4]),(-2,[-2,1.6,-7.2]),(0,[0,1.6,-7.2]),(2,[2,1.6,-7.2]),(4,[4,.3,-4.4]),(6,[5.8,.5,-6.8])]): F.append((f'P{i+1}',(x,6.62,-9.5),tuple(t),30))
for i,x in enumerate([-3.2,-1.9,-.65,.65,1.9,3.2]): F.append((f'R{i+1}',(x,.22,-9.28),(x,3.1,-8.3),40))
for i,z in enumerate([9.3,9.9,10.5]): F.append((f'T{i+1}',(-10.1,6.2,z),(-4,10.9,6.5),35)); F.append((f'T{i+4}',(10.1,6.2,z),(4,10.9,6.5),35))
for i,x in enumerate([-6.3,-5.2,-4.1,4.1,5.2,6.3]): F.append((f'F{i+1}',(x,.22,-6.7),(x*1.08,4.6,-9.5),40))
for i,x in enumerate([-4.6,0,4.6]): F.append((f'B{i+1}',(x,1.3,-9.8),(x*1.25,6.4,-10.03),50))
for i,(s,x) in enumerate([(-1,8.2),(-1,10.4),(1,8.2),(1,10.4)]): F.append((f'W{i+1}',(s*x,6.55,9.8),(s*11.7,7.5,2.5),40))
ma=lambda p:(p[0],-p[2],p[1])
L=['return function()','  local D = {']
for n,p,t,b in F:
    P=ma(p); T=ma(t); d=[T[i]-P[i] for i in range(3)]; l=math.sqrt(sum(v*v for v in d))
    a=math.degrees(math.acos(max(-1,min(1,-d[2]/l)))); h=math.degrees(math.atan2(-d[0],d[1]))
    L.append(f'    {{"{n}",{P[0]:.2f},{P[1]:.2f},{P[2]:.2f},{a:.1f},{h:.1f},{b}}},')
L+=['  }','  local byName = {}','  for _,c in ipairs(Patch().Stages[1].Fixtures:Children()) do byName[tostring(c.name)] = c end',
'  local ok, miss = 0, {}',
'  for _,d in ipairs(D) do local c = byName[d[1]]',
'    if c then c:Set("POSX",tostring(d[2])); c:Set("POSY",tostring(d[3])); c:Set("POSZ",tostring(d[4])); c:Set("ROTX",tostring(d[5])); c:Set("ROTY","0"); c:Set("ROTZ",tostring(d[6])); pcall(function() c:Set("BEAMANGLE",tostring(d[7])) end); ok = ok + 1',
'    else miss[#miss+1] = d[1] end end',
'  Printf("Pozitii 3D: %d corpuri puse; lipsesc: %s", ok, table.concat(miss," "))',
'  local f = io.open("/Users/gabi/MALightingTechnology/bak/pozitii3d.txt","w"); if f then f:write(ok," ",table.concat(miss," ")); f:close() end',
'end']
open('/home/claude/born-a-king-lumini/grandma3/Pozitii3D.lua','w').write('\n'.join(L)+'\n')
print(len(F))
