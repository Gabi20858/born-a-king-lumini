import json, re
cues=json.load(open('/tmp/ma/cues.json'))
# sala reală (schema Poli + poze) + cele 16 PAR-uri ale noastre pe scenă: fiecare nume din schiță -> corpuri reale (FID)
# FOS de pe barele 1–4: 301–315, ADJ Focus Spot: 321–326, PAR-urile noastre: R 601–606, F 611–613, cușca tobei 631–634, B 621–623
ID={'ST1':[101,102],'ST2':[103,104],'ST3':[111,112],'ST4':[113,114],'ST5':[105,106],'ST6':[107,108],
    'Z1':[221],'Z12':[222],
    'P1':[301,302,303,304],'P2':[305,306,321,322],'P3':[307,323],'P4':[308,324],'P5':[309,325,326],'P6':[310,311],'P7':[312,313,314,315],
    'T1':[521,405],'T2':[522,401,402],'T3':[406],'T4':[523,407],'T5':[524,403,404],'T6':[408],'TB':[521,522,523,524],'TC1':[521],'TC2':[522],'TC4':[523],'TC5':[524]}   # T: 2 capete mobile în balcon pe fiecare parte + PC 1kW de pe bare
for i in range(10): ID[f'Z{i+2}']=[201+i]
for i in range(6): ID[f'R{i+1}']=[]   # R scoase
ID.update({'F1':[611],'F2':[612],'F3':[613,631,632],'F4':[614,633,634],'F5':[615],'F6':[616]})   # 631–634: în cușca tobei
for i in range(3): ID[f'B{i+1}']=[]   # B scoase
for i in range(4): ID[f'W{i+1}']=[]   # W scoase
HALO=lambda f: f.startswith('ST') or f.startswith('T')   # halogen: doar dimmer, fără culoare
MOVERS='+'.join([f'Z{i}' for i in range(1,13)]+[f'P{i}' for i in range(1,8)]+['TB'])
PRE={'aur':1,'verde':2,'albI':3,'rosu':4,'alb':5,'mov':6}
SUB={c:f'.{i+1:02d}' for i,c in enumerate('abcdefghijklmnopqrstuvwxyz')}
def cnum(n):
    m=re.fullmatch(r'(\d+)([a-z]?)',n); assert m,n
    return m.group(1)+(SUB[m.group(2)] if m.group(2) else '')
def q(s):
    import unicodedata
    s=s.replace('„','').replace('”','').replace('“','').replace('"','').replace('~','≈').replace('≈','aprox ')
    s=unicodedata.normalize('NFKD',s.replace('ș','s').replace('ş','s').replace('ț','t').replace('ţ','t').replace('Ș','S').replace('Ț','T'))
    s=''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('\\','/').replace('\n',' ').replace('–','-').replace('…','...')
L=[]
for c in cues:
    lev={}; col={}
    for f,(v,k) in c['fix'].items():
        lev.setdefault(v,[]).append(f)
        if k and f in ('T1','T2','T4','T5'): col.setdefault(k,[]).append('TC'+f[1])   # culoare doar pe capetele din balcon
        elif k and not HALO(f): col.setdefault(k,[]).append(f)
    lv='{'+','.join(f'{{{v},"{"+".join(fs)}"}}' for v,fs in sorted(lev.items()))+'}'
    cl='{'+','.join(f'{{{PRE[k]},"{"+".join(fs)}"}}' for k,fs in sorted(col.items()))+'}'
    extra=[]
    if c['alt']: extra.append('flash S/D pe butoane')
    if c['fx']: extra.append('efect '+{'resp':'respirație','val':'val','shim':'shimmer','chase':'chase pe zoom'}[c['fx']])
    if c['fs']: extra.append('spot urmărire')
    if c['pub']: extra.append('P1–P7 spre public')
    if c.get('pmove'): extra.append({'up':'P1-P7 spre tavan','hall':'P1-P7 sus in sala','fan':'P1-P7 evantai pe pereti'}[c['pmove']])
    lab=f"{c['num']} {c['name']}"+(f" [{', '.join(extra)}]" if extra else '')
    L.append(f'  {{"{cnum(c["num"])}","{q(lab)}",{c["fade"]},{lv},{cl},"{c.get("pmove","")}"}},')
