{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const store={get(k){try{return localStorage.getItem(k);}catch(e){return null;}},set(k,v){try{localStorage.setItem(k,v);}catch(e){}},del(k){try{localStorage.removeItem(k);}catch(e){}}};
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
const clone=o=>JSON.parse(JSON.stringify(o));

/* ====================== CONTENU PAR DÉFAUT ====================== */
const ICONS={
 web:'<path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/><circle cx="12" cy="12" r="9"/>',
 code:'<path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
 net:'<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-2h12v2"/>',
 term:'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="m7 9 3 3-3 3M12 15h5"/>',
 cyber:'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 book:'<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5"/>',
 lang:'<path d="M4 5h9M8.5 3v2M6 5c1 4 4 7 7 8M11 5c-1 4-4 7-7 8M13 21l4-9 4 9M14.5 18h5"/>',
 math:'<path d="M5 6h6M8 3v6M14 6h5M5 16l5 5M10 16l-5 5M14 16h5M14 20h5"/>',
 phys:'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 elec:'<path d="M4 12h3l2-5 3 10 2-5h6"/>',
 star:'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>'
};
const COLORS={teal:'var(--teal)',brun:'var(--brun)',ocre:'var(--ocre)',rouille:'var(--rouille)',noir:'var(--noir)'};
const DEF_SITE={titre:'Mes cours',lead:'Toutes mes matières au même endroit : cours rangés par chapitre, QCM, exercices et DS corrigés pour réviser vite.',
 eyebrow:'BTS CIEL 1 · Gaston Bachelard · 2026–2027',subjects:[
 {id:'web',n:'Web et Internet',r:'HTML, CSS, JavaScript, regex, PHP, sessions',p:'De Cecco',i:'web',c:'teal',g:'pro'},
 {id:'prog',n:'Programmation',r:'Algorithmique et développement',p:'Néou',i:'code',c:'brun',g:'pro'},
 {id:'reseaux',n:'Systèmes et réseaux',r:'Linux : ligne de commande, droits, utilisateurs, redirections',p:'Leroy',i:'term',c:'ocre',g:'pro',memo:true,term:true},
 {id:'cge',n:'Culture générale et expression',r:'Français',p:'Inociencio',i:'book',c:'rouille',g:'gen'},
 {id:'anglais',n:'Anglais',r:'Langue vivante',p:'Kyte',i:'lang',c:'teal',g:'gen'},
 {id:'maths',n:'Mathématiques',r:'Nombres complexes',p:'El Handouz',i:'math',c:'noir',g:'gen'},
 {id:'physique',n:'Physique-chimie',r:'Régime continu, signaux alternatifs',p:'',i:'phys',c:'ocre',g:'gen'}]};
const SECS=[['cours','Cours'],['memo','Mémo'],['qcm','QCM'],['exos','Exercices'],['tp','Comptes rendus TP'],['pieges','Questions pièges'],['ds','DS'],['term','Terminal'],['sandbox','Bac à sable'],['vm','Vraie VM Linux'],['docs','Documents']];
const EMPTY={agenda:[],docs:[],cours:[],memo:[],qcm:[],exos:[],tp:[],pieges:[],ds:{real:'',blanc:[]}};
// Les TP rangés comme chapitres (axe « TP … ») passent dans l'onglet Comptes rendus TP
function splitTP(list){const cours=[],tp=[];list.forEach((c,i)=>{if(/^(TP\b|.*— TP$)/.test(c.a||'')){const prof=((c.a||'').match(/([A-Z]\. [A-Z][a-zé]+)/)||[])[1]||'';
  tp.push({id:'x'+i+'-'+(c.t.match(/TP\s*\d+/)||['tp'])[0].replace(/\s/g,''),t:c.t,h:c.h,nav:(prof?prof.split(' ')[1]+' ':'')+((c.t.match(/TP\s*\d+/)||[c.t.slice(0,12)])[0])});}else cours.push(c);});return {cours,tp};}
const PROG_S=splitTP(AMI.prog.cours),PHYS_S=splitTP(AMI.physique.cours);
const DEFAULTS={reseaux:{cours:DEF_COURS,memo:MEMO,qcm:QCM_BANK,exos:EXOS,tp:TPS,pieges:PIEGES,ds:{real:DS_LEROY,blanc:DSBLANC},docs:AMI.reseaux.docs},
 web:{cours:WEB_COURS,memo:WEB_MEMO,qcm:WEB_QCM,exos:WEB_EXOS,tp:WEB_TPS,pieges:WEB_PIEGES,ds:{real:'',blanc:WEB_DS},docs:AMI.web.docs},
 prog:{cours:PROG_S.cours,tp:PROG_S.tp,qcm:AMI.prog.qcm,exos:AMI.prog.exos,docs:AMI.prog.docs},
 maths:{cours:AMI.maths.cours.concat(MATHS_COURS),memo:MATHS_MEMO,qcm:AMI.maths.qcm.concat(MATHS_QCM),exos:AMI.maths.exos.concat(MATHS_EXOS),pieges:MATHS_PIEGES,docs:AMI.maths.docs},
 cge:{cours:CGE_COURS,qcm:CGE_QCM,exos:CGE_EXOS},
 physique:{cours:PHYS_S.cours.concat(PHYS_COURS),tp:PHYS_S.tp,memo:PHYS_MEMO,qcm:AMI.physique.qcm.concat(PHYS_QCM),exos:AMI.physique.exos.concat(PHYS_EXOS),pieges:PHYS_PIEGES,ds:{real:'',blanc:PHYS_DS},docs:AMI.physique.docs}};
function defOf(id,sec){const d=DEFAULTS[id]&&DEFAULTS[id][sec];return clone(d!==undefined?d:EMPTY[sec]);}

/* ====================== ÉTAT ====================== */
let SITE=clone(DEF_SITE);
const CACHE={};            // CACHE[id+'__'+sec] = valeur enregistrée (ou défaut)
const FROMDB={};           // vrai si la valeur vient de la base
let db=null,user=null,isAdmin=false,editMode=false;
const DRAFT={};            // brouillons en cours d'édition
const DIRTY=new Set();
const DEVKEY='lx-dev-admin';
function get(id,sec){const k=id+'__'+sec;if(DRAFT[k]!==undefined)return DRAFT[k];if(CACHE[k]===undefined)CACHE[k]=defOf(id,sec);let v=CACHE[k];if(sec==='ds'&&(!v||typeof v!=='object'||Array.isArray(v)))v=CACHE[k]={real:'',blanc:[]};if(sec==='ds'){v.blanc=v.blanc||[];v.real=v.real||'';}else if(!Array.isArray(v))v=CACHE[k]=defOf(id,sec);return v;}
function draft(id,sec){const k=id+'__'+sec;if(DRAFT[k]===undefined)DRAFT[k]=clone(get(id,sec));return DRAFT[k];}
function touch(id,sec){DIRTY.add(id+'__'+sec);updBar();}
let route={s:'accueil',t:'cours'};
function subj(id){return SITE.subjects.find(s=>s.id===id);}

/* ====================== NETTOYAGE HTML ====================== */
const OKTAGS=new Set('P BR B STRONG I EM U S CODE PRE KBD UL OL LI H3 H4 TABLE THEAD TBODY TR TH TD A SPAN DIV SUP SUB HR BLOCKQUOTE MARK SMALL IMG DETAILS SUMMARY'.split(' '));
function clean(html){
 const doc=new DOMParser().parseFromString('<div>'+String(html||'')+'</div>','text/html');const root=doc.body.firstChild;
 (function walk(n){[...n.childNodes].forEach(c=>{
  if(c.nodeType===1){
   if(!OKTAGS.has(c.tagName)){if(/^(SCRIPT|STYLE|IFRAME|OBJECT|EMBED|LINK|META|FORM|INPUT|BUTTON|TEXTAREA|SELECT|SVG|VIDEO|AUDIO)$/i.test(c.tagName)){c.remove();return;}const f=doc.createDocumentFragment();while(c.firstChild)f.appendChild(c.firstChild);c.replaceWith(f);walk(n);return;}
   [...c.attributes].forEach(a=>{const nm=a.name.toLowerCase();if(nm==='class'||nm==='colspan'||nm==='rowspan')return;if(nm==='href'&&/^docs\/[\w\/.()+-]+$/.test(a.value)){c.setAttribute('target','_blank');return;}if(nm==='href'&&/^https:\/\//i.test(a.value)){c.setAttribute('target','_blank');c.setAttribute('rel','noopener');return;}if(nm==='target'||nm==='rel')return;if(c.tagName==='IMG'&&((nm==='src'&&/^img\/[\w\/.-]+\.(svg|png|jpg|webp)$/.test(a.value))||nm==='alt'))return;c.removeAttribute(a.name);});
   if(c.tagName==='IMG'&&!c.getAttribute('src')){c.remove();return;}if(c.tagName==='IMG')c.setAttribute('loading','lazy');
   walk(c);}
  else if(c.nodeType!==3)c.remove();});})(root);
 return root.innerHTML;
}

/* ====================== GITHUB PAGES ====================== */
const GH={owner:'isma29z',repo:'mes-cours',path:'content.json',branch:'main'};
const ghMode=/(github\.io|pages\.dev)$/.test(location.hostname)||store.get('lx-gh-test')==='1';
let ghToken=store.get('lx-gh-token')||'';
async function ghLoad(){try{const r=await fetch('content.json?t='+Date.now(),{cache:'no-store'});if(!r.ok)return;const c=await r.json();
 if(c.site){CACHE['site__config']=c.site;SITE=c.site;FROMDB['site__config']=true;}
 for(const k in (c.pages||{})){CACHE[k]=c.pages[k];FROMDB[k]=true;}render();}catch(e){}}
const b64=s=>{const u=new TextEncoder().encode(s);let b='';for(let i=0;i<u.length;i+=32768)b+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(b);};
async function ghApi(path,opt){const r=await fetch('https://api.github.com/repos/'+GH.owner+'/'+GH.repo+path,Object.assign({headers:{Authorization:'Bearer '+ghToken,Accept:'application/vnd.github+json'}},opt||{}));return r;}
async function ghSaveAll(){
 const content={site:CACHE['site__config']&&FROMDB['site__config']?CACHE['site__config']:undefined,pages:{},at:new Date().toISOString()};
 for(const k in FROMDB)if(k!=='site__config'&&CACHE[k]!==undefined)content.pages[k]=CACHE[k];
 const cur=await ghApi('/contents/'+GH.path+'?ref='+GH.branch);let sha;if(cur.ok)sha=(await cur.json()).sha;
 const r=await ghApi('/contents/'+GH.path,{method:'PUT',body:JSON.stringify({message:'Mise à jour du site depuis le mode édition',content:b64(JSON.stringify(content)),sha,branch:GH.branch})});
 if(!r.ok)throw new Error('GitHub a refusé ('+r.status+') — vérifie ton jeton');
}
async function ghLogin(tok){ghToken=tok.trim();const r=await ghApi('');if(!r.ok)return false;const j=await r.json();if(!(j.permissions&&j.permissions.push))return false;store.set('lx-gh-token',ghToken);isAdmin=true;updBar();return true;}
/* ====================== BASE DE DONNÉES ====================== */
const SUBS={};const CHUNK=180000;
function docPath(k){return 'pages/'+k;}
async function loadDoc(k,snap){
 if(!snap.exists){delete FROMDB[k];CACHE[k]=undefined;return;}
 const d=snap.data();let s=d.s;
 if(d.n){const parts=[];for(let i=0;i<d.n;i++){const p=await db.doc(docPath(k+'__p'+i)).get();parts.push(p.exists?p.data().s:'');}s=parts.join('');}
 try{CACHE[k]=JSON.parse(s);FROMDB[k]=true;}catch(e){}
}
function watch(k){
 if(!db||SUBS[k])return;
 try{SUBS[k]=db.doc(docPath(k)).onSnapshot(async snap=>{if(snap.metadata.hasPendingWrites)return;await loadDoc(k,snap);if(DRAFT[k]===undefined)rerenderIfVisible(k);},()=>{});}catch(e){}
}
async function saveKey(k,val){
 const s=JSON.stringify(val);
 if(ghMode){CACHE[k]=val;FROMDB[k]=true;return;}
 if(!db){store.set('lx-local-'+k,s);CACHE[k]=val;FROMDB[k]=true;return;}
 if(s.length<=CHUNK){await db.doc(docPath(k)).set({s,n:0,at:Date.now()});}
 else{const n=Math.ceil(s.length/CHUNK);for(let i=0;i<n;i++)await db.doc(docPath(k+'__p'+i)).set({s:s.slice(i*CHUNK,(i+1)*CHUNK)});await db.doc(docPath(k)).set({n,at:Date.now()});}
 CACHE[k]=val;FROMDB[k]=true;
}
async function resetKey(k){if(ghMode){CACHE[k]=undefined;delete FROMDB[k];delete DRAFT[k];DIRTY.delete(k);await ghSaveAll();return;}if(!db){store.del('lx-local-'+k);}else await db.doc(docPath(k)).delete();CACHE[k]=undefined;delete FROMDB[k];delete DRAFT[k];DIRTY.delete(k);}
function loadLocal(){if(db||ghMode)return;for(let i=0;i<localStorage.length;i++){const key=localStorage.key(i);if(key&&key.startsWith('lx-local-')){try{const k=key.slice(9);CACHE[k]=JSON.parse(localStorage.getItem(key));FROMDB[k]=true;}catch(e){}}}
 if(CACHE['site__config'])SITE=CACHE['site__config'];}
function rerenderIfVisible(k){
 if(k==='site__config'){if(CACHE[k])SITE=CACHE[k];render();return;}
 const [id,sec]=k.split('__');if(route.s===id&&(route.t===sec||sec==='cours'))render();
}
async function saveAll(){
 if(!DIRTY.size)return true;
 setStatus('Enregistrement…');
 try{for(const k of [...DIRTY]){let v=DRAFT[k];if(k==='site__config'){v=DRAFT[k];SITE=v;}await saveKey(k,v);delete DRAFT[k];DIRTY.delete(k);}
  if(ghMode){await ghSaveAll();setStatus('Enregistré ✓ — visible par tous dans 1 à 2 minutes');}else setStatus('Enregistré ✓ — visible par tous');return true;}
 catch(e){setStatus('Échec de l\'enregistrement : '+(e&&e.message||e.code||'erreur')+' — réessaie');return false;}
 finally{updBar();}
}

/* ====================== BARRE ADMIN ====================== */
function setStatus(t){const el=$('#astatus');if(el)el.textContent=t;}
function updBar(){
 const bar=$('#admin');bar.hidden=!isAdmin;if(!isAdmin)return;
 $('#aedit').textContent=editMode?'Quitter l\'édition':'✎ Modifier le site';
 $('#aedit').classList.toggle('on',editMode);
 $('#asave').hidden=!editMode;$('#asave').disabled=!DIRTY.size;$('#asave').textContent=DIRTY.size?'Enregistrer ('+DIRTY.size+')':'Enregistré';
 $('#acancel').hidden=!editMode||!DIRTY.size;
 document.body.classList.toggle('editing',editMode);
}
function initAdmin(){
 $('#aedit').onclick=async()=>{if(editMode){if(DIRTY.size&&!(await saveAll()))return;editMode=false;}else editMode=true;updBar();render();};
 $('#asave').onclick=async()=>{await saveAll();render();};
 $('#acancel').onclick=()=>{for(const k of DIRTY)delete DRAFT[k];DIRTY.clear();if(CACHE['site__config'])SITE=CACHE['site__config'];else SITE=clone(DEF_SITE);setStatus('Modifications annulées');updBar();render();};
 window.addEventListener('beforeunload',e=>{if(DIRTY.size){e.preventDefault();e.returnValue='';}});
}

/* ====================== ROUTAGE ====================== */
const LEGACY={cours:'cours',memo:'memo',qcm:'qcm',exos:'exos',tp:'tp',pieges:'pieges',ds:'ds',term:'term'};
function parseHash(){
 const h=(location.hash||'').slice(1);
 if(!h||h==='accueil')return {s:'accueil',t:'cours'};
 if(h==='pronote')return {s:'pronote',t:'cours'};
 if(LEGACY[h])return {s:'reseaux',t:h};
 const m=h.match(/^([a-z0-9]+)(?:-([a-z]+))?(?:-(\d+))?$/);if(!m||!subj(m[1]))return {s:'accueil',t:'cours'};
 return {s:m[1],t:m[2]||'cours',c:m[3]!==undefined?+m[3]:undefined};
}
async function go(s,t){
 if(DIRTY.size&&editMode)await saveAll();
 route={s,t:t||'cours'};const h=s==='accueil'?'accueil':s+(route.t!=='cours'?'-'+route.t:'');
 try{history.replaceState(null,'','#'+h);}catch(e){location.hash=h;}
 render();window.scrollTo({top:0});requestAnimationFrame(()=>window.scrollTo({top:0}));
}
window.addEventListener('hashchange',()=>{const r=parseHash();if(r.s!==route.s||r.t!==route.t){route=r;render();}});
document.addEventListener('click',e=>{const a=e.target.closest('[data-go]');if(!a)return;e.preventDefault();const [s,t]=a.dataset.go.split('|');go(s,t);});
document.addEventListener('click',e=>{const b=e.target.closest('[data-run]');if(!b||b.closest('[contenteditable]'))return;sendToTerm(b.dataset.run);});
function sendToTerm(cmd){const s=SITE.subjects.find(x=>x.term)||{id:'reseaux'};go(s.id,'term').then(()=>{const i=$('#cmd');i.value=cmd;setTimeout(()=>{i.focus();i.setSelectionRange(cmd.length,cmd.length);},80);});}
function tryBtn(cmd){return cmd?`<button class="try" data-run="${esc(cmd)}">▶ Essayer dans le terminal</button>`:'';}

/* ====================== RENDU ====================== */
const main=()=>$('#main');
function render(){
 const termsec=$('#termsec');document.body.appendChild(termsec);termsec.hidden=true;
 if(route.s==='pronote'){renderPronotePage();}
 else if(route.s==='accueil'||!subj(route.s)){renderHome();}
 else {renderSubject();if(!PN&&!editMode)loadPN().then(()=>{if(PN&&route.t==='cours'&&subj(route.s)&&Object.keys(rvMarks(route.s)).length)renderSubject();});}
 updBar();
}
function iconSvg(i){return `<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${ICONS[i]||ICONS.star}</svg>`;}
function countOf(id){let n=0;for(const [sec] of SECS){if(sec==='term'||sec==='memo'||sec==='sandbox'||sec==='vm'||sec==='docs')continue;const v=get(id,sec);n+=sec==='ds'?(v.blanc.length+(v.real?1:0)):v.length;}return n;}

/* ---------- applications ---------- */
const APPS=[{id:'pronote',n:'Pronote',r:'Devoirs, emploi du temps et cahier de texte',i:'cal',c:'teal'},{id:'linux',n:'Linux',r:'Vraie VM Linux dans le navigateur',href:'apps/linux/',c:'teal'}];
function appCard(a){return `<a class="mcard" ${a.href?`href="${a.href}"`:`href="#${a.id}" data-go="${a.id}"`} style="--c:${COLORS[a.c]||COLORS.teal}" data-s="${esc((a.n+' '+a.r).toLowerCase())}">
  <span class="ico"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${a.href?'<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m6 9 3 3-3 3M12 15h5"/>':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>'}</svg></span><span style="flex:1"><h3>${esc(a.n)}</h3><p class="prof">${esc(a.r)}</p><span class="mtag ok">Ouvrir</span></span></a>`;}
function renderPronotePage(){
 document.title='Pronote — '+SITE.titre;
 main().innerHTML=`<header class="phead"><a class="back" href="#accueil" data-go="accueil">← ${esc(SITE.titre)}</a></header><section class="pnote" id="pnote"></section>`;
 renderPronote();loadPN().then(()=>{if(route.s==='pronote')renderPronote();});
}
/* ---------- accueil ---------- */
function renderHome(){
 document.title=SITE.titre+' — BTS CIEL 1';
 if(editMode)return renderHomeEdit();
 const card=m=>{const n=countOf(m.id);return `<a class="mcard" href="#${m.id}" data-go="${m.id}" style="--c:${COLORS[m.c]||COLORS.teal}" data-s="${esc((m.n+' '+m.r+' '+m.p).toLowerCase())}">
  <span class="ico">${iconSvg(m.i)}</span><span style="flex:1"><h3>${esc(m.n)}</h3><p class="prof">${m.p?esc(m.p)+' · ':''}${esc(m.r)||'&nbsp;'}</p>
  <span class="mtag ${n?'ok':''}">${n?'Ouvrir · '+n+' éléments':'Bientôt'}</span></span></a>`;};
 const grp=g=>SITE.subjects.filter(s=>(s.g||'pro')===g);
 main().innerHTML=`<header class="hero"><p class="eyebrow">${esc(SITE.eyebrow)}</p><h1>${esc(SITE.titre)}</h1><p class="lead">${esc(SITE.lead)}</p>
 <div class="bars"></div>
 <label class="msearch"><span class="vh">Rechercher une matière</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="hq" type="search" placeholder="Rechercher une matière, un prof…" autocomplete="off"></label></header>
 <section class="mgroup"><h2>Enseignements professionnels</h2><p class="sub2">Option Informatique et réseaux · cybersécurité</p><div class="mgrid">${grp('pro').map(card).join('')}</div></section>
 <section class="mgroup"><h2>Enseignements généraux</h2><p class="sub2">Communs à toutes les options du BTS CIEL</p><div class="mgrid">${grp('gen').map(card).join('')}</div></section>
 <section class="mgroup"><h2>Applications</h2><p class="sub2">Outils, jeux et émulateurs</p><div class="mgrid">${APPS.map(appCard).join('')}</div></section>
 <p class="empty" id="hempty" hidden>Aucune matière ne correspond.</p>`;
 $('#hq').addEventListener('input',e=>{const v=e.target.value.trim().toLowerCase();let n=0;$$('.mcard').forEach(c=>{const ok=!v||c.dataset.s.includes(v);c.style.display=ok?'':'none';n+=ok;});$$('.mgroup').forEach(g=>g.style.display=[...g.querySelectorAll('.mcard')].some(c=>c.style.display!=='none')?'':'none');$('#hempty').hidden=!!n;});
}
function renderHomeEdit(){
 const site=draftSite();
 const opt=(obj,cur)=>Object.keys(obj).map(k=>`<option ${k===cur?'selected':''}>${k}</option>`).join('');
 main().innerHTML=`<header class="hero"><span class="chip">MODE ÉDITION · MENU</span>
 <div class="ed"><label>Petit titre<input data-f="eyebrow" value="${esc(site.eyebrow)}"></label><label>Titre du site<input data-f="titre" value="${esc(site.titre)}"></label><label>Phrase d'accueil<textarea data-f="lead" rows="2">${esc(site.lead)}</textarea></label></div></header>
 <h2>Matières</h2><p class="sub2">Clique sur « Ouvrir » pour modifier le contenu d'une matière (cours, QCM, exercices, TP, DS).</p>
 <div id="subjlist">${site.subjects.map((m,i)=>`<div class="ecard" data-i="${i}">
  <div class="erow"><span class="ico" style="--c:${COLORS[m.c]||COLORS.teal}">${iconSvg(m.i)}</span><b style="flex:1">${esc(m.n)||'Nouvelle matière'}</b>
  <button class="mini" data-act="up">↑</button><button class="mini" data-act="down">↓</button><button class="mini" data-go="${m.id}">Ouvrir ›</button><button class="mini danger" data-act="del">Supprimer</button></div>
  <div class="ed grid2"><label>Nom<input data-k="n" value="${esc(m.n)}"></label><label>Professeur<input data-k="p" value="${esc(m.p)}"></label>
  <label class="span2">Description<input data-k="r" value="${esc(m.r)}"></label>
  <label>Icône<select data-k="i">${opt(ICONS,m.i)}</select></label><label>Couleur<select data-k="c">${opt(COLORS,m.c)}</select></label>
  <label>Groupe<select data-k="g"><option value="pro" ${m.g!=='gen'?'selected':''}>Professionnel</option><option value="gen" ${m.g==='gen'?'selected':''}>Général</option></select></label>
  <label class="chk"><input type="checkbox" data-k="term" ${m.term?'checked':''}> Onglet terminal Linux</label><label class="chk"><input type="checkbox" data-k="memo" ${m.memo?'checked':''}> Onglet mémo</label></div></div>`).join('')}</div>
 <button class="btn" id="addsubj">+ Ajouter une matière</button>`;
 main().querySelectorAll('[data-f]').forEach(el=>el.addEventListener('input',()=>{site[el.dataset.f]=el.value;touch('site','config');}));
 $('#subjlist').addEventListener('input',e=>{const el=e.target.closest('[data-k]');if(!el)return;const i=+el.closest('.ecard').dataset.i;site.subjects[i][el.dataset.k]=el.type==='checkbox'?el.checked:el.value;touch('site','config');});
 $('#subjlist').addEventListener('change',e=>{if(e.target.matches('select,[type=checkbox]'))renderHomeEdit();});
 $('#subjlist').addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b)return;const i=+b.closest('.ecard').dataset.i;const L=site.subjects;
  if(b.dataset.act==='up'&&i>0)[L[i-1],L[i]]=[L[i],L[i-1]];if(b.dataset.act==='down'&&i<L.length-1)[L[i+1],L[i]]=[L[i],L[i+1]];
  if(b.dataset.act==='del'){if(b.dataset.armed!=='1'){b.dataset.armed='1';b.textContent='Confirmer ?';return;}L.splice(i,1);}
  touch('site','config');renderHomeEdit();});
 $('#addsubj').onclick=()=>{let id='m'+Date.now().toString(36);site.subjects.push({id,n:'Nouvelle matière',r:'',p:'',i:'star',c:'teal',g:'pro'});touch('site','config');renderHomeEdit();};
}
function draftSite(){if(DRAFT['site__config']===undefined)DRAFT['site__config']=clone(SITE);SITE=DRAFT['site__config'];return SITE;}

/* ---------- page matière ---------- */
function tabsOf(m){return SECS.filter(([s])=>{if(s==='term'||s==='vm')return !!m.term;if(s==='docs')return get(m.id,'docs').length>0;if(s==='sandbox')return m.id==='web'||!!m.sandbox;if(s==='memo')return (!!m.memo||!!(DEFAULTS[m.id]&&DEFAULTS[m.id].memo))&&(editMode||get(m.id,s).length);if(editMode)return true;const v=get(m.id,s);return s==='ds'?(v.real||v.blanc.length):v.length;});}
function renderSubject(){
 const m=subj(route.s);SECS.forEach(([s])=>{if(s!=='term')watch(m.id+'__'+s);});
 const tabs=tabsOf(m);if(!tabs.some(([s])=>s===route.t))route.t=tabs[0]?tabs[0][0]:'cours';
 document.title=m.n+' — '+SITE.titre;
 const stats=[];const c=get(m.id,'cours').length,q=get(m.id,'qcm').length,ex=get(m.id,'exos').length,tp=get(m.id,'tp').reduce((s,t)=>s+(t.items||[]).length,0),pg=get(m.id,'pieges').length;
 if(c)stats.push(`<span><b>${c}</b> chapitres</span>`);if(q)stats.push(`<span><b>${q}</b> questions de QCM</span>`);if(ex)stats.push(`<span><b>${ex}</b> exercices</span>`);if(tp)stats.push(`<span><b>${tp}</b> questions de TP corrigées</span>`);if(pg)stats.push(`<span><b>${pg}</b> questions pièges</span>`);if(m.term)stats.push(`<span><b>${SH.cmds().length}</b> commandes dans le terminal</span>`);
 main().innerHTML=`<header class="phead"><a class="back" href="#accueil" data-go="accueil">← ${esc(SITE.titre)}</a>
 <h1>${esc(m.n)}</h1><p class="sub">${m.p?esc(m.p)+' · ':''}${esc(m.r)}</p>
 <div class="bars"></div>
 <p class="stats">${stats.join('')||'<span>Pas encore de contenu.</span>'}</p></header>
 ${tabs.length?`<nav class="tabs" role="tablist">${tabs.map(([s,l])=>`<button role="tab" aria-selected="${s===route.t}" data-go="${m.id}|${s}">${l}</button>`).join('')}</nav>`:''}
 <section id="sec"></section>`;
 const sec=$('#sec');
 if(!tabs.length){sec.innerHTML=`<div class="card"><p>Cette matière n'a pas encore de contenu.</p></div>`;return;}
 if(route.t==='sandbox'){VIEW.sandbox(m,sec);return;}
 if(route.t==='docs'){VIEW.docs(m,sec);return;}
 if(route.t==='vm'){sec.innerHTML=`<p class="sub2">Une vraie machine Linux (Alpine, noyau 6.12) qui démarre dans ton navigateur : les commandes, les droits et les messages d'erreur sont les vrais, et <code>gcc</code> / <code>g++</code> sont installés. Connecté en <code>user</code> ; <code>su -</code> pour passer root (mot de passe <code>root</code>). Rien n'est enregistré quand tu quittes. <a href="apps/linux/" target="_blank" rel="noopener">Ouvrir en plein écran ↗</a></p><iframe class="vmframe" src="apps/linux/?embed" title="Linux" allow="clipboard-read; clipboard-write"></iframe>`;return;}
 const fn=(editMode?EDIT:VIEW)[route.t];
 if(route.t==='term'){sec.appendChild($('#termsec'));$('#termsec').hidden=false;setTimeout(()=>{$('#cmd').focus({preventScroll:true});scrollBottom();},60);return;}
 fn(m,sec);
 if(editMode)sec.insertAdjacentHTML('beforeend',`<div class="resetbox">${FROMDB[m.id+'__'+route.t]?`<button class="mini danger" id="resetsec">Revenir au contenu d'origine pour cet onglet</button>`:'<span>Contenu d\'origine (jamais modifié).</span>'}</div>`);
 const rb=$('#resetsec');if(rb)rb.onclick=async()=>{if(rb.dataset.armed!=='1'){rb.dataset.armed='1';rb.textContent='Confirmer : tes modifications de cet onglet seront perdues';return;}await resetKey(m.id+'__'+route.t);setStatus('Onglet remis à l\'origine');render();};
}

/* ====================== VUES (lecture) ====================== */
const VIEW={};
VIEW.cours=(m,sec)=>{
 const ch=get(m.id,'cours');const MK=(typeof rvMarks==='function'&&!editMode)?rvMarks(m.id):{};const mk=i=>MK[i]?`<span class="rvtag">À réviser · ${esc(rvWhen(MK[i].date).toLowerCase())}</span>`:'';let lastA=null;const ax=c=>(c.a||'').trim();
 const toc=ch.map((c,i)=>{let h='';if(ax(c)!==lastA){lastA=ax(c);if(lastA)h=`<p class="toc-axe">${esc(lastA)}</p>`;}return h+`<a href="#" data-ch="${i}" class="${MK[i]?'rvon':''}">${i+1}. ${esc(c.t)}</a>`;}).join('');lastA=null;
 const body=ch.map((c,i)=>{let h='';if(ax(c)!==lastA){lastA=ax(c);if(lastA)h=`<h2 class="axe">${esc(lastA)}</h2>`;}return h+`<details class="acc" id="ch${i}" ${(route.c===undefined?i===0:i===route.c)?'open':''}><summary><span class="n ${MK[i]?'rvn1':''}">${i+1}</span>${esc(c.t)}${mk(i)}</summary><div class="body">${clean(c.h)}</div></details>`;}).join('');
 sec.innerHTML=`<div class="tools"><input id="csearch" type="search" placeholder="Chercher dans le cours…" autocomplete="off"><button class="btn ghost" id="openall">Tout ouvrir</button></div>
 <div class="toc">${toc}</div><div id="chs">${body}</div>`;
 const chapters=$$('#chs .acc');
 sec.querySelector('.toc').addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;e.preventDefault();const d=$('#ch'+a.dataset.ch);d.open=true;d.scrollIntoView({behavior:'smooth',block:'start'});});
 let all=false;$('#openall').onclick=()=>{all=!all;chapters.forEach(d=>d.open=all);$('#openall').textContent=all?'Tout fermer':'Tout ouvrir';};
 if(route.c!==undefined){const d=$('#ch'+route.c);if(d)setTimeout(()=>d.scrollIntoView({block:'start'}),60);}
 $('#csearch').addEventListener('input',e=>{const v=e.target.value.trim().toLowerCase();chapters.forEach(d=>{const ok=!v||d.textContent.toLowerCase().includes(v);d.style.display=ok?'':'none';if(v&&ok)d.open=true;});});
};
VIEW.memo=(m,sec)=>{
 const memo=get(m.id,'memo');
 sec.innerHTML=`${m.term?'<p class="sub">Clique sur un exemple pour l\'envoyer dans le terminal.</p>':''}<div class="tools"><input id="msearch" type="search" placeholder="Filtrer…" autocomplete="off"></div>${m.id==='physique'?`<div class="card"><h3 style="margin-top:0">Calcul du déphasage</h3><p class="sub">Entre Δt (décalage entre deux points identiques des deux courbes) et T (période), dans la <b>même unité</b> : carreaux, ms ou µs.</p><div class="tools"><label>Δt <input id="dpdt" type="number" step="any" min="0" style="width:7em"></label> <label>T <input id="dpT" type="number" step="any" min="0" style="width:7em"></label> <label>Y2 est <select id="dpsg"><option value="-1">en retard (à droite)</option><option value="1">en avance (à gauche)</option></select></label></div><p id="dpres" style="font-weight:600">φ = Δt / T × 360</p></div>`:''}<div id="memo"></div>`;
 if(m.id==='physique'){const dp=()=>{const dt=parseFloat($('#dpdt').value),T=parseFloat($('#dpT').value),sg=+$('#dpsg').value,o=$('#dpres');if(!(dt>=0)||!(T>0)){o.textContent='φ = Δt / T × 360';return;}const d=dt/T*360,r=d*Math.PI/180,fx=x=>x.toLocaleString('fr-FR',{maximumFractionDigits:2});o.textContent=`φ = ${fx(dt)} / ${fx(T)} × 360 = ${fx(d)}° = ${fx(r)} rad → Y2 ${sg<0?'en retard':'en avance'} de ${fx(d)}° (φ = ${sg<0?'−':'+'}${fx(d)}° par rapport à Y1)`+(d>180?' — plus de 180° : vérifie Δt et T':'');};['dpdt','dpT','dpsg'].forEach(i=>$('#'+i).addEventListener('input',dp));}
 const draw=f=>{f=(f||'').toLowerCase();$('#memo').innerHTML=memo.map(([cat,rows])=>{const r=rows.filter(x=>!f||(cat+' '+x.join(' ')).toLowerCase().includes(f));if(!r.length)return '';
  return `<div class="card"><h3 style="margin-top:0">${esc(cat)}</h3><div class="scroll"><table class="memo"><tr><th>${m.term?'Commande':'Élément'}</th><th>Rôle et options</th><th>Exemple</th></tr>${r.map(x=>`<tr><td><code>${esc(x[0])}</code></td><td>${esc(x[1])}</td><td>${x[2]?`<code ${m.term?`data-run="${esc(x[2])}" style="cursor:pointer"`:''}>${esc(x[2])}</code>`:''}</td></tr>`).join('')}</table></div></div>`;}).join('')||'<p>Rien ne correspond.</p>';};
 draw();$('#msearch').addEventListener('input',e=>draw(e.target.value));
};
const QST={};
VIEW.qcm=(m,sec)=>{
 const bank=get(m.id,'qcm');const cats=[...new Set(bank.map(q=>q.c).filter(Boolean))];
 sec.innerHTML=`<p class="sub">Questions tirées au hasard, réponses mélangées : chaque tirage est différent.</p>
 <div class="tools"><select id="qcat" aria-label="Chapitre"><option value="">Tous les chapitres (${bank.length})</option>${cats.map(c=>`<option>${esc(c)}</option>`).join('')}</select>
 <select id="qnb" aria-label="Nombre"><option>10</option><option selected>20</option><option>30</option><option value="9999">Toutes</option></select><button class="btn" id="qnew">Nouveau tirage</button></div>
 <div id="qcm"></div><div class="score" id="scorebox" title="Score"><span class="sc-mini"><b id="smini">0</b><i>/<span id="tmini">0</span></i></span><span class="sc-full"><span>Score : <span id="score">0</span>/<span id="qtot">0</span> · répondu <span id="qdone">0</span></span><button id="redo">Nouveau tirage</button><button id="qfail" hidden>Refaire mes erreurs</button><button class="sc-x" aria-label="Réduire">×</button></span></div>`;
 let cur=[],score=0,done=0,wrong=[],ans={};const save=()=>{QST[m.id]={cur,score,done,wrong,ans,cat:$('#qcat').value,nb:$('#qnb').value};};
 const upd=()=>{$('#smini').textContent=score;$('#tmini').textContent=cur.length;const sb=$('#scorebox');sb.style.setProperty('--pct',(cur.length?done/cur.length*100:0)+'%');$('#score').textContent=score;$('#qdone').textContent=done;$('#qfail').hidden=!wrong.length||done<cur.length;};
 const fmtQ=t=>esc(t).replace(/&lt;(\/?)(b|code|i)&gt;/g,'<$1$2>');
 const newQuiz=(list,keep)=>{if(keep){cur=keep;}else{if(!list){const c=$('#qcat').value;list=shuffle(bank.filter(q=>!c||q.c===c)).slice(0,+$('#qnb').value);}
  cur=list.map(q=>({q,order:shuffle(q.o.map((_,i)=>i))}));score=0;done=0;wrong=[];ans={};}
  $('#qcm').innerHTML=cur.map((it,i)=>`<div class="q"><div class="qn">Q${i+1}<span>${esc(it.q.c||'')}</span></div><p class="qt">${fmtQ(it.q.q)}</p>${it.order.map((j,k)=>`<button class="opt" data-i="${i}" data-j="${j}">${String.fromCharCode(97+k)}) ${esc(it.q.o[j])}</button>`).join('')}<p class="exp" id="e${i}">${esc(it.q.e||'')}</p></div>`).join('')||'<p>Aucune question.</p>';
  $('#qtot').textContent=cur.length;upd();save();};
 $('#qcm').addEventListener('click',e=>{const b=e.target.closest('.opt');if(!b||b.disabled)return;const i=+b.dataset.i,j=+b.dataset.j;
  $$(`#qcm .opt[data-i="${i}"]`).forEach(o=>{o.disabled=true;if(+o.dataset.j===0)o.classList.add('good');});
  if(j!==0){b.classList.add('bad');wrong.push(cur[i].q);}else score++;$('#e'+i).classList.add('on');done++;ans[i]=j;upd();save();});
 $('#scorebox').onclick=e=>{const sb=$('#scorebox');if(e.target.closest('.sc-x')){sb.classList.remove('open');e.stopPropagation();return;}if(!e.target.closest('button'))sb.classList.add('open');};$('#qnew').onclick=()=>newQuiz();$('#redo').onclick=()=>{newQuiz();$('#qcm').scrollIntoView({behavior:'smooth'});};
 $('#qfail').onclick=()=>{newQuiz(shuffle(wrong));$('#qcm').scrollIntoView({behavior:'smooth'});};
 $('#qcat').onchange=()=>newQuiz();$('#qnb').onchange=()=>newQuiz();
 const st=QST[m.id];
 if(st&&st.cur.length){$('#qcat').value=st.cat;$('#qnb').value=st.nb;newQuiz(null,st.cur);score=st.score;done=st.done;wrong=st.wrong;ans=st.ans;
  for(const i in ans){const j=ans[i];$$(`#qcm .opt[data-i="${i}"]`).forEach(o=>{o.disabled=true;if(+o.dataset.j===0)o.classList.add('good');if(+o.dataset.j===j&&j!==0)o.classList.add('bad');});$('#e'+i).classList.add('on');}
  upd();save();}
 else newQuiz();
};
VIEW.exos=(m,sec)=>{
 const ex=get(m.id,'exos');const cats=[...new Set(ex.map(x=>x.c).filter(Boolean))];
 sec.innerHTML=`<div class="tools"><select id="ecat"><option value="">Tous (${ex.length} exercices)</option>${cats.map(c=>`<option>${esc(c)}</option>`).join('')}</select></div><div id="exos"></div>`;
 const draw=()=>{const c=$('#ecat').value;$('#exos').innerHTML=ex.map((x,i)=>({x,i})).filter(o=>!c||o.x.c===c).map(({x,i})=>`<div class="card"><div class="qn">Exercice ${i+1}${x.c?' · <span>'+esc(x.c)+'</span>':''}</div><h3 style="margin:0 0 8px">${esc(x.t)}</h3><div>${clean(x.q)}</div><details class="qa work" style="margin-top:10px"><summary>✎ Zone de travail</summary><textarea class="wz" data-k="${esc(m.id)}-${i}" placeholder="Écris ta réponse ici… (enregistré sur cet appareil)">${esc(store.get('lx-work-'+m.id+'-'+i)||'')}</textarea></details><details class="qa" style="margin-top:10px"><summary>Voir la correction</summary><div class="sol">${clean(x.a)}${m.term?tryBtn(x.r):''}</div></details></div>`).join('');};
 $('#ecat').onchange=draw;draw();
 const grow=t=>{t.style.height='auto';t.style.height=Math.max(140,t.scrollHeight)+'px';};
 $('#exos').addEventListener('toggle',e=>{const t=e.target.querySelector&&e.target.querySelector('.wz');if(t&&e.target.open){grow(t);t.focus();}},true);
 $('#exos').addEventListener('input',e=>{const t=e.target.closest('.wz');if(!t)return;store.set('lx-work-'+t.dataset.k,t.value);grow(t);});
};
let tpCur=store.get('lx-tp')||'';
VIEW.tp=(m,sec)=>{
 const tps=get(m.id,'tp');if(!tps.some(t=>t.id===tpCur)&&tpCur!=='all')tpCur=(tps[0]||{}).id||'all';
 const shot=(n,c)=>`<figure class="crfig"><img loading="lazy" src="img/${esc(n)}.jpg" alt="${esc(c)}"><figcaption>${esc(c)}</figcaption></figure>`;
 const fixp=p=>p.replace(/etudiant@deb(ian)?(13)?(?=:)/,'user@debian13-lycee').replace('/home/etudiant','/home/user');
 const term=o=>{const p=fixp(o.p);const m2=p.match(/^(.*?):(.*?)([$#])$/)||[p,p,'',''];const ps=`<span class="xu">${esc(m2[1])}</span>:<span class="xp">${esc(m2[2])}</span>${m2[3]}`;
  const lsc=l=>{const m3=l.match(/^([-dl])([-rwxsStT]{9})(\S*\s+\d+\s+\S+\s+\S+\s+\d+\s+.+?\d{1,2}:?\d{2}\s)(.+)$/);if(!m3)return esc(l);const cls=m3[1]==='d'?'xd':/x/.test(m3[2])?'xx':'';return esc(m3[1]+m3[2]+m3[3])+(cls?`<span class="${cls}">${esc(m3[4])}</span>`:esc(m3[4]));};
  const out=(o.o||'').replace(/etudiant@deb13/g,'user@debian13-lycee').replace(/\/home\/etudiant/g,'/home/user').split('\n').map(lsc).join('\n');
  return `<div class="xw crterm"><div class="xt"><span class="xi"></span><span class="xtt">Terminal - ${esc(m2[1])}: ${esc(m2[2])}</span><span class="xb"><i>⌃</i><i>–</i><i>▢</i><i>✕</i></span></div><div class="xm"><span>Fichier</span><span>Édition</span><span>Affichage</span><span>Terminal</span><span>Onglets</span><span>Aide</span></div><pre>${esc(o.c).split('\n').map((l,i)=>(i?'&gt; ':ps+' ')+l).join('\n')}${out?'\n'+out:''}\n${ps} </pre></div>`;};
 sec.innerHTML=`<div class="tpnav">${tps.map(t=>`<button data-tp="${esc(t.id)}" class="${t.id===tpCur?'on':''}">${esc(t.nav||(t.t||'').split(' — ')[0])}</button>`).join('')}<button data-tp="all" class="${tpCur==='all'?'on':''}">Tous</button></div>
 ${tps.filter(t=>tpCur==='all'||t.id===tpCur).map(t=>{if(t.h)return `<article class="cr"><header class="crhead"><p class="crkick">${esc(t.nav&&/ /.test(t.nav)?'TP de M. '+t.nav.split(' ')[0]:'Travaux pratiques')} · ${esc(m.n)}</p><h2>${esc(t.t)}</h2></header><div class="crbody">${clean(t.h)}</div></article>`;const sh=(window.TP_SHOTS||{})[t.id]||[];return `<article class="cr">
  <header class="crhead"><p class="crkick">Compte rendu · ${esc(m.n)}</p><h2>${esc(t.t)}</h2>${t.d?`<p class="crobj"><b>Objectif :</b> ${esc(t.d)}</p>`:''}<p class="crmeta">${(t.items||[]).length} questions · toutes peuvent tomber au contrôle</p><a class="btn ghost crdl" href="cr/CR_${esc(String(t.id).toUpperCase())}.odt" download>⬇ Télécharger le compte rendu (.odt)</a></header>
  ${sh.length?`<div class="crgal">${sh.map(([n,c])=>shot(n,c)).join('')}</div>`:''}
  ${(t.items||[]).map(([q,a,r],k)=>{const o=(window.TP_OUT||{})[t.id+':'+k];const qs=(window.TP_QSHOT||{})[t.id+':'+k];const cap=qs&&(sh.find(x=>x[0]===qs)||[])[1];
   return `<section class="crq"><div class="crn">${k+1}</div><div class="crc"><p class="crs">${esc(q)}</p><div class="cra">${clean(a)}</div>${o?term(o):''}${qs?shot(qs,cap||''):''}${m.term&&r?tryBtn(r):''}</div></section>`;}).join('')}
 </article>`;}).join('')}`;
 sec.querySelector('.tpnav').addEventListener('click',e=>{const b=e.target.closest('[data-tp]');if(!b)return;tpCur=b.dataset.tp;store.set('lx-tp',tpCur);VIEW.tp(m,sec);});
};
VIEW.pieges=(m,sec)=>{sec.innerHTML=get(m.id,'pieges').map((p,i)=>`<details class="qa"><summary><span class="tag">${i+1}</span>${esc(p.q)}</summary><div class="sol">${clean(p.a)}</div></details>`).join('');};
VIEW.ds=(m,sec)=>{const d=get(m.id,'ds');
 sec.innerHTML=(d.real?`<h3>Correction du DS</h3><div class="card">${clean(d.real)}</div>`:`<div class="note warn">La correction du DS du prof n'a pas encore été ajoutée.</div>`)+
 (d.blanc.length?`<h3>DS blanc d'entraînement</h3>`+d.blanc.map(ex=>`<div class="card"><h3 style="margin-top:0">${esc(ex.p)}</h3>${(ex.q||[]).map(([q,pts,a],k)=>`<details class="qa"><summary>${pts?`<span class="tag">${esc(pts)} pt</span>`:''}<span>${k+1}. ${clean(q)}</span></summary><div class="sol">${clean(a)}</div></details>`).join('')}</div>`).join(''):'');};

/* ====================== ÉDITEURS ====================== */
const EDIT={};
function rich(html,attrs){return `<div class="rtool"><button type="button" data-cmd="bold"><b>G</b></button><button type="button" data-cmd="italic"><i>I</i></button><button type="button" data-cmd="h3">Titre</button><button type="button" data-cmd="ul">• Liste</button><button type="button" data-cmd="code">code</button><button type="button" data-cmd="pre">Bloc commande</button><button type="button" data-cmd="note">Encadré</button><button type="button" data-cmd="plain">Effacer format</button></div><div class="rich" contenteditable="true" ${attrs}>${clean(html)}</div>`;}
document.addEventListener('mousedown',e=>{const b=e.target.closest('.rtool button');if(!b)return;e.preventDefault();const box=b.parentElement.nextElementSibling;box.focus();const c=b.dataset.cmd;const sel=window.getSelection();
 const wrapSel=(tag,cls)=>{const t=sel.toString()||'texte';const html=tag==='pre'?`<pre class="cmd">${esc(t)}</pre><p></p>`:tag==='note'?`<p class="note">${esc(t)}</p>`:`<${tag}>${esc(t)}</${tag}>`;document.execCommand('insertHTML',false,html);};
 if(c==='bold'||c==='italic')document.execCommand(c);else if(c==='h3')document.execCommand('formatBlock',false,'h3');else if(c==='ul')document.execCommand('insertUnorderedList');
 else if(c==='code')wrapSel('code');else if(c==='pre')wrapSel('pre');else if(c==='note')wrapSel('note');else if(c==='plain'){document.execCommand('removeFormat');document.execCommand('formatBlock',false,'p');}
 box.dispatchEvent(new Event('input',{bubbles:true}));});
document.addEventListener('paste',e=>{const box=e.target.closest&&e.target.closest('.rich');if(!box)return;e.preventDefault();const h=e.clipboardData.getData('text/html');const t=e.clipboardData.getData('text/plain');document.execCommand('insertHTML',false,h?clean(h):esc(t).replace(/\n/g,'<br>'));});
function listCtl(){return `<span class="lctl"><button class="mini" data-act="up" title="Monter">↑</button><button class="mini" data-act="down" title="Descendre">↓</button><button class="mini danger" data-act="del">Supprimer</button></span>`;}
// gestion générique : container avec [data-i] items, binding sur [data-k]
function bindList(sec,m,secName,arr,rerender,getArr){
 sec.addEventListener('input',e=>{const el=e.target.closest('[data-k]');if(!el)return;const it=el.closest('[data-i]');if(!it)return;const A=getArr?getArr(it):arr;const o=A[+it.dataset.i];const k=el.dataset.k;
  let v=el.classList.contains('rich')?el.innerHTML:el.value;
  if(k==='o-good'){o.o[0]=v;}else if(k==='o-bad'){o.o=[o.o[0]].concat(v.split('\n').map(s=>s.trim()).filter(Boolean));}
  else if(/^\d+$/.test(k)){o[+k]=v;}else o[k]=v;touch(m.id,secName);});
 sec.addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b)return;const it=b.closest('[data-i]');if(!it)return;const A=getArr?getArr(it):arr;const i=+it.dataset.i;
  if(b.dataset.act==='up'&&i>0)[A[i-1],A[i]]=[A[i],A[i-1]];else if(b.dataset.act==='down'&&i<A.length-1)[A[i+1],A[i]]=[A[i],A[i+1]];
  else if(b.dataset.act==='del'){if(b.dataset.armed!=='1'){b.dataset.armed='1';b.textContent='Confirmer ?';return;}A.splice(i,1);}else return;
  e.stopPropagation();touch(m.id,secName);rerender();});
}
function head(t,hint){return `<div class="note">✎ <b>${t}</b> ${hint||''} Pense à <b>Enregistrer</b> (barre en bas) : tes potes verront la nouvelle version.</div>`;}
EDIT.cours=(m,sec)=>{const A=draft(m.id,'cours');const re=()=>EDIT.cours(m,sec2);const sec2=fresh(sec);
 sec2.innerHTML=head('Cours','Modifie les titres et le texte directement (copier-coller depuis Word ou un PDF possible).')+A.map((c,i)=>`<div class="ecard" data-i="${i}"><div class="erow"><span class="n">${i+1}</span><input class="big" data-k="t" value="${esc(c.t)}" placeholder="Titre du chapitre"><input data-k="a" value="${esc(c.a||'')}" placeholder="Axe (ex. Axe 1 — Linux)" style="max-width:220px">${listCtl()}</div>${rich(c.h,'data-k="h"')}</div>`).join('')+`<button class="btn" id="add">+ Ajouter un chapitre</button>`;
 bindList(sec2,m,'cours',A,re);$('#add').onclick=()=>{A.push({t:'Nouveau chapitre',h:'<p>Écris ici…</p>'});touch(m.id,'cours');re();};};
