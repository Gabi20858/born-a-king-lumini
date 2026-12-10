return function()
  local f = io.open("/Users/gabi/MALightingTechnology/bak/layout2d.txt","w")
  local okr, err = pcall(function()
  local D = {
    {101,-471,-315,"ST1a"},
    {102,-371,-315,"ST1b"},
    {103,-270,-315,"ST2a"},
    {104,-220,-315,"ST2b"},
    {105,231,-315,"ST5a"},
    {106,281,-315,"ST5b"},
    {107,382,-315,"ST6a"},
    {108,482,-315,"ST6b"},
    {111,-521,-315,"ST3a"},
    {112,-20,-315,"ST3b"},
    {113,30,-315,"ST4a"},
    {114,532,-315,"ST4b"},
    {201,-421,-315,"Z2"},
    {202,-320,-315,"Z3"},
    {203,-170,-315,"Z4"},
    {204,-120,-315,"Z5"},
    {205,-70,-315,"Z6"},
    {206,80,-315,"Z7"},
    {207,130,-315,"Z8"},
    {208,180,-315,"Z9"},
    {209,332,-315,"Z10"},
    {210,432,-315,"Z11"},
    {221,-571,-315,"Z1"},
    {222,582,-315,"Z12"},
    {301,-420,345,"P1"},
    {302,-372,578,"P1"},
    {303,-420,197,"P1"},
    {304,-410,114,"P1"},
    {305,-271,197,"P2"},
    {306,-253,38,"P2"},
    {307,-125,197,"P3"},
    {308,10,349,"P4"},
    {309,136,199,"P5"},
    {310,261,197,"P6"},
    {311,243,38,"P6"},
    {312,420,349,"P7"},
    {313,384,576,"P7"},
    {314,420,199,"P7"},
    {315,396,112,"P7"},
    {321,-199,199,"P2"},
    {322,-201,358,"P2"},
    {323,-65,197,"P3"},
    {324,86,199,"P4"},
    {325,205,199,"P5"},
    {326,367,357,"P5"},
    {401,-241,568,"T2a"},
    {402,-72,568,"T2b"},
    {403,106,568,"T5a"},
    {404,303,566,"T5b"},
    {405,-346,209,"T1"},
    {406,-15,209,"T3"},
    {407,36,209,"T4"},
    {408,340,211,"T6"},
    {521,-728,-665,"T1"},
    {522,-672,-665,"T2"},
    {523,672,-665,"T4"},
    {524,728,-665,"T5"},
    {611,-315,322,"F1"},
    {612,-189,307,"F2"},
    {613,-63,322,"F3"},
    {614,63,322,"F4"},
    {615,116,322,"F5"},
    {616,320,299,"F6"},
    {631,166,343,"Tobe1"},
    {632,216,343,"Tobe2"},
    {633,317,350,"Tobe3"},
    {634,267,343,"Tobe4"},
    {641,592,630,"Rezervă1"},
    {642,642,630,"Rezervă2"},
    {643,692,630,"Rezervă3"},
    {644,743,630,"Rezervă4"},
    {645,793,630,"Rezervă5"},
    {646,843,630,"Rezervă6"},
  }
  f:write('start\n'); f:flush()
  Cmd('Delete Layout 1 /NoConfirm')
  Cmd('Store Layout 1 "Scena 2D"')
  for _,d in ipairs(D) do Cmd('Assign Fixture '..d[1]..' At Layout 1') end
  f:write('assign gata\n'); f:flush()
  local L = DataPool().Layouts[1]
  f:write('L=', tostring(L), '\n'); f:flush()
  local pos = {}
  for _,d in ipairs(D) do pos[d[1]] = d end
  local els = L:Children()
  f:write("elemente ", #els, "\n")
  local ok, miss = 0, 0
  for _,e in ipairs(els) do
    local o = e.object
    local fid = o and tonumber(o.fid)
    local d = fid and pos[fid]
    if d then e:Set("PosX", tostring(d[2])); e:Set("PosY", tostring(d[3])); e:Set("Width","44"); e:Set("Height","44"); ok = ok + 1 else miss = miss + 1 end
  end
  f:write("puse ", ok, " fara ", miss, "\n")
  Printf("Layout 2D: %d puse, %d fara", ok, miss)
  end)
  if not okr then f:write("EROARE ", tostring(err), "\n") end
  f:close()
end
