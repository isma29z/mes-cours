/* ====================== DÉMARRAGE ====================== */
loadLocal();
initAdmin();
route=parseHash();
render();
(async()=>{
 const lk=document.getElementById('ghlogin');if(lk){lk.hidden=!ghMode;lk.onclick=e=>{e.preventDefault();const box=document.getElementById('ghbox');box.hidden=!box.hidden;};}
 const gf=document.getElementById('ghform');if(gf)gf.onsubmit=async e=>{e.preventDefault();const m=document.getElementById('ghmsg');m.textContent='Vérification…';const ok=await ghLogin(document.getElementById('ghtok').value).catch(()=>false);m.textContent=ok?'Connecté : le bouton « Modifier le site » est en bas.':'Jeton refusé (il doit avoir le droit Contents : Read and write sur mes-cours).';if(ok)document.getElementById('ghbox').hidden=true;};
 if(ghMode){await ghLoad();if(ghToken){ghLogin(ghToken).catch(()=>{});}return;}
 try{
  const c=window.claude;
  if(!c||!c.use){if(store.get(DEVKEY)==='1'){isAdmin=true;updBar();}return;}
  const [d,u]=await Promise.all([c.use('db'),c.use('user')]);
  db=d;user=u;
  if(u){try{isAdmin=!!(await u.isOwner());}catch(e){isAdmin=false;}}
  if(db){
   SUBS['site__config']=db.doc(docPath('site__config')).onSnapshot(async snap=>{if(snap.metadata.hasPendingWrites)return;await loadDoc('site__config',snap);if(DRAFT['site__config']===undefined){SITE=CACHE['site__config']||clone(DEF_SITE);render();}},()=>{});
   if(route.s!=='accueil')SECS.forEach(([s])=>watch(route.s+'__'+s));
   SITE.subjects.forEach(m=>['cours','qcm','exos','tp','pieges','ds'].forEach(s=>watch(m.id+'__'+s)));
  }
  updBar();
 }catch(e){}
})();
}
