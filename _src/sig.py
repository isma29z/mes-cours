# -*- coding: utf-8 -*-
# Physique — chapitre 3 : signaux alternatifs (contrôle du lundi 7 décembre)
import json, math
from svgplot import plot, spectre, rect
pi=math.pi
S=lambda a,f,phi=0,V0=0:(lambda t:V0+a*math.sin(2*pi*f*t/1000+phi))

g_cont=plot([(lambda t:4,'#5c8cff')],0,10,-1,5,h=150,xt=[2,4,6,8],yt=[2,4],xl='t',labels=['v = 4 V (pile)'])
g_sin=plot([(S(2,100),'#5c8cff')],0,20,-2.5,2.5,xt=[2.5,5,7.5,10,12.5,15,17.5],yt=[-2,-1,1,2],labels=['v(t) = 2 sin(2π × 100 t) : a = 2 V, T = 10 ms'])
g_rect=plot([(lambda t:rect(t,10,2),'#5c8cff')],0,20,-2.5,2.5,xt=[2.5,5,7.5,10,12.5,15,17.5],yt=[-2,2],labels=['signal rectangulaire : a = 2 V, T = 10 ms (100 Hz)'])
g_v0=plot([(S(2,100,0,4),'#5c8cff'),(lambda t:4,'#6fd38a')],0,20,-1,7,xt=[2.5,5,7.5,10,12.5,15,17.5],yt=[2,4,6],labels=['v(t) = 4 + 2 sin(ωt)','V₀ = 4 V'],dash=[0,1])
g_phi=plot([(S(2,100),'#5c8cff'),(S(2,100,-pi/6),'#ff9a5c')],0,20,-2.5,2.5,xt=[2.5,5,7.5,10,12.5,15,17.5],yt=[-2,2],labels=['v₁(t) = 2 sin(ωt)','v₂(t) = 2 sin(ωt − π/6)'],dash=[0,1])
g_sp1=spectre([(100,2,'2 V')],600,2.4)
g_four=plot([(lambda t:2*math.sin(2*pi*.1*t)+2/3*math.sin(2*pi*.3*t)+.4*math.sin(2*pi*.5*t),'#5c8cff'),(S(2,100),'#6fd38a')],0,20,-2.6,2.6,xt=[2.5,5,7.5,10,12.5,15,17.5],yt=[-2,2],labels=['somme 100 + 300 + 500 Hz','sinus seul'],dash=[0,1])
g_sp3=spectre([(100,2,'2 V'),(300,.67,'0,67 V'),(500,.4,'0,4 V')],600,2.4)

