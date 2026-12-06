/* ===== Bac à sable HTML / CSS / JS / PHP ===== */
const SBX_EX={
 'Page météo (HTML + CSS + JS)':{html:'<h1>RELEVES SUR CHELLES</h1>\n<ul class="mesures">\n  <li>TEMPERATURE : <span id="t">--</span> °C</li>\n  <li>HYGROMETRIE : <span id="h">--</span> %</li>\n</ul>\n<p id="date"></p>\n<button onclick="mesurer()">Relancer les mesures</button>',css:'body { font-family: sans-serif; background: #0e1116; color: white; }\nh1 { background-color: #4682B4; text-align: center; }\nh1:hover { background-color: white; color: #4682B4; }\n.mesures { font-size: 1.3em; }',js:'var tabJour = ["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"];\nfunction mesurer() {\n  document.getElementById("t").innerHTML = Math.round(Math.random()*35);\n  document.getElementById("h").innerHTML = Math.round(Math.random()*100);\n  var d = new Date();\n  document.getElementById("date").innerHTML = "Mesures du " + tabJour[d.getDay()] + " à " + d.getHours() + " h " + d.getMinutes();\n  console.log("mesure faite");\n}\nmesurer();',php:'',get:''},
 'PHP : variables, boucle, $_GET':{html:'',css:'body { font-family: sans-serif; }',js:'',php:'<?php\n$nom = isset($_GET["user"]) ? $_GET["user"] : "inconnu";\necho "<h1>Bonjour " . htmlspecialchars($nom) . "</h1>";\n\n$jours = ["lundi", "mardi", "mercredi"];\necho "<ul>";\nforeach ($jours as $i => $j) {\n    echo "<li>$i : $j</li>";\n}\necho "</ul>";\nprintf("<p>Nombre aléatoire : %d</p>", rand(1, 6));\n?>',get:'user=Jean'},
 'PHP : simuler mesures.php':{html:'',css:'',js:'',php:'<?php\n$meteo = ["25 60 1013 87", "18 75 1008 64", "30 40 1020 90"];\n$index = rand(0, count($meteo) - 1);\n$m = explode(" ", $meteo[$index]);\nprintf("%s %s %s %s", $m[0], $m[1], $m[2], $m[3]);\n?>',get:''},
 'Regex : contrôle de saisie':{html:'<input id="saisie" oninput="verifier()" placeholder="Que des chiffres">\n<input type="submit" id="envoyer" value="Envoyer" disabled>\n<p id="msg"></p>',css:'input { font-size: 1.1em; padding: 6px; }',js:'function verifier() {\n  var v = document.getElementById("saisie").value;\n  var ok = /^[0-9]+$/.test(v);\n  document.getElementById("envoyer").disabled = !ok;\n  document.getElementById("msg").innerHTML = ok ? "OK" : "Uniquement des chiffres";\n}',php:'',get:''},
 'Page vide':{html:'',css:'',js:'',php:'',get:''}};
let PHPRT=null,PHPLOAD=null;
function loadPHP(){if(PHPRT)return Promise.resolve(PHPRT);if(!PHPLOAD)PHPLOAD=import(new URL('php/PhpWeb.mjs',location.href).href).then(mod=>{PHPRT=new mod.PhpWeb();return PHPRT;});return PHPLOAD;}
function phpGet(q){const p=new URLSearchParams(q||'');const a=[];for(const [k,v] of p)a.push(JSON.stringify(k).replace(/\$/g,'\\$')+'=>'+JSON.stringify(v).replace(/\$/g,'\\$'));return a.length?'<?php $_GET=['+a.join(',')+']; $_REQUEST=$_GET; ?>':'';}
async function runPHP(code,get){const php=await loadPHP();let out='',err='';const o=e=>out+=e.detail,r=e=>err+=e.detail;php.addEventListener('output',o);php.addEventListener('error',r);
 try{await php.run(phpGet(get)+code);}catch(e){err+=String(e);}finally{php.removeEventListener('output',o);php.removeEventListener('error',r);}return {out,err};}
