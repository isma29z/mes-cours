/* ======================== TERMINAL ======================== */
const screen=$('#screen'),input=$('#cmd'),ps=$('#ps');
let saved=null;try{const s=store.get('lx-sim2');if(s)saved=JSON.parse(s);}catch(e){saved=null;}
try{SH.init(saved);}catch(e){SH.init();}
let mode='cmd',pend=null,hist=[],hpos=0,lastNL=true,lastTab='';
try{hist=JSON.parse(store.get('lx-hist')||'[]');}catch(e){hist=[];}hpos=hist.length;
function save(){try{store.set('lx-sim2',JSON.stringify(SH.state()));store.set('lx-hist',JSON.stringify(hist.slice(-300)));}catch(e){}}
function scrollBottom(){screen.scrollTop=screen.scrollHeight;}
function out(text,cls){if(text==='')return;const sp=document.createElement('span');if(cls)sp.className=cls;sp.textContent=text;screen.appendChild(sp);lastNL=text.endsWith('\n');}
function promptParts(){const p=SH.prompt();return p;}
function renderPrompt(){
 const p=promptParts();
 ps.innerHTML='';
 if(mode==='cmd'){const a=document.createElement('span');a.className=p.root?'proot':'pr';a.textContent=p.user+'@'+p.host;a.style.color=p.root?'#f08b82':'var(--term-green)';a.style.fontWeight='600';
  const b=document.createElement('span');b.textContent=':';const c=document.createElement('span');c.textContent=p.path;c.style.color='var(--term-blue)';c.style.fontWeight='600';
  const d=document.createElement('span');d.textContent=p.sym;ps.append(a,b,c,d);
  $('#ttitle').textContent=`Terminal - ${p.user}@${p.host}: ${p.path}`;}
 else if(mode==='heredoc'||mode==='cont')ps.textContent='>';
 else ps.textContent='';
 input.type=(mode==='ask'&&pend&&pend.secret)?'password':'text';
}
function echoPrompt(line){
 if(!lastNL)out('\n');
 const p=promptParts();
 out(p.user+'@'+p.host,p.root?'proot':'pr');out(':');out(p.path,'pa');out(p.sym+' ');out(line+'\n');
}
function renderOut(r){
 if(r.echo)out(r.echo+'\n');
 let ed=null;
 for(const e of (r.events||[])){
  if(e.clear){screen.innerHTML='';lastNL=true;continue;}
  if(e.editor){ed=e.editor;continue;}
  if(e.label&&e.s)out('┤ affiché dans le terminal '+e.label+' ├ ','hint');
  out(e.s,e.fd===2?'er':(e.cls||''));
 }
 if(ed)openNano(ed);
}
function runLine(line,state){
 const r=SH.run(line,state||{});
 if(r.ask){
  if(state&&state.__echoed){}else if(r.echo)out(r.echo+'\n');
  const a=r.ask;
  pend=Object.assign({line:r.line||line,answers:(state&&state.answers)||[],ttyIn:state&&state.ttyIn},a);
  if(a.heredoc){mode='heredoc';pend.lines=[];}
  else if(a.stream){mode='stream';pend.buf='';}
  else{mode='ask';out(a.prompt);}
 }else{mode='cmd';pend=null;renderOut(r);save();}
 renderPrompt();scrollBottom();
}
function submit(){
 const v=input.value;input.value='';lastTab='';
 if(mode==='cmd'){
  echoPrompt(v);
  if(v.trim()){if(hist[hist.length-1]!==v)hist.push(v);hpos=hist.length;runLine(v,{answers:[]});}
  else{renderPrompt();scrollBottom();}
  return;}
 if(mode==='ask'){out((pend.secret?'':v)+'\n');const ans=pend.answers.concat([v]);runLine(pend.line,{answers:ans,ttyIn:pend.ttyIn,__echoed:true});return;}
 if(mode==='stream'){out(v+'\n');pend.buf+=v+'\n';return;}
 if(mode==='heredoc'){out('> '+v+'\n');if(v===pend.heredoc){const line=pend.line;const txt=pend.lines.map(l=>l+'\n').join('');mode='cmd';runLine(line,{heredoc:txt,answers:[]});}else pend.lines.push(v);renderPrompt();scrollBottom();return;}
}
function ctrlC(){
 if(mode!=='cmd'){out(input.value+'^C\n');mode='cmd';pend=null;}
 else{if(!lastNL)out('\n');const p=promptParts();out(p.user+'@'+p.host,p.root?'proot':'pr');out(':');out(p.path,'pa');out(p.sym+' '+input.value+'^C\n');}
 input.value='';renderPrompt();scrollBottom();
}
function ctrlD(){
 if(mode==='stream'){if(input.value){out(input.value);pend.buf+=input.value;input.value='';}if(!lastNL)out('\n');const p=pend;mode='cmd';runLine(p.line,{ttyIn:p.buf,answers:p.answers});return;}
 if(mode==='heredoc'){out('\n-bash: avertissement : « here-document » à la ligne 1 délimité par la fin du fichier (au lieu de « '+pend.heredoc+' »)\n','er');const p=pend;mode='cmd';runLine(p.line,{heredoc:p.lines.map(l=>l+'\n').join(''),answers:[]});return;}
 if(mode==='cmd'&&!input.value){echoPrompt('');runLine('exit',{answers:[]});}
}
function complete(){
 const v=input.value,pos=input.selectionStart;const before=v.slice(0,pos);
 const m=before.match(/(?:^|[\s;|&<>])([^\s;|&<>]*)$/);const word=m?m[1]:'';
 const head=before.slice(0,before.length-word.length);const isFirst=/^\s*$/.test(head)||/(\||;|&&)\s*$/.test(head);
 let list=[];try{list=SH.complete(word.replace(/\\ /g,' '),isFirst);}catch(e){list=[];}
 if(!list.length)return;
 if(list.length===1){const w=list[0];const add=w.endsWith('/')?'':' ';input.value=head+w+add+v.slice(pos);const np=(head+w+add).length;input.setSelectionRange(np,np);lastTab='';return;}
 let pre=list[0];for(const x of list)while(!x.startsWith(pre))pre=pre.slice(0,-1);
 if(pre.length>word.length){input.value=head+pre+v.slice(pos);const np=(head+pre).length;input.setSelectionRange(np,np);return;}
 if(lastTab===v){echoPrompt(v);out(list.map(x=>x.split('/').filter(Boolean).pop()+(x.endsWith('/')?'/':'')).join('  ')+'\n');renderPrompt();scrollBottom();}
 lastTab=v;
}
input.addEventListener('keydown',e=>{
 if(nanoOpen)return;
 if(e.key==='Enter'){e.preventDefault();submit();return;}
 if(e.key==='Tab'){e.preventDefault();if(mode==='cmd')complete();return;}
 if(e.ctrlKey&&(e.key==='c'||e.key==='C')&&!window.getSelection().toString()){e.preventDefault();ctrlC();return;}
 if(e.ctrlKey&&(e.key==='d'||e.key==='D')){e.preventDefault();ctrlD();return;}
 if(e.ctrlKey&&(e.key==='l'||e.key==='L')){e.preventDefault();screen.innerHTML='';lastNL=true;return;}
 if(mode!=='cmd')return;
 if(e.key==='ArrowUp'){e.preventDefault();if(hpos>0){hpos--;input.value=hist[hpos]||'';}return;}
 if(e.key==='ArrowDown'){e.preventDefault();if(hpos<hist.length){hpos++;input.value=hist[hpos]||'';}return;}
});
screen.addEventListener('mouseup',()=>{if(!window.getSelection().toString())input.focus({preventScroll:true});});
$('#inrow').onclick=()=>input.focus();
$('#keys').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k;
 if(k==='tab')complete();else if(k==='up'){if(hpos>0){hpos--;input.value=hist[hpos]||'';}}else if(k==='down'){if(hpos<hist.length){hpos++;input.value=hist[hpos]||'';}}
 else if(k==='c')ctrlC();else if(k==='d')ctrlD();
 else{const p=input.selectionStart??input.value.length;input.value=input.value.slice(0,p)+k+input.value.slice(p);input.setSelectionRange(p+1,p+1);}
 input.focus();});