C=[]
def ch(t,h): C.append({"t":t,"h":h,"a":"E. De Cecco — Chapitre 3 : signaux alternatifs"})
ch("Signal continu ou alternatif", f"""
<p><b>Signal continu</b> : sa valeur <b>ne dépend pas du temps</b>, la courbe est une droite horizontale. Exemple : la tension d'une pile.</p>
{g_cont}
<p><b>Signal alternatif</b> : sa valeur <b>dépend du temps</b> (on la note v(t)) et elle passe par des valeurs <b>positives puis négatives</b>. Exemple : la tension du secteur.</p>
<table><tr><th></th><th>Continu</th><th>Alternatif</th></tr>
<tr><td>Dépend du temps ?</td><td>non</td><td>oui, v(t)</td></tr><tr><td>Signe</td><td>toujours le même</td><td>positif puis négatif</td></tr><tr><td>Exemple</td><td>pile 9 V</td><td>prise 230 V, 50 Hz</td></tr></table>
<p><b>À quoi ça sert ?</b> Les signaux alternatifs ont l'avantage de <b>se propager</b> : c'est ce qui permet de <b>transmettre des informations</b> (radio, Wi-Fi, fibre…).</p>
""")
ch("Le signal sinusoïdal : amplitude, période, fréquence, pulsation", f"""
<pre class="cmd">v(t) = a · sin(ω t)</pre>
<ul><li><b>a</b> = <b>amplitude</b> (en V) : la valeur maximale. La courbe va de −a à +a.</li>
<li><b>T</b> = <b>période</b> (en s) : la durée d'un motif complet.</li>
<li><b>f</b> = <b>fréquence</b> (en hertz, Hz) : le nombre de motifs par seconde.</li>
<li><b>ω</b> = <b>pulsation</b> (en rad/s).</li></ul>
<table><tr><th>On cherche</th><th>Formule</th></tr><tr><td>La fréquence f (Hz)</td><td>f = 1 / T</td></tr><tr><td>La période T (s)</td><td>T = 1 / f</td></tr><tr><td>La pulsation ω (rad/s)</td><td>ω = 2π f = 2π / T</td></tr></table>
{g_sin}
<h3>Lire a et T sur un graphique</h3>
<ol><li><b>a</b> : on lit la valeur la plus haute (ici 2 V). Attention : c'est la hauteur depuis 0, pas de crête à crête (4 V).</li>
<li><b>T</b> : on mesure la durée d'un motif entre deux points identiques (deux passages par 0 en montant, ou deux maximums). Ici T = 10 ms. Pour plus de précision, on mesure plusieurs périodes et on divise.</li>
<li>On convertit en secondes : T = 10 ms = 10×10<sup>−3</sup> s = 10<sup>−2</sup> s, puis f = 1/T = <b>100 Hz</b> et ω = 2π × 100 = <b>200π ≈ 628 rad/s</b>.</li></ol>
<h3>Calculer une valeur de v(t)</h3>
<p>Exemple du cours : a = 2 V, f = 100 Hz.</p>
<pre class="cmd">v(t) = 2 × sin(2π × 100 × t)
à t = 10⁻² s (une période) : v = 2 × sin(2π × 100 × 10⁻²) = 2 × sin(2π) = 0 V
à t = 2,5 ms             : v = 2 × sin(2π × 100 × 2,5×10⁻³) = 2 × sin(π/2) = 2 V</pre>
<p>À t = 2,5 ms (un quart de période) on est au <b>maximum</b>.</p>
<p class="note">Deux pièges : le temps se met <b>en secondes</b> dans la formule (2,5 ms = 2,5×10<sup>−3</sup> s), et la calculatrice doit être en mode <b>RAD</b>, pas en degrés.</p>
""")
ch("Le signal rectangulaire", f"""
<p>Le signal reste à <b>+a</b> pendant une moitié de période, puis à <b>−a</b> pendant l'autre moitié, et recommence. Il est <b>alternatif</b> (positif puis négatif) et <b>périodique</b> : on garde les mêmes formules <b>f = 1/T</b> et <b>ω = 2πf</b>.</p>
{g_rect}
<h3>Lire un oscillogramme</h3>
<p>Sur l'écran d'un oscilloscope, on compte des <b>divisions</b> (carreaux) puis on multiplie par le calibre :</p>
<table><tr><th>On mesure</th><th>Calcul</th></tr><tr><td>Une tension</td><td>nombre de divisions verticales × calibre (V/div)</td></tr><tr><td>Une durée</td><td>nombre de divisions horizontales × base de temps (ms/div)</td></tr></table>
<p>Exemple : avec <b>1 V/div</b>, le signal monte à 2 divisions → a = 2 V. Un motif fait 4 divisions avec <b>2,5 ms/div</b> → T = 10 ms → f = 100 Hz.</p>
""")
ch("Signal avec une composante continue", f"""
<p>Parfois le signal n'est <b>pas centré sur 0</b> : il oscille autour d'une valeur V<sub>0</sub>.</p>
<pre class="cmd">v(t) = V₀ + a · sin(ω t)</pre>
<p>Ce sont <b>deux signaux superposés</b> : l'un <b>continu</b> (V<sub>0</sub>, la composante continue), l'autre <b>alternatif</b> (a sin(ωt)).</p>
<ul><li>maximum = <b>V<sub>0</sub> + a</b></li><li>minimum = <b>V<sub>0</sub> − a</b></li>
<li>V<sub>0</sub> = (max + min) / 2 et a = (max − min) / 2</li></ul>
{g_v0}
<p>V<sub>0</sub> <b>déplace toute la courbe</b> vers le haut ou le bas ; la période et l'amplitude ne changent pas.</p>
<p><b>Exemple</b> : v(t) = 5 + 2 sin(200πt). V<sub>0</sub> = 5 V, a = 2 V, ω = 200π donc f = ω/2π = 100 Hz. Maximum 7 V, minimum 3 V.</p>
<p class="note">Avec une composante continue assez grande, le signal peut rester toujours positif : il n'est alors plus vraiment « alternatif », mais sa partie variable l'est.</p>
""")
ch("Représentations temporelle et fréquentielle", f"""
<h3>Représentation temporelle</h3>
<p>On trace le signal <b>en fonction du temps</b> : c'est ce qu'on a fait jusqu'ici, et ce qu'affiche un oscilloscope.</p>
<p>Deux signaux de même amplitude et même fréquence (a = 2 V, f = 100 Hz) :</p>
<pre class="cmd">v₁(t) = 2 sin(2π × 100 × t)
v₂(t) = 2 sin(2π × 100 × t − π/6)</pre>
{g_phi}
<p>Le terme <b>φ</b> (phi, la <b>phase</b>) <b>décale la courbe dans le temps</b> sans changer sa hauteur ni sa période. Ici π/6 est le douzième de 2π : v<sub>2</sub> est décalée de T/12 ≈ 0,83 ms vers la droite (en retard).</p>
<h3>Représentation fréquentielle (spectre)</h3>
<p>Au lieu de tracer toute la courbe, on place <b>un bâton</b> : à la <b>fréquence f</b> du sinus, sur l'axe horizontal, et de hauteur égale à son <b>amplitude a</b>.</p>
<pre class="cmd">v(t) = a sin(2π f t)   →   un seul bâton, placé à f, de hauteur a</pre>
{g_sp1}
<p>Toute la courbe de v<sub>1</sub> (2 V, 100 Hz) est résumée par ce bâton. La phase n'apparaît pas sur ce spectre.</p>
<p><b>Méthode</b> : si on te donne ω, calcule d'abord f = ω / 2π. Exemple : u(t) = 4 sin(1000πt) → ω = 1000π → f = 500 Hz → un bâton à 500 Hz de hauteur 4 V.</p>
""")
ch("Synthèse : ce qu'il faut retenir", f"""
<ol><li>La représentation <b>fréquentielle</b> est beaucoup plus simple : <b>un bâton par sinus</b> au lieu d'une courbe.</li>
<li><b>Tout signal périodique est la somme de différents sinus</b>, chacun avec une amplitude et une fréquence bien définies.</li>
<li>Pour chaque signal, cette décomposition est <b>unique</b>.</li></ol>
<p><b>Pour voir (pas à apprendre)</b> : en ajoutant à un sinus de 100 Hz des sinus plus petits de 300 Hz et 500 Hz, on se rapproche déjà d'un signal rectangulaire. Le spectre de cette somme a trois bâtons.</p>
{g_four}{g_sp3}
<h3>Les réflexes pour le contrôle</h3>
<ol><li>Convertir les ms en s <b>avant</b> de calculer.</li><li>f = 1/T, ω = 2πf : écrire la formule, puis le calcul, puis l'unité (Hz, rad/s).</li>
<li>Calculatrice en <b>radians</b>.</li><li>Amplitude = depuis la ligne du milieu (V<sub>0</sub> ou 0), pas de crête à crête.</li>
<li>Spectre : abscisse = f (pas ω !), hauteur = a.</li></ol>
""")

