/* ===== Accueil : Pronote + cahier de texte perso ===== */
let PN=null,PNload=null,pnDay=null,pnWeek=0;
const PN_COL=['#3b82f6','#eab308','#22c55e','#ef4444','#a855f7','#06b6d4','#f97316','#ec4899'];
const pnCol=s=>{let h=0;for(const ch of String(s||''))h=(h*31+ch.charCodeAt(0))>>>0;return PN_COL[h%PN_COL.length];};
const MABR=['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.'];
const JOURS=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'],MOIS=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'];
const dkey=d=>{const x=new Date(d);return x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0');};
const hm=d=>{const x=new Date(d);return String(x.getHours()).padStart(2,'0')+'h'+String(x.getMinutes()).padStart(2,'0');};
const cap=s=>s.charAt(0).toUpperCase()+s.slice(1);
const nice=s=>{s=String(s||'');return s.length>2&&s===s.toUpperCase()?s.charAt(0)+s.slice(1).toLowerCase():s;};
function loadPN(){if(!PNload)PNload=fetch('pronote.json?t='+Date.now(),{cache:'no-store'}).then(r=>r.ok?r.json():null).catch(()=>null).then(j=>PN=j);return PNload;}
function renderPronote(){
 const box=$('#pnote');if(!box)return;
 const agenda=get('home','agenda')||[];
 const today=new Date();today.setHours(0,0,0,0);const tk=dkey(today);
 const dev=[...(PN&&PN.devoirs||[]).map(d=>({src:'pn',type:'Devoir',matiere:nice(d.matiere),titre:d.texte.split('\n')[0].slice(0,140),texte:d.texte,date:dkey(d.pour),pj:d.pj||[]})),
   ...agenda.map((a,i)=>({src:'moi',i,type:a.type||'Devoir',matiere:a.matiere||'',titre:a.titre||'',texte:a.texte||'',date:a.date}))]
   .filter(x=>x.date>=tk).sort((a,b)=>a.date.localeCompare(b.date));
 const cours=(PN&&PN.cours)||[];
 const in7=dkey(new Date(today.getTime()+7*864e5));
 const nextCtl=dev.find(x=>/contr|éval|oral|ds/i.test(x.type))||null;
 const todayC=cours.filter(c=>dkey(c.debut)===tk&&!c.annule);
 const n7=dev.filter(x=>x.date<=in7&&x.type==='Devoir').length;
 const dlabel=k=>{const d=new Date(k+'T00:00');return {n:d.getDate(),j:cap(JOURS[d.getDay()]),m:MOIS[d.getMonth()],diff:Math.round((d-today)/864e5)};};
 const groups={};dev.forEach(x=>(groups[x.date]=groups[x.date]||[]).push(x));
 const card=x=>`<details class="pn-card" style="--pc:${pnCol(x.matiere)}"><summary><span class="pn-type ${/contr|éval|oral|ds/i.test(x.type)?'ctl':''}">${esc(x.type)}</span>${x.src==='moi'?'<span class="pn-moi">ajouté par moi</span>':'<span class="pn-src">Pronote</span>'}
  <b class="pn-tit">${esc(x.titre||x.texte.slice(0,100)||'(sans titre)')}</b><span class="pn-mat">${esc(x.matiere)}</span></summary>
  <div class="pn-body">${esc(x.texte).replace(/\n/g,'<br>')}${x.pj&&x.pj.length?`<p class="pn-pj">📎 ${x.pj.map(esc).join(', ')}</p>`:''}${x.src==='moi'&&isAdmin?`<button class="mini danger" data-del="${x.i}">Supprimer</button>`:''}</div></details>`;
 // emploi du temps
 const mon=new Date(today);mon.setDate(mon.getDate()-((mon.getDay()+6)%7)+7*pnWeek);
 const days=[0,1,2,3,4].map(i=>new Date(mon.getTime()+i*864e5));
 if(!pnDay||!days.some(d=>dkey(d)===pnDay))pnDay=dkey(days.find(d=>dkey(d)===tk)||days[0]);
 const dayC=cours.filter(c=>dkey(c.debut)===pnDay);
 const maj=PN&&PN.maj?new Date(PN.maj):null;
 box.innerHTML=`<div class="pn-head"><h2>Pronote</h2><span class="pn-maj">${maj?'mis à jour le '+maj.getDate()+' '+MOIS[maj.getMonth()]+' à '+hm(maj):'pas encore connecté'}</span></div>
 <div class="pn-sum">
  <div><span class="dot"></span><span class="k">Aujourd'hui</span><span class="v">${todayC.length?todayC.length+' cours · '+hm(todayC[0].debut)+' – '+hm(todayC[todayC.length-1].fin):'Rien de prévu'}</span></div>
  <div><span class="dot red"></span><span class="k">Prochain contrôle</span><span class="v">${nextCtl?(()=>{const l=dlabel(nextCtl.date);return `${l.j} ${l.n} · ${esc(nextCtl.matiere||nextCtl.titre)}<small>${l.diff===0?"aujourd'hui":l.diff===1?'demain':'dans '+l.diff+' jours'}</small>`;})():'Aucun de prévu'}</span></div>
  <div><span class="dot"></span><span class="k">D'ici 7 jours</span><span class="v">${n7} devoir${n7>1?'s':''} à rendre</span></div></div>
 ${isAdmin?`<details class="pn-add"><summary>+ Ajouter au cahier de texte</summary><form id="pnform"><div class="pn-row"><input type="date" name="date" required value="${dkey(new Date(today.getTime()+864e5))}"><select name="type"><option>Devoir</option><option>Contrôle</option><option>Oral</option><option>À savoir</option></select><input name="matiere" placeholder="Matière" list="pnmat" required></div><input name="titre" placeholder="Titre (ex. Exercices 3 et 4 p. 52)" required><textarea name="texte" placeholder="Détails (optionnel)"></textarea><button class="btn">Ajouter</button><datalist id="pnmat">${[...new Set([...cours.map(c=>nice(c.matiere)),...SITE.subjects.map(s=>s.n)])].map(m=>`<option value="${esc(m)}">`).join('')}</datalist></form></details>`:''}
 ${rvHTML()}
 <h3 class="pn-h3">À venir <span>${dev.length}</span></h3>
 ${dev.length?Object.keys(groups).map(k=>{const l=dlabel(k);return `<div class="pn-day"><span class="pn-num">${l.n}</span><span class="pn-dj"><b>${l.j}</b>${l.m}</span><span class="pn-in">${l.diff===0?"Aujourd'hui":l.diff===1?'Demain':'Dans '+l.diff+' j'}</span></div>${groups[k].map(card).join('')}`;}).join(''):'<p class="pn-empty">Aucun devoir à venir.</p>'}
 <h3 class="pn-h3">Emploi du temps</h3>
 <div class="pn-wk"><span>${days[0].getDate()} ${MABR[days[0].getMonth()]} – ${days[4].getDate()} ${MABR[days[4].getMonth()]}</span><button class="mini" data-w="-1">‹</button><button class="mini" data-w="0">Aujourd'hui</button><button class="mini" data-w="1">›</button></div>
 <div class="pn-edt"><div class="pn-days">${days.map(d=>`<button data-d="${dkey(d)}" class="${dkey(d)===pnDay?'on':''}"><small>${JOURS[d.getDay()].slice(0,3).toUpperCase()}</small><b>${d.getDate()}</b></button>`).join('')}</div>
 ${dayC.length?dayC.map(c=>`<div class="pn-c ${c.annule?'ann':''}" style="--pc:${pnCol(c.matiere)}"><b>${esc(nice(c.matiere))}</b>${c.annule||c.statut?`<span class="pn-st">${esc(c.statut||'Annulé')}</span>`:''}<span class="pn-h">${hm(c.debut)} – ${hm(c.fin)}</span><span class="pn-sr"><b>${esc(c.salle)}</b> ${esc(c.prof)}</span>${c.groupe?`<small>${esc(c.groupe)}</small>`:''}</div>`).join(''):`<p class="pn-empty">${cours.length?'Pas de cours ce jour-là.':'L\'emploi du temps apparaîtra quand Pronote sera connecté.'}</p>`}</div>`;
 box.querySelector('.pn-days').addEventListener('click',e=>{const b=e.target.closest('[data-d]');if(!b)return;pnDay=b.dataset.d;renderPronote();});
 box.querySelector('.pn-wk').addEventListener('click',e=>{const b=e.target.closest('[data-w]');if(!b)return;const w=+b.dataset.w;pnWeek=w===0?0:pnWeek+w;pnDay=null;renderPronote();});
 box.addEventListener('click',async e=>{const b=e.target.closest('[data-del]');if(!b)return;e.preventDefault();const A=draft('home','agenda');A.splice(+b.dataset.del,1);touch('home','agenda');await saveAll();renderPronote();});
 const f=$('#pnform');if(f)f.onsubmit=async e=>{e.preventDefault();const d=Object.fromEntries(new FormData(f));const A=draft('home','agenda');A.push({date:d.date,type:d.type,matiere:d.matiere.trim(),titre:d.titre.trim(),texte:d.texte.trim()});A.sort((a,b)=>a.date.localeCompare(b.date));touch('home','agenda');await saveAll();renderPronote();};
}

/* ===== À réviser : contrôles à venir (Pronote + cahier de texte) → chapitres du site ===== */
const RV_SUBJ=[[/math/,'maths'],[/physique|chimie/,'physique'],[/anglais|english/,'anglais'],[/culture|fran[cç]ais|expression/,'cge'],[/c\+\+|programm|neou|n[ée]ou/,'prog'],[/web|html|php|javascript|de cecco/,'web'],[/linux|r[ée]seau|leroy|informatique/,'reseaux']];
const RV_TEST=/contr[ôo]le|\bds\b|devoir surveill|[ée]valuation|interro|\btest\b|\boral\b|examen|bac blanc/i;
const rvNorm=s=>String(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
const RV_STOP=new Set('les des une pour avec dans sur par aux est sont que qui son ses leur cours chapitre controle debut fin tout toute tous faire revoir exercice exercices question questions page pages lundi mardi mercredi jeudi vendredi'.split(' '));
const rvWords=s=>rvNorm(s).split(/[^a-z0-9+]+/).filter(w=>w.length>3&&!RV_STOP.has(w)).map(w=>w.replace(/(s|x)$/,''));
function rvSubject(it){const t=rvNorm(it.matiere+' '+it.titre+' '+it.texte);for(const [re,id] of RV_SUBJ)if(re.test(t)&&subj(id))return id;return null;}
function rvChapters(id,it){
 const ch=get(id,'cours');if(!ch.length)return [];
 let txt=rvNorm(it.titre+' '+it.texte);
 // numéros donnés à la main : « bulles 2 à 6 », « chapitres 2,3,5 »
 const nm=txt.match(/(?:bulles?)\s*(?:n[°o]?\s*)?((?:\d+\s*(?:a|-|,|et)\s*)*\d+)/);
 if(nm){const L=[];nm[1].replace(/(\d+)\s*(?:a|-)\s*(\d+)|(\d+)/g,(m,x,y,z)=>{if(z)L.push(+z);else for(let k=+x;k<=+y;k++)L.push(k);});
  return [...new Set(L)].filter(n=>n>=1&&n<=ch.length).map(n=>({i:n-1,t:ch[n-1].t,a:ch[n-1].a}));}
 // exclusions : « pas l'argument », « sauf les équations », « sans Euler »
 const NEG=new Set();txt=txt.replace(/\b(?:pas|sauf|sans|hors)\b([^.;!?\n]*)/g,(m,x)=>{rvWords(x).forEach(w=>NEG.add(w));return ' ';});
 const W=new Set(rvWords(txt));if(!W.size)return [];
 // 1) le chapitre (axe) cité dans le texte : « nombres complexes », « signaux alternatifs »…
 let best=0,ax=null;const seen={};ch.forEach(c=>{if(c.a&&!seen[c.a]){seen[c.a]=1;const n=rvWords(c.a).filter(w=>W.has(w)).length;if(n>best){best=n;ax=c.a;}}});
 const wantTP=/\btp\d*\b/.test(txt);
 let L=ch.map((c,i)=>({i,t:c.t,a:c.a})).filter(x=>(!ax||x.a===ax)&&(wantTP||ax||!/\btp\b/i.test(x.a||''))&&!rvWords(x.t).some(w=>NEG.has(w)));
 // 2) dans ce chapitre, les bulles dont le titre correspond aux notions citées
 const df={};L.forEach(x=>new Set(rvWords(x.t)).forEach(w=>df[w]=(df[w]||0)+1));
 L.forEach(x=>{const own=new Set(rvWords(x.a||''));x.s=0;for(const w of new Set(rvWords(x.t)))if(W.has(w)&&!own.has(w))x.s+=1/df[w];});
 const top=Math.max(0,...L.map(x=>x.s));
 if(top>=0.5)return L.filter(x=>x.s>=0.5);
 return ax?L:[];
}
// chapitres à réviser dans les 3 prochains jours, pour marquer les bulles du cours
function rvMarks(id){const out={};if(!PN&&!(get('home','agenda')||[]).length)return out;
 const t=new Date();t.setHours(0,0,0,0);const lim=dkey(new Date(t.getTime()+3*864e5));
 rvList().filter(x=>x.sid===id&&x.date<=lim).forEach(x=>x.ch.forEach(c=>{if(!out[c.i])out[c.i]=x;}));return out;}
function rvList(){
 const today=new Date();today.setHours(0,0,0,0);const tk=dkey(today),lim=dkey(new Date(today.getTime()+14*864e5));
 const agenda=get('home','agenda')||[];
 const items=[...(PN&&PN.devoirs||[]).map(d=>({src:'Pronote',type:'Devoir',matiere:nice(d.matiere),titre:d.texte.split('\n')[0].slice(0,160),texte:d.texte,date:dkey(d.pour)})),
  ...agenda.map(a=>({src:'moi',type:a.type||'Devoir',matiere:a.matiere||'',titre:a.titre||'',texte:a.texte||'',date:a.date}))]
  .filter(x=>x.date>=tk&&x.date<=lim&&(/contr[ôo]le|oral|ds/i.test(x.type)||RV_TEST.test(x.titre+' '+x.texte)));
 items.forEach(x=>{x.sid=rvSubject(x);x.ch=x.sid?rvChapters(x.sid,x):[];});
 // même contrôle noté dans le cahier de texte avec ses bulles : le devoir Pronote reprend ces bulles
 items.forEach(x=>{if(x.src!=='Pronote'||!x.sid)return;const y=items.find(z=>z.src==='moi'&&z.sid===x.sid&&z.date===x.date&&/\bbulles?\b/i.test(z.texte)&&z.ch.length);if(y)x.ch=y.ch;});
 return items.sort((a,b)=>a.date.localeCompare(b.date));
}
function rvWhen(k){const d=new Date(k+'T00:00');const t=new Date();t.setHours(0,0,0,0);const n=Math.round((d-t)/864e5);return (n===0?"Aujourd'hui":n===1?'Demain':cap(JOURS[d.getDay()])+' '+d.getDate()+' '+MOIS[d.getMonth()]);}
function rvCard(x){const s=x.sid?subj(x.sid):null;const n=x.ch.length;
 const links=s?[['cours','Cours'],['qcm','QCM'],['exos','Exercices'],['docs','Documents']].filter(([k])=>k==='cours'||get(x.sid,k).length).map(([k,l])=>`<a href="#${x.sid}-${k}">${l}</a>`).join(''):'';
 return `<details class="rv"><summary><span class="rvd">${rvWhen(x.date)}</span><span class="rvm"><b>${esc(s?s.n:x.matiere)}</b><small>${esc(x.type)} · ${esc(x.titre.replace(new RegExp('^'+x.type+'\\s*:\\s*','i'),''))}</small></span><span class="rvn">${n?n+' chapitre'+(n>1?'s':''):'Réviser'}</span></summary>
 <div class="rvbody">${n?`<ol class="rvc">${x.ch.map(c=>`<li><a href="#${x.sid}-cours-${c.i}">${esc(c.t)}</a></li>`).join('')}</ol>`:'<p class="rvl">Pas de chapitre précis trouvé : ouvre la matière.</p>'}${links?`<div class="rvb">${links}</div>`:''}</div></details>`;}
function rvHTML(){const L=rvList();return L.length?`<h3 class="pn-h3">À réviser <span>${L.length}</span></h3><div class="rvlist">${L.map(rvCard).join('')}</div>`:'';}

VIEW.docs=(m,sec)=>{const D=get(m.id,'docs');const groups={};D.forEach(x=>{(groups[x.a]=groups[x.a]||[]).push(x);});
 sec.innerHTML=`<p class="sub2">Les documents des profs, rangés par chapitre. Ils s'ouvrent dans un nouvel onglet.</p>`+Object.entries(groups).map(([a,L])=>`<h2 class="axe">${esc(a)}</h2>`+L.map(x=>`<div class="dgrp"><h3>${esc(x.t)}</h3><ul class="docs">${x.d.map(d=>`<li><a href="${esc(d.u)}" target="_blank" rel="noopener">${esc(d.n)}</a></li>`).join('')}</ul></div>`).join('')).join('');};