$('#tclear').onclick=()=>{screen.innerHTML='';lastNL=true;input.focus();};
let resetArm=false;
$('#reset').onclick=()=>{if(!resetArm){resetArm=true;$('#reset').textContent='Confirmer la réinitialisation';setTimeout(()=>{resetArm=false;$('#reset').textContent='Réinitialiser la machine';},3000);return;}
 resetArm=false;$('#reset').textContent='Réinitialiser la machine';store.del('lx-sim2');SH.init();mode='cmd';pend=null;screen.innerHTML='';lastNL=true;welcome();renderPrompt();save();input.focus();};
function welcome(){
 out('Debian GNU/Linux 13 (trixie) — terminal simulé\n','hint');
 out('Les fichiers des TP sont dans ~/tp (cigale.txt, annuaire.txt, debut.txt, fin.txt, sorties, sorties.cxx, des_lignes.txt).\n','hint');
 out('Tape « help » (commandes internes), « man ls », ou clique une suggestion à droite. Ta session est sauvegardée sur cet appareil.\n\n','hint');
}
const SUGG=['ls -al','cd tp','cat debut.txt fin.txt','wc -l < cigale.txt','./sorties','chmod u+x sorties','./sorties 2> /dev/null','cut -d";" -f3 annuaire.txt | sort | uniq','echo --- * --- $PATH --- !!','type -a echo','echo ~root ~eleve {a..e}','umask; touch f; mkdir d; ls -ld f d','ls -l /etc/shadow; cat /etc/shadow','tty; ls -l $(tty)','su -','adduser toto','grep toto /etc/passwd','passwd -l toto','nano essai1.txt','cat > cat.txt','cat << EOF > conf.txt','ls /dev/pts | grep "^[0-9]" | wc -l','man chmod','history'];
$('#sugg').innerHTML=SUGG.map(s=>`<li><code data-run="${esc(s)}">${esc(s)}</code></li>`).join('');
if(!saved)welcome();else out('Session restaurée (bouton « Réinitialiser la machine » pour repartir de zéro).\n\n','hint');
renderPrompt();