VIEW.sandbox=(m,sec)=>{
 const K='lx-sbx-'+m.id;let S;try{S=JSON.parse(store.get(K)||'null');}catch(e){S=null;}if(!S)S=JSON.parse(JSON.stringify(SBX_EX['Page météo (HTML + CSS + JS)']));
 let cur=store.get(K+'-tab')||'html';
 sec.innerHTML=`<p class="sub">Écris du HTML, du CSS, du JavaScript ou du PHP : le résultat s'affiche à droite. Ton code est gardé sur cet appareil.</p>
 <div class="sbx"><div class="sbx-ed"><div class="sbx-bar"><div class="sbx-tabs">${['html','css','js','php'].map(t=>`<button data-t="${t}" class="${t===cur?'on':''}">${t.toUpperCase()}</button>`).join('')}</div>
 <select id="sbxex"><option value="">Exemples…</option>${Object.keys(SBX_EX).map(k=>`<option>${esc(k)}</option>`).join('')}</select></div>
 <textarea id="sbxcode" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
 <div class="sbx-get" id="sbxgetw"><label>Paramètres GET (?…)</label><input id="sbxget" placeholder="user=Jean&prenom=Mike"></div>
 <div class="sbx-act"><button class="btn" id="sbxrun">▶ Exécuter</button><label class="sbx-auto"><input type="checkbox" id="sbxauto" ${store.get(K+'-auto')!=='0'?'checked':''}> Rafraîchir en direct</label><span id="sbxst"></span></div></div>
 <div class="sbx-out"><div class="sbx-bar"><span>Résultat</span><button class="mini" id="sbxfull">Plein écran</button></div><iframe id="sbxfr" sandbox="allow-scripts allow-modals allow-forms allow-popups"></iframe>
 <div class="sbx-con"><div class="sbx-bar"><span>Console</span><button class="mini" id="sbxclr">Effacer</button></div><pre id="sbxlog"></pre></div></div></div>`;
 const ta=$('#sbxcode'),fr=$('#sbxfr'),log=$('#sbxlog'),st=$('#sbxst');
 const save=()=>store.set(K,JSON.stringify(S));
 const show=()=>{ta.value=S[cur]||'';ta.placeholder={html:'<h1>Bonjour</h1>',css:'h1 { color: red; }',js:'console.log("Bonjour");',php:'<?php echo "Bonjour"; ?>'}[cur];$('#sbxgetw').style.display=cur==='php'?'':'none';$('#sbxget').value=S.get||'';sec.querySelectorAll('.sbx-tabs button').forEach(b=>b.classList.toggle('on',b.dataset.t===cur));};
 const addLog=(t,cls)=>{const d=document.createElement('div');d.className=cls||'';d.textContent=t;log.appendChild(d);log.scrollTop=log.scrollHeight;};
 const hook=`<script>(function(){function s(t,a){try{parent.postMessage({sbx:1,t:t,m:Array.from(a).map(function(x){try{return typeof x==='object'?JSON.stringify(x):String(x)}catch(e){return String(x)}}).join(' ')},'*')}catch(e){}}
 ['log','info','warn','error'].forEach(function(k){var o=console[k];console[k]=function(){s(k,arguments);o.apply(console,arguments)}});
 window.onerror=function(m,u,l){s('error',[m+' (ligne '+l+')']);};})();<\/script>`;
 let seq=0;
 const run=async()=>{const my=++seq;log.innerHTML='';let body=S.html||'';
  if((S.php||'').trim()){st.textContent=PHPRT?'Exécution du PHP…':'Chargement du moteur PHP (≈ 13 Mo, une seule fois)…';
   try{const r=await runPHP(S.php,S.get);if(my!==seq)return;body+=r.out;if(r.err.trim())addLog('PHP : '+r.err.trim(),'err');st.textContent='PHP exécuté';}
   catch(e){if(my!==seq)return;addLog('Impossible de charger PHP : '+e,'err');st.textContent='';}}
  else st.textContent='';
  fr.srcdoc=`<!doctype html><html lang="fr"><head><meta charset="utf-8">${hook}<style>body{font-family:system-ui,sans-serif}${S.css||''}</style></head><body>${body}<script>${(S.js||'').replace(/<\/script/gi,'<\\/script')}<\/script></body></html>`;};
 let tm;const auto=()=>{if(!$('#sbxauto').checked)return;clearTimeout(tm);tm=setTimeout(run,cur==='php'?900:400);};
 ta.addEventListener('input',()=>{S[cur]=ta.value;save();auto();});
 ta.addEventListener('keydown',e=>{if(e.key==='Tab'){e.preventDefault();const a=ta.selectionStart,b=ta.selectionEnd;ta.value=ta.value.slice(0,a)+'  '+ta.value.slice(b);ta.selectionStart=ta.selectionEnd=a+2;S[cur]=ta.value;save();auto();}
  if((e.ctrlKey||e.metaKey)&&e.key==='Enter'){e.preventDefault();run();}});
 $('#sbxget').addEventListener('input',e=>{S.get=e.target.value;save();auto();});
 sec.querySelector('.sbx-tabs').addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(!b)return;cur=b.dataset.t;store.set(K+'-tab',cur);show();ta.focus();});
 $('#sbxex').onchange=e=>{const k=e.target.value;if(!k)return;S=JSON.parse(JSON.stringify(SBX_EX[k]));save();cur=S.php&&!S.html?'php':'html';store.set(K+'-tab',cur);show();run();e.target.value='';};
 $('#sbxrun').onclick=run;$('#sbxauto').onchange=e=>store.set(K+'-auto',e.target.checked?'1':'0');
 $('#sbxclr').onclick=()=>log.innerHTML='';
 $('#sbxfull').onclick=()=>{const o=sec.querySelector('.sbx-out');o.classList.toggle('full');$('#sbxfull').textContent=o.classList.contains('full')?'Fermer':'Plein écran';};
 if(window._sbxMsg)window.removeEventListener('message',window._sbxMsg);
 window._sbxMsg=e=>{if(e.data&&e.data.sbx&&e.source===fr.contentWindow)addLog(e.data.m,e.data.t==='error'?'err':e.data.t==='warn'?'warn':'');};
 window.addEventListener('message',window._sbxMsg);
 show();run();
};
EDIT.sandbox=VIEW.sandbox;