function fresh(sec){const n=sec.cloneNode(false);sec.replaceWith(n);return n;}
EDIT.memo=(m,sec)=>{const A=draft(m.id,'memo');const sec2=fresh(sec);const re=()=>EDIT.memo(m,sec2);
 sec2.innerHTML=head('Mémo','Une ligne par commande, au format : commande | rôle | exemple')+A.map((c,i)=>`<div class="ecard" data-i="${i}"><div class="erow"><input class="big" data-k="0" value="${esc(c[0])}" placeholder="Catégorie">${listCtl()}</div><textarea class="mono" rows="${Math.min(14,c[1].length+2)}" data-memo>${esc(c[1].map(r=>r.join(' | ')).join('\n'))}</textarea></div>`).join('')+`<button class="btn" id="add">+ Ajouter une catégorie</button>`;
 bindList(sec2,m,'memo',A,re);
 sec2.addEventListener('input',e=>{if(!e.target.matches('[data-memo]'))return;const i=+e.target.closest('[data-i]').dataset.i;A[i][1]=e.target.value.split('\n').filter(l=>l.trim()).map(l=>{const p=l.split('|').map(s=>s.trim());return [p[0]||'',p[1]||'',p[2]||''];});touch(m.id,'memo');});
 $('#add').onclick=()=>{A.push(['Nouvelle catégorie',[['commande','rôle','exemple']]]);touch(m.id,'memo');re();};};
