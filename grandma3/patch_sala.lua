return function()
  local f = io.open('/Users/gabi/MALightingTechnology/bak/patch_sala.txt','w')
  local function ft(name) for i=1, Patch().FixtureTypes:Count() do local t = Patch().FixtureTypes[i]; if string.find(t.name, name, 1, true) then return t end end end
  local L = {
  {"Dimmer", 101, "ST1a", "2.099"},
  {"Dimmer", 102, "ST1b", "2.100"},
  {"Dimmer", 103, "ST2a", "2.101"},
  {"Dimmer", 104, "ST2b", "2.102"},
  {"Dimmer", 105, "ST5a", "2.111"},
  {"Dimmer", 106, "ST5b", "2.112"},
  {"Dimmer", 107, "ST6a", "2.113"},
  {"Dimmer", 108, "ST6b", "2.114"},
  {"Dimmer", 111, "ST3a", "2.097"},
  {"Dimmer", 112, "ST3b", "2.106"},
  {"Dimmer", 113, "ST4a", "2.108"},
  {"Dimmer", 114, "ST4b", "2.115"},
  {"Beam Wash 19E", 201, "Z2", "2.131"},
  {"Beam Wash 19E", 202, "Z3", "2.151"},
  {"Beam Wash 19E", 203, "Z4", "2.171"},
  {"Beam Wash 19E", 204, "Z5", "2.191"},
  {"Beam Wash 19E", 205, "Z6", "2.211"},
  {"Beam Wash 19E", 206, "Z7", "2.231"},
  {"Beam Wash 19E", 207, "Z8", "2.251"},
  {"Beam Wash 19E", 208, "Z9", "2.271"},
  {"Beam Wash 19E", 209, "Z10", "2.291"},
  {"Beam Wash 19E", 210, "Z11", "2.311"},
  {"FOS Wash 600", 221, "Z1", "2.331"},
  {"FOS Wash 600", 222, "Z12", "2.349"},
  {"FOS Wash 600", 301, "P1", "1.145"},
  {"FOS Wash 600", 302, "P1", "1.199"},
  {"FOS Wash 600", 303, "P1", "1.037"},
  {"FOS Wash 600", 304, "P1", "1.217"},
  {"FOS Wash 600", 305, "P2", "1.055"},
  {"FOS Wash 600", 306, "P2", "1.001"},
  {"FOS Wash 600", 307, "P3", "1.073"},
  {"FOS Wash 600", 308, "P4", "1.163"},
  {"FOS Wash 600", 309, "P5", "1.091"},
  {"FOS Wash 600", 310, "P6", "1.109"},
  {"FOS Wash 600", 311, "P6", "1.019"},
  {"FOS Wash 600", 312, "P7", "1.181"},
  {"FOS Wash 600", 313, "P7", "1.253"},
  {"FOS Wash 600", 314, "P7", "1.127"},
  {"FOS Wash 600", 315, "P7", "1.235"},
  {"Focus Spot Three", 321, "P2", "1.271"},
  {"Focus Spot Three", 322, "P2", "1.343"},
  {"Focus Spot Three", 323, "P3", "1.289"},
  {"Focus Spot Three", 324, "P4", "1.307"},
  {"Focus Spot Three", 325, "P5", "1.325"},
  {"Focus Spot Three", 326, "P5", "1.361"},
  {"Dimmer", 401, "T2a", "2.004"},
  {"Dimmer", 402, "T2b", "2.007"},
  {"Dimmer", 403, "T5a", "2.009"},
  {"Dimmer", 404, "T5b", "2.012"},
  {"Dimmer", 405, "T1", "2.050"},
  {"Dimmer", 406, "T3", "2.055"},
  {"Dimmer", 407, "T4", "2.057"},
  {"Dimmer", 408, "T6", "2.062"},
  {"FOS Wash 600", 521, "T1", "2.367"},
  {"FOS Wash 600", 522, "T2", "2.385"},
  {"FOS Wash 600", 523, "T4", "2.403"},
  {"FOS Wash 600", 524, "T5", "2.421"},
  {"LED - IRGB", 611, "F1", nil},
  {"LED - IRGB", 612, "F2", nil},
  {"LED - IRGB", 613, "F3", nil},
  {"LED - IRGB", 614, "F4", nil},
  {"LED - IRGB", 615, "F5", nil},
  {"LED - IRGB", 616, "F6", nil},
  {"LED - IRGB", 631, "Tobe1", nil},
  {"LED - IRGB", 632, "Tobe2", nil},
  {"LED - IRGB", 633, "Tobe3", nil},
  {"LED - IRGB", 634, "Tobe4", nil},
  {"LED - IRGB", 641, "Rezervă1", nil},
  {"LED - IRGB", 642, "Rezervă2", nil},
  {"LED - IRGB", 643, "Rezervă3", nil},
  {"LED - IRGB", 644, "Rezervă4", nil},
  {"LED - IRGB", 645, "Rezervă5", nil},
  {"LED - IRGB", 646, "Rezervă6", nil},
  }
  local ok, bad = 0, 0
  for _, x in ipairs(L) do
    local t = ft(x[1])
    if not t then f:write("lipseste tipul ", x[1], "\n"); bad = bad + 1 else
      local tab = {mode = t.DMXModes[1], amount = 1, fid = tostring(x[2]), name = x[3]}
      if x[4] then tab.patch = {x[4]} end
      local r = AddFixtures(tab)
      if r ~= nil then ok = ok + 1 else bad = bad + 1; f:write("esuat ", x[2], " ", x[3], "\n") end
    end
  end
  f:write("adaugate ", ok, " esuate ", bad, "\n"); f:close()
  Printf("PATCH sala: %d adaugate, %d esuate", ok, bad)
end