Q=[]
def q(t,o,e,c="Signaux alternatifs"): Q.append({"c":c,"q":t,"o":o,"e":e})
q("La tension d'une pile de 9 V est :",["continue","alternative","sinusoïdale","rectangulaire"],"Elle ne dépend pas du temps.")
q("Un signal alternatif :",["dépend du temps et passe par des valeurs positives puis négatives","est toujours positif","ne dépend pas du temps","vaut toujours 0"],"")
q("T = 20 ms. La fréquence vaut :",["50 Hz","20 Hz","0,05 Hz","500 Hz"],"f = 1/0,020.")
q("f = 50 Hz. La période vaut :",["20 ms","50 ms","2 ms","0,5 s"],"T = 1/50 = 0,02 s.")
q("f = 50 Hz. La pulsation vaut :",["100π ≈ 314 rad/s","50π rad/s","25 rad/s","2π/50 rad/s"],"ω = 2πf.")
q("v(t) = 3 sin(400πt). La fréquence est :",["200 Hz","400 Hz","400π Hz","3 Hz"],"f = ω/2π = 400π/2π.")
q("Dans v(t) = a sin(ωt), le temps t s'exprime en :",["secondes","millisecondes","degrés","hertz"],"Convertir 2,5 ms en 2,5×10⁻³ s.")
q("Pour calculer sin(ωt), la calculatrice doit être en mode :",["radians","degrés","grades","peu importe"],"")
q("v(t) = 2 sin(2π × 100 t). v(2,5 ms) =",["2 V","0 V","−2 V","1 V"],"sin(π/2) = 1.")
q("Un signal va de −3 V à +3 V. Son amplitude est :",["3 V","6 V","0 V","1,5 V"],"Depuis la ligne du milieu.")
q("v(t) = 5 + 2 sin(200πt) : maximum et minimum ?",["7 V et 3 V","5 V et −5 V","2 V et −2 V","7 V et −3 V"],"V₀ ± a.")
q("Un signal oscille entre 1 V et 9 V. Sa composante continue est :",["5 V","4 V","9 V","8 V"],"(max+min)/2.")
q("Sur un oscilloscope à 2 ms/div, un motif occupe 5 divisions. T =",["10 ms","2,5 ms","7 ms","0,4 ms"],"5 × 2 ms.")
q("Le terme φ dans a sin(ωt + φ) :",["décale la courbe dans le temps","change l'amplitude","change la période","ajoute une composante continue"],"")
q("v(t) = 3 sin(2π × 50 t) en fréquentiel :",["un bâton à 50 Hz de hauteur 3 V","un bâton à 3 Hz de hauteur 50 V","un bâton à 100π Hz","deux bâtons"],"")
q("u(t) = 4 sin(1000πt) : le bâton est à",["500 Hz","1000 Hz","1000π Hz","4 Hz"],"f = 1000π/2π.")
q("Tout signal périodique est :",["une somme de sinus","toujours un seul sinus","un signal continu","non périodique en fréquentiel"],"Décomposition unique.")
q("Un signal rectangulaire de période 10 ms a pour fréquence :",["100 Hz","10 Hz","50 Hz","1 kHz"],"Mêmes formules que le sinus.")