EDIT.qcm=(m,sec)=>{const A=draft(m.id,'qcm');const sec2=fresh(sec);let f='';
 const re=()=>{const list=A.map((q,i)=>({q,i})).filter(o=>!f||(o.q.c+' '+o.q.q).toLowerCase().includes(f));
  sec2.querySelector('#qlist').innerHTML=list.map(({q,i})=>`<div class="ecard" data-i="${i}"><div class="erow"><span class="n">${i+1}</span><input data-k="c" value="${esc(q.c)}" placeholder="Chapitre" style="max-width:220px">${listCtl()}</div>
  <div class="ed"><label>Question<textarea data-k="q" rows="2">${esc(q.q)}</textarea></label><label>✔ Bonne réponse<input data-k="o-good" value="${esc(q.o[0]||'')}"></label>
  <label>✘ Mauvaises réponses (une par ligne)<textarea data-k="o-bad" rows="3">${esc(q.o.slice(1).join('\n'))}</textarea></label><label>Explication (affichée après la réponse)<textarea data-k="e" rows="2">${esc(q.e)}</textarea></label></div></div>`).join('');};
 sec2.innerHTML=head('QCM','Les réponses sont mélangées automatiquement à l\'affichage.')+`<div class="tools"><input id="qf" type="search" placeholder="Filtrer les ${A.length} questions…"><button class="btn" id="add">+ Ajouter une question</button></div><div id="qlist"></div>`;
 bindList(sec2,m,'qcm',A,re);re();
 $('#qf').addEventListener('input',e=>{f=e.target.value.toLowerCase();re();});
 $('#add').onclick=()=>{A.unshift({c:'',q:'Nouvelle question ?',o:['Bonne réponse','Mauvaise 1','Mauvaise 2'],e:''});touch(m.id,'qcm');$('#qf').value='';f='';re();};};
