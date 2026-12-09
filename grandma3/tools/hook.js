window.__exp = () => {
  const ck = c => Object.keys(C).find(k => new THREE.Color(C[k][1]).equals(c)) || '?';
  const FX = [ // [nume, grup, tip, par, latură]
    ['ST1','stO','st'],['ST2','stO','st'],['ST3','stS','st'],['ST4','stS','st'],['ST5','stB','st'],['ST6','stB','st'],
    ['Z1','zS','z',0,'S'],['Z2','zC','z',0,'S'],['Z3','zL','z',0,'S'],['Z4','zC','z'],['Z5','zL','z'],['Z6','zL','z',0,'1'],['Z7','zR','z'],['Z8','zR','z'],['Z9','zC','z'],['Z10','zR','z',0,'D'],['Z11','zC','z',0,'D'],['Z12','zB','z',0,'D'],
    ['P1','pO','p',0],['P2','pO','p',1],['P3','pC','p',0],['P4','pC','p',1],['P5','pC','p',0],['P6','pB','p',1],['P7','pB','p',0],
    ['R1','rS','p',0],['R2','rS','p',1],['R3','rS','p',0],['R4','rD','p',1],['R5','rD','p',0],['R6','rD','p',1],
    ['T1','tvS','t',0,'S'],['T2','tvS','t',0,'S'],['T3','tvS','t',0,'S'],['T4','tvD','t',0,'D'],['T5','tvD','t',0,'D'],['T6','tvD','t',0,'D'],
    ['F1','fL','p',0],['F2','fL','p',1],['F3','fL','p',0],['F4','fR','p',1],['F5','fR','p',0],['F6','fR','p',1],
    ['B1','bk','b'],['B2','bk','b'],['B3','bk','b'],['W1','wwS','p'],['W2','wwS','p'],['W3','wwD','p'],['W4','wwD','p']];
  document.getElementById('fol').checked = false;
  const res = [];
  SONGS.forEach((sg,s) => sg[3].forEach((c,j) => {
    loadSong(s,j); const T = to || cur, m = T.m;
    const lv = {st:T.st/100, p:T.p/100, z:Math.min(1,T.z/100), t:T.t/100}, p2 = T.p2/100;
    const ext = c[9] || {}, steady = !ext.alt;
    const fix = {};
    for(const [n,g,ty,ev,side] of FX){
      let v = 0, col = null;
      if(ty==='st') v = lv.st*m[g];
      else if(ty==='z'){ v = lv.z*m[g]; col = ck(T.cz); }
      else if(ty==='p'){ v = (ev ? p2 : lv.p)*m[g]; col = ck(ev ? T.cp2 : T.cp); }
      else if(ty==='b'){ v = (lv.p>0||lv.st>0 ? Math.max(.12, lv.p*.4) : 0)*m[g]; col = ck(T.cp); }
      else if(ty==='t'){ v = lv.t*m[g]; col = 'aur'; }
      if(ty==='z' && solo && SOLOZ.has(n) && !solo.has(n)) v = 0;
      if(ty==='st') v *= stf(n);
      if(side==='1') v = Math.max(v, T.one/100);
      if((side==='S'||side==='D') && steady){ const f = (side==='S'?T.sS:T.sD)/100; if(f>v){ v = f; if(ty==='t') col = ck(T.cz); } }
      if(T.X && T.X[n]){ v = T.X[n][0]/100; col = ty==='st' ? null : ck(T.X[n][1]); }
      fix[n] = [Math.round(Math.min(1,v)*100), col];
    }
    res.push({song:s, songName:sg[0], idx:j, num:num(s,j), name:c[0], fade:c[3], note:c[4]||'', alt:ext.alt||0, sd:ext.sd||null, fx:ext.fx||'', a:ext.a||1, pub:ext.pub||0, pmove:ext.pmove||'', fs:T.f, fix});
  }));
  return res;
};