E=[]
def ex(t,qq,a): E.append({"c":"Signaux alternatifs","t":t,"q":qq,"a":a})
ex("Lire un graphique","Un signal sinusoïdal monte jusqu'à 3 V et un motif complet dure 4 ms. Donner a, T, f, ω et l'expression v(t).",
"a = <b>3 V</b> ; T = 4 ms = 4×10<sup>−3</sup> s ; f = 1/T = <b>250 Hz</b> ; ω = 2πf = <b>500π ≈ 1 571 rad/s</b> ; v(t) = <b>3 sin(500πt)</b>.")
ex("Calculer v(t)","v(t) = 2 sin(2π × 100 t). Calculer v(0), v(2,5 ms), v(5 ms) et v(7,5 ms).",
"v(0) = 0 ; v(2,5 ms) = 2 sin(π/2) = <b>2 V</b> ; v(5 ms) = 2 sin(π) = <b>0</b> ; v(7,5 ms) = 2 sin(3π/2) = <b>−2 V</b>. On retrouve max, zéro, min tous les quarts de période.")
ex("Composante continue","v(t) = 12 + 5 sin(100πt). Donner V<sub>0</sub>, a, f, T, le maximum et le minimum. Le signal devient-il négatif ?",
"V<sub>0</sub> = 12 V, a = 5 V, f = 100π/2π = <b>50 Hz</b>, T = <b>20 ms</b>. Max = 17 V, min = 7 V : il reste <b>toujours positif</b>.")
ex("Oscillogramme","Calibres : 2 V/div et 0,5 ms/div. Le signal rectangulaire monte à 1,5 division au-dessus de l'axe et un motif fait 4 divisions. Donner a, T et f.",
"a = 1,5 × 2 = <b>3 V</b> ; T = 4 × 0,5 = <b>2 ms</b> ; f = 1/(2×10<sup>−3</sup>) = <b>500 Hz</b>.")
ex("Spectres","Dessiner le spectre de v(t) = 3 sin(2π × 50 t) + sin(2π × 150 t).",
"Deux bâtons : un à <b>50 Hz de hauteur 3 V</b>, un à <b>150 Hz de hauteur 1 V</b>.")
ex("Déphasage","v<sub>2</sub>(t) = 2 sin(2π × 100 t − π/2). De combien de temps v<sub>2</sub> est-elle décalée par rapport à v<sub>1</sub>(t) = 2 sin(2π × 100 t) ?",
"π/2 est le quart de 2π : décalage de <b>T/4 = 2,5 ms</b> (en retard, vers la droite).")

P=[]
def p(a,b): P.append({"q":a,"a":b})
p("Amplitude d'un signal de −2 V à +2 V : 4 V ?","Non : <b>2 V</b>. 4 V, c'est crête à crête.")
p("Calculatrice en degrés pour sin(ωt) ?","Non : en <b>radians</b>.")
p("Bâton du spectre placé à ω ?","Non : à <b>f = ω/2π</b>.")
p("t = 2,5 ms directement dans la formule ?","Non : 2,5×10<sup>−3</sup> s.")

out="/* Physique — chapitre 3 : signaux alternatifs */\n"
out+="PHYS_COURS.push(..."+json.dumps(C,ensure_ascii=False)+");\n"
out+="PHYS_QCM.push(..."+json.dumps(Q,ensure_ascii=False)+");\n"
out+="PHYS_EXOS.push(..."+json.dumps(E,ensure_ascii=False)+");\n"
out+="PHYS_PIEGES.push(..."+json.dumps(P,ensure_ascii=False)+");\n"
out+="PHYS_MEMO.push(['Formulaire — signaux alternatifs',[['f = 1/T','fréquence (Hz), T en s',''],['ω = 2πf = 2π/T','pulsation (rad/s)',''],['v(t) = a sin(ωt)','sinus d’amplitude a',''],['v(t) = V₀ + a sin(ωt)','composante continue V₀',''],['max = V₀ + a ; min = V₀ − a','',''],['a sin(ωt + φ)','φ décale dans le temps',''],['bâton à f, hauteur a','représentation fréquentielle',''],['1 ms = 10⁻³ s','convertir avant de calculer','']]]);\n"
open('data_sig.js','w').write(out);print(len(C),len(Q),len(E),len(P))