idtab=',\n'.join(f'  {k}={{'+','.join(map(str,v))+'}' for k,v in ID.items())
lua=f'''-- Born a King · Aula Magna, 10 decembrie 2026 · plugin grandMA3
-- Generat din schița 3D (https://gabi20858.github.io/born-a-king-lumini/). Nu edita cue-urile de mână aici: regenerează din schiță.
-- Ce face: (1) grupuri 1–20, (2) Sequence 101 cu toate cele {len(cues)} cue-uri (niveluri + preseturi de culoare + timpi),
-- (3) Sequence 102 „Flash S” și 103 „Flash D” pentru butoanele de flash din intro.
-- ÎNAINTE: patch-ul sălii cu FID-urile din tabelul ID (vezi grandma3/README.md: lista cu adrese DMX din schema sălii)
-- și preseturile de culoare 4.1 auriu, 4.2 verde regal, 4.3 albastru închis, 4.4 roșu, 4.5 alb, 4.6 mov.

local SEQ = 101
-- Corpurile mobile au nevoie de poziții. Pune USE_POS = true după ce faci preseturile de poziție:
-- 2.1 baza: fiecare corp mobil pe locul lui (zoom-urile pe soliști, P pe scenă, W pe pereții sălii)
-- 2.2 P spre tavan, 2.3 P sus în sală (peste capete!), 2.4 P evantai pe pereții laterali
local USE_POS = false
local POS = {{[""]=1, up=2, hall=3, fan=4}}
-- corpurile mobile ale sălii (FOS 600 Hex, ArtFox BeamWash19E, ADJ Focus Spot Three Z); preset 2.1 = focusul de bază al fiecăruia
local MOVERS = "{MOVERS}"
local ID = {{
{idtab}
}}

-- cue: {{număr, nume, fade (s), {{{{nivel, "corpuri"}}...}}, {{{{preset culoare, "corpuri"}}...}}}}
local CUES = {{
{chr(10).join(L)}
}}

local GROUPS = {{
  {{1,"Statice exterior","ST1+ST2+ST5+ST6"}}, {{2,"Statice solisti","ST3+ST4"}},
  {{3,"Zoom solisti","Z3+Z5+Z6+Z7+Z8+Z10"}}, {{4,"Zoom cor","Z2+Z4+Z9+Z11"}}, {{5,"Zoom margini","Z1+Z12"}},
  {{6,"Paruri P1-P7","P1+P2+P3+P4+P5+P6+P7"}}, {{7,"Paruri cor P3-P5 + R","P3+P4+P5+R1+R2+R3+R4+R5+R6"}},
  {{8,"Paruri impare","P1+P3+P5+P7+R1+R3+R5+F1+F3+F5"}}, {{9,"Paruri pare","P2+P4+P6+R2+R4+R6+F2+F4+F6"}},
  {{10,"Tavan T1-T6","T1+T2+T3+T4+T5+T6"}}, {{11,"Podea F1-F6","F1+F2+F3+F4+F5+F6"}}, {{12,"Spate LED B1-B3","B1+B2+B3"}},
  {{13,"Pereti W1-W4","W1+W2+W3+W4"}}, {{14,"Flash S: T1-T3 + Z1-Z3","T1+T2+T3+Z1+Z2+Z3"}}, {{15,"Flash D: T4-T6 + Z10-Z12","T4+T5+T6+Z10+Z11+Z12"}},
  {{20,"Toate","ST1+ST2+ST3+ST4+ST5+ST6+Z1+Z2+Z3+Z4+Z5+Z6+Z7+Z8+Z9+Z10+Z11+Z12+P1+P2+P3+P4+P5+P6+P7+R1+R2+R3+R4+R5+R6+T1+T2+T3+T4+T5+T6+F1+F2+F3+F4+F5+F6+B1+B2+B3+W1+W2+W3+W4"}},
}}

local errors = 0
local function sel(list)
  local out = {{}}
  for name in string.gmatch(list, "[^+]+") do
    local n = ID[name]; if n then for _, f in ipairs(n) do out[#out+1] = tostring(f) end else Printf("BornAKing: corp necunoscut %s", name) end
  end
  if #out == 0 then return nil end
  return "Fixture " .. table.concat(out, " + ")
end
-- încearcă pe rând variante de comandă; prima care întoarce OK câștigă
local function run(...)
  local last = ""
  for _, c in ipairs({{...}}) do
    local r = Cmd(c); last = tostring(r)
    if r == nil or r == "OK" or string.find(last, "OK") == 1 then return true end
  end
  errors = errors + 1
  Printf("BornAKing EROARE (%s): %s", last, (select(1, ...)))
  return false
end
local function at(list, what) local s = sel(list); if s then run(s .. " At " .. what) end end

return function()
  Printf("BornAKing: încep. %d cue-uri.", #CUES)
  for _, g in ipairs(GROUPS) do
    run("ClearAll"); local s = sel(g[3]); if s then run(s) end
    run(string.format('Store Group %d "%s" /Overwrite', g[1], g[2]))
  end
  for i, c in ipairs(CUES) do
    local num, name, fade, levels, colors, pm = c[1], c[2], c[3], c[4], c[5], c[6] or ""
    run("ClearAll")
    for _, l in ipairs(levels) do at(l[2], l[1]) end
    for _, k in ipairs(colors) do at(k[2], "Preset 4." .. k[1]) end
    if USE_POS then
      if i == 1 then at(MOVERS, "Preset 2.1") end
      at("P1+P2+P3+P4+P5+P6+P7", "Preset 2." .. POS[pm])
    end
    run(string.format("Store Sequence %d Cue %s /Overwrite", SEQ, num),
        string.format("Store Cue %s Sequence %d /Overwrite", num, SEQ))
    run(string.format('Label Sequence %d Cue %s "%s"', SEQ, num, name),
        string.format('Label Cue %s Sequence %d "%s"', num, SEQ, name))
    run(string.format("Sequence %d Cue %s CueFade %s", SEQ, num, fade),
        string.format("Cue %s Sequence %d CueFade %s", num, SEQ, fade),
        string.format('Set Sequence %d Cue %s Part 0 Property "CueInFade" %s', SEQ, num, fade))
    if i % 20 == 0 then Printf("BornAKing: %d / %d", i, #CUES) end
  end
  run(string.format('Label Sequence %d "Born a King"', SEQ))
  -- flash S / D: doar dimmer 100, pentru butonul Flash al unui executor
  for _, f in ipairs({{{{102, "Flash S", "T1+T2+T3+Z1+Z2+Z3"}}, {{103, "Flash D", "T4+T5+T6+Z10+Z11+Z12"}}}}) do
    run("ClearAll"); at(f[3], "100")
    run(string.format("Store Sequence %d Cue 1 /Overwrite", f[1]), string.format("Store Cue 1 Sequence %d /Overwrite", f[1]))
    run(string.format('Label Sequence %d "%s"', f[1], f[2]))
  end
  run("ClearAll")
  Printf("BornAKing: gata. Erori: %d (vezi Command Line History)", errors)
end
'''
open('/home/claude/born-a-king-lumini/grandma3/BornAKing.lua','w').write(lua)
xml='''<?xml version="1.0" encoding="UTF-8"?>
<GMA3 DataVersion="2.2.5.2">
	<Plugin Name="BornAKing" Version="1.0.0">
		<ComponentLua Name="BornAKing" FileName="BornAKing.lua"/>
	</Plugin>
</GMA3>
'''
open('/home/claude/born-a-king-lumini/grandma3/BornAKing.xml','w').write(xml)
print(len(L),'cues')