EDIT.exos=(m,sec)=>{const A=draft(m.id,'exos');const sec2=fresh(sec);const re=()=>EDIT.exos(m,sec2);
 sec2.innerHTML=head('Exercices')+A.map((x,i)=>`<div class="ecard" data-i="${i}"><div class="erow"><span class="n">${i+1}</span><input class="big" data-k="t" value="${esc(x.t)}" placeholder="Titre">${listCtl()}</div>
 <div class="ed grid2"><label>Chapitre<input data-k="c" value="${esc(x.c)}"></label>${m.term?`<label>Commande à essayer (option)<input class="mono" data-k="r" value="${esc(x.r||'')}"></label>`:''}</div>
 <p class="lab">Énoncé</p>${rich(x.q,'data-k="q"')}<p class="lab">Correction</p>${rich(x.a,'data-k="a"')}</div>`).join('')+`<button class="btn" id="add">+ Ajouter un exercice</button>`;
 bindList(sec2,m,'exos',A,re);$('#add').onclick=()=>{A.push({c:'',t:'Nouvel exercice',q:'<p>Énoncé…</p>',a:'<p>Correction…</p>'});touch(m.id,'exos');re();};};
EDIT.tp=(m,sec)=>{const A=draft(m.id,'tp');const sec2=fresh(sec);const re=()=>EDIT.tp(m,sec2);
 sec2.innerHTML=head('TP corrigés','Chaque TP contient ses questions avec la correction.')+A.map((t,ti)=>`<details class="ecard tpe" data-ti="${ti}" ${t._open?'open':''}><summary class="erow"><b style="flex:1">${esc(t.t)}</b><span class="tag">${(t.items||[]).length} q.</span></summary>
 <div class="tpitem" data-i="${ti}" data-lvl="tp"><div class="erow">${listCtl()}</div><div class="ed grid2"><label class="span2">Titre du TP<input data-k="t" value="${esc(t.t)}"></label><label class="span2">Description<input data-k="d" value="${esc(t.d||'')}"></label></div></div>
 ${(t.items||[]).map((q,qi)=>`<div class="ecard sub" data-i="${qi}" data-lvl="q"><div class="erow"><input class="big" data-k="0" value="${esc(q[0])}" placeholder="Question">${listCtl()}</div>${rich(q[1],'data-k="1"')}${m.term?`<label class="lab">Commande à essayer<input class="mono" data-k="2" value="${esc(q[2]||'')}"></label>`:''}</div>`).join('')}
 <button class="btn ghost" data-addq="${ti}">+ Ajouter une question à ce TP</button></details>`).join('')+`<button class="btn" id="add">+ Ajouter un TP</button>`;
 const getArr=it=>it.dataset.lvl==='q'?A[+it.closest('[data-ti]').dataset.ti].items:A;
 bindList(sec2,m,'tp',A,()=>{re();},getArr);
 sec2.addEventListener('toggle',e=>{const d=e.target.closest('[data-ti]');if(d)A[+d.dataset.ti]._open=d.open;},true);
 sec2.addEventListener('click',e=>{const b=e.target.closest('[data-addq]');if(!b)return;const t=A[+b.dataset.addq];(t.items=t.items||[]).push(['Nouvelle question','<p>Correction…</p>','']);t._open=true;touch(m.id,'tp');re();});
 $('#add').onclick=()=>{A.push({id:'tp'+Date.now().toString(36),t:'Nouveau TP',d:'',items:[],_open:true});touch(m.id,'tp');re();};};
