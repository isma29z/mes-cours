# -*- coding: utf-8 -*-
# C++ — corrections des TP de B. Neou (code + compte rendu téléchargeable)
import json,html,re
def code(p): return '<pre class="cmd">'+html.escape(open(p).read().rstrip())+'</pre>'
SRC='../docs/neou/07-Temperatures_statistique.cpp'
C=[{"a":"TP de B. Neou","t":"TP7 — Tableau de températures : statistiques (correction)","h":f"""
<div class="enbref"><p>Correction du TP7 : 12 températures dans un tableau, puis moyenne, variance et écart-type avec des fonctions.</p></div>
<h3>Télécharger</h3><ul class="docs"><li><a href="docs/neou/CR_TP7_Neou.odt">Compte rendu (.odt)</a></li><li><a href="docs/neou/CR_TP7_Neou.pdf">Compte rendu (.pdf)</a></li><li><a href="docs/neou/07-Temperatures_statistique.cpp">Code source (.cpp)</a></li></ul>
<h3>Les formules</h3>
<pre class="cmd">moyenne   = (1/n) × Σ tᵢ
variance  = (1/n) × Σ (tᵢ − moyenne)²
écart-type = √variance</pre>
<h3>Ce que fait chaque fonction</h3>
<ul><li><b>relever_temp(tab, n)</b> (Q2, donnée par le sujet) : demande n températures et les range dans le tableau.</li>
<li><b>afficher_temp(tab, n)</b> (Q3) : une boucle for qui affiche chaque case.</li>
<li><b>calculer_moy(tab, n)</b> (Q4) : additionne toutes les cases puis divise par n.</li>
<li><b>calculer_variance(tab, n)</b> (Q5) : appelle calculer_moy(), puis fait la moyenne des (tᵢ − moyenne)² avec pow(x, 2).</li>
<li><b>calculer_ecart_type(tab, n)</b> (Q6) : appelle calculer_moy() et calculer_variance(), puis renvoie sqrt(variance).</li></ul>
<p class="note">Un tableau passé à une fonction se reçoit avec un pointeur (<code>float *tab</code>) : la fonction travaille directement sur le tableau de main(). Il faut toujours lui donner aussi la taille, la fonction ne peut pas la deviner.</p>
<h3>Le code complet</h3>{code(SRC)}
<h3>Résultat avec 12 températures de test</h3>
<pre class="cmd">Température moyenne : 12.9583 °C
Variance : 37.7691
Écart-type : 6.14566 °C</pre>
<p>Vérification : somme = 155,5 donc moyenne = 155,5 / 12 ≈ 12,96 °C, et √37,77 ≈ 6,15 °C.</p>
"""}]
open('data_neou.js','w').write('/* C++ — corrections des TP de B. Neou */\n(function(L,X){let i=-1;L.forEach((c,k)=>{if(c.a==='TP de B. Neou')i=k;});L.splice(i<0?L.length:i+1,0,...X);})(AMI.prog.cours,'+json.dumps(C,ensure_ascii=False)+');\nAMI.prog.docs.push({t:"TP7 — Tableau de températures : statistiques",a:"TP de B. Neou",d:[{n:"Compte rendu (.odt)",u:"docs/neou/CR_TP7_Neou.odt",o:"",k:""},{n:"Compte rendu (.pdf)",u:"docs/neou/CR_TP7_Neou.pdf",o:"",k:""},{n:"Code source (.cpp)",u:"docs/neou/07-Temperatures_statistique.cpp",o:"",k:""}]});\n')
print('ok')