/* ---------- nano ---------- */
const nano=$('#nano'),nt=$('#ntext'),nmsg=$('#nmsg');let nanoOpen=false,nfile=null,norig='',nclip='',nconfirm=false;
function nmsgSet(t){nmsg.innerHTML=t?`<span>${esc(t)}</span>`:'';}
function openNano(ed){
 nanoOpen=true;nfile=ed;norig=ed.text||'';nt.value=norig;nt.readOnly=false;nconfirm=false;
 $('#nname').textContent=ed.name||'Nouveau tampon';$('#nmod').textContent='';
 nano.classList.add('on');nmsgSet(ed.err||(ed.isNew&&ed.name?'[ Nouveau fichier ]':ed.ro?`[ Le fichier « ${ed.name} » n'est pas accessible en écriture ]`:`[ ${(norig.match(/\n/g)||[]).length} lignes lues ]`));
 setTimeout(()=>{nt.focus();nt.setSelectionRange(0,0);},30);
}
function nanoSave(){
 if(!nfile||!nfile.path){nmsgSet('Nom du fichier à écrire : relance « nano nomdufichier »');return false;}
 let txt=nt.value;if(txt&&!txt.endsWith('\n'))txt+='\n';
 const r=SH.saveFile(nfile.path,txt);
 if(r.err){nmsgSet(r.err);return false;}
 norig=nt.value;$('#nmod').textContent='';nmsgSet(`[ ${r.ok} ligne${r.ok>1?'s':''} écrite${r.ok>1?'s':''} ]`);save();return true;
}
function nanoClose(){nano.classList.remove('on');nanoOpen=false;nconfirm=false;renderPrompt();input.focus();save();}
function nanoQuit(){if(nt.value!==norig&&!nconfirm){nconfirm=true;nmsgSet('Écrire le tampon modifié ? (O = oui, N = non, ^C = annuler)');return;}nanoClose();}
nt.addEventListener('input',()=>{$('#nmod').textContent=nt.value!==norig?'Modifié':'';});
nt.addEventListener('keydown',e=>{
 if(nconfirm&&!e.ctrlKey){const k=e.key.toLowerCase();e.preventDefault();if(k==='o'||k==='y'){if(nanoSave())nanoClose();else nconfirm=false;}else if(k==='n')nanoClose();return;}
 if(!e.ctrlKey)return;const k=e.key.toLowerCase();
 if(k==='o'||k==='s'){e.preventDefault();nanoSave();}
 else if(k==='x'){e.preventDefault();nanoQuit();}
 else if(k==='c'&&nconfirm){e.preventDefault();nconfirm=false;nmsgSet('[ Annulé ]');}
 else if(k==='g'){e.preventDefault();nmsgSet('^O écrire · ^X quitter · ^K couper la ligne · ^U coller · ^W chercher · (^ = Ctrl)');}
 else if(k==='k'){e.preventDefault();cutLine();}
 else if(k==='u'){e.preventDefault();pasteLine();}
 else if(k==='w'){e.preventDefault();where();}
});
function cutLine(){const v=nt.value,p=nt.selectionStart;const s=v.lastIndexOf('\n',p-1)+1;let en=v.indexOf('\n',p);en=en<0?v.length:en+1;nclip=v.slice(s,en);nt.value=v.slice(0,s)+v.slice(en);nt.setSelectionRange(s,s);nt.dispatchEvent(new Event('input'));}
function pasteLine(){const p=nt.selectionStart;const v=nt.value;const s=v.lastIndexOf('\n',p-1)+1;nt.value=v.slice(0,s)+nclip+v.slice(s);nt.setSelectionRange(s+nclip.length,s+nclip.length);nt.dispatchEvent(new Event('input'));}
let wq='';function where(){nmsgSet('Recherche : tape le mot dans le champ puis Ctrl+W');const sel=nt.value.slice(nt.selectionStart,nt.selectionEnd);if(sel)wq=sel;if(!wq)return;const i=nt.value.indexOf(wq,nt.selectionEnd);const j=i<0?nt.value.indexOf(wq):i;if(j>=0){nt.setSelectionRange(j,j+wq.length);nmsgSet('[ Trouvé : '+wq+' ]');}else nmsgSet('[ « '+wq+' » introuvable ]');}
$('#nsave').onclick=()=>{nanoSave();nt.focus();};$('#nquit').onclick=()=>{nanoQuit();nt.focus();};
$('#nhelp').onclick=()=>{nmsgSet('^O écrire · ^X quitter · ^K couper · ^U coller · ^W chercher (sélectionne un mot puis ^W)');nt.focus();};
$('#ncut').onclick=()=>{cutLine();nt.focus();};$('#npaste').onclick=()=>{pasteLine();nt.focus();};$('#nwhere').onclick=()=>{where();nt.focus();};