EDIT.pieges=(m,sec)=>{const A=draft(m.id,'pieges');const sec2=fresh(sec);const re=()=>EDIT.pieges(m,sec2);
 sec2.innerHTML=head('Questions pièges')+A.map((p,i)=>`<div class="ecard" data-i="${i}"><div class="erow"><span class="n">${i+1}</span><input class="big" data-k="q" value="${esc(p.q)}">${listCtl()}</div>${rich(p.a,'data-k="a"')}</div>`).join('')+`<button class="btn" id="add">+ Ajouter une question</button>`;
 bindList(sec2,m,'pieges',A,re);$('#add').onclick=()=>{A.push({q:'Nouvelle question ?',a:'<p>Réponse…</p>'});touch(m.id,'pieges');re();};};
EDIT.ds=(m,sec)=>{const D=draft(m.id,'ds');const sec2=fresh(sec);const re=()=>EDIT.ds(m,sec2);
 sec2.innerHTML=head('DS','Colle ici la correction du DS du prof, et/ou des DS blancs.')+`<div class="ecard"><p class="lab">Correction du DS du prof</p>${rich(D.real,'data-real')}</div>
 <h3>DS blancs</h3>`+D.blanc.map((ex,ei)=>`<div class="ecard" data-ei="${ei}"><div class="erow" data-i="${ei}" data-lvl="ex"><input class="big" data-k="p" value="${esc(ex.p)}">${listCtl()}</div>
 ${(ex.q||[]).map((q,qi)=>`<div class="ecard sub" data-i="${qi}" data-lvl="q"><div class="erow"><input data-k="1" value="${esc(q[1])}" placeholder="pts" style="max-width:70px">${listCtl()}</div><p class="lab">Question</p>${rich(q[0],'data-k="0"')}<p class="lab">Correction</p>${rich(q[2],'data-k="2"')}</div>`).join('')}
 <button class="btn ghost" data-addq="${ei}">+ Ajouter une question</button></div>`).join('')+`<button class="btn" id="add">+ Ajouter un exercice de DS</button>`;
 bindList(sec2,m,'ds',D.blanc,re,it=>it.dataset.lvl==='q'?D.blanc[+it.closest('[data-ei]').dataset.ei].q:D.blanc);
 sec2.addEventListener('input',e=>{if(e.target.matches('[data-real]')){D.real=e.target.innerHTML;touch(m.id,'ds');}});
 sec2.addEventListener('click',e=>{const b=e.target.closest('[data-addq]');if(!b)return;const ex=D.blanc[+b.dataset.addq];(ex.q=ex.q||[]).push(['<p>Question…</p>','1','<p>Correction…</p>']);touch(m.id,'ds');re();});
 $('#add').onclick=()=>{D.blanc.push({p:'Exercice — titre (x pts)',q:[]});touch(m.id,'ds');re();};};
