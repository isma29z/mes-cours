# -*- coding: utf-8 -*-
# Physique — fiche de révision de l'évaluation de A. Salamat (8 décembre)
import json, math
from svgplot import plot
pi=math.pi
S=lambda a,f,phi=0:(lambda t:a*math.sin(2*pi*f*t/1000+phi))
A="A. Salamat — Révision de l'évaluation"
g_dep=plot([(S(2,1),'#5c8cff'),(S(1.5,1,-pi/3),'#ff9a5c')],0,2,-2.5,2.5,xt=[0.25,0.5,0.75,1,1.25,1.5,1.75],yt=[-2,-1,1,2],
 labels=['Y1 (voie 1, référence)','Y2 (voie 2) : en retard de Δt'],dash=[0,1])

C=[{"a":A,"t":"Fiche de révision : lois de Kirchhoff, oscilloscope, déphasage","h":f"""
<div class="enbref"><p>Tout ce qu'il faut savoir pour l'évaluation de M. Salamat, en une page. Pour le détail, ouvre les bulles du cours indiquées à chaque partie.</p></div>
<h3>1. Loi des nœuds et loi des mailles</h3>
<p><b>Loi des nœuds</b> : à un nœud (point où se rejoignent au moins 3 fils), la somme des courants qui <b>arrivent</b> est égale à la somme des courants qui <b>partent</b>.</p>
<pre class="cmd">I1 arrive, I2 et I3 partent   →   I1 = I2 + I3</pre>
<p><b>Loi des mailles</b> : dans une maille (un tour fermé du circuit), on choisit un sens de parcours. La somme des tensions <b>dans le sens</b> du parcours moins celles <b>dans l'autre sens</b> vaut 0.</p>
<pre class="cmd">générateur E et deux résistances en série   →   E − U1 − U2 = 0   donc   E = U1 + U2</pre>
<p><b>Méthode</b> : 1) flécher chaque courant et chaque tension (convention récepteur pour les résistances : flèche de U opposée à I) ; 2) écrire les nœuds ; 3) écrire les mailles ; 4) remplacer U = R·I (loi d'Ohm) ; 5) résoudre.</p>
<p><b>Diviseur de tension</b> (deux résistances en série) : U2 = E × R2 / (R1 + R2).</p>
<p class="note">Un courant trouvé négatif n'est pas une erreur : il circule simplement dans le sens contraire de la flèche choisie.</p>

<h3>2. L'oscilloscope et le GBF</h3>
<ul><li>Le <b>GBF</b> fabrique un signal (sinus, carré, triangle) dont on règle la <b>fréquence</b>, l'<b>amplitude</b> et l'<b>offset</b>.</li>
<li>L'<b>oscilloscope</b> affiche la tension en fonction du temps. Il mesure toujours une tension <b>par rapport à la masse</b>.</li></ul>
<pre class="cmd">tension = nombre de divisions verticales × calibre (V/div)
durée   = nombre de divisions horizontales × base de temps (s/div)
f = 1 / T        ω = 2π f</pre>
<p><b>Méthode de mesure</b> : régler le calibre pour que le signal occupe le plus d'écran possible, mesurer la valeur <b>crête à crête</b> puis diviser par 2 pour l'amplitude, mesurer plusieurs périodes et diviser pour T.</p>
<p><b>Valeur efficace d'un sinus</b> (ce qu'affiche un voltmètre en AC) : U<sub>eff</sub> = U<sub>max</sub> / √2.</p>
<p><b>Offset et couplage</b> : l'offset ajoute une tension continue V<sub>0</sub> au signal (la courbe monte ou descend). En couplage <b>DC</b>, l'oscilloscope montre tout (continu + variable). En couplage <b>AC</b>, il enlève la partie continue : le signal est recentré sur 0, pratique pour voir de petites variations.</p>
<p><b>Signaux très lents</b> (1 Hz) : l'écran clignote ; on utilise le <b>mode mémoire</b> (ou mode « roll ») pour figer la courbe.</p>
<p><b>Brancher un circuit</b> : les <b>masses</b> du GBF et des deux voies sont reliées entre elles. Les pinces noires vont toutes au même point (la masse), sinon on court-circuite un composant.</p>
<p><b>Bande passante</b> : au-delà d'une certaine fréquence, un appareil ne mesure plus correctement (en TP, le voltmètre affichait 0 vers 2,5 MHz alors que l'oscilloscope voyait encore le signal).</p>

<h3>3. Le déphasage</h3>
<p>Deux signaux de même fréquence peuvent être <b>décalés dans le temps</b>. Ce décalage s'appelle le <b>déphasage</b> φ.</p>
{g_dep}
<pre class="cmd">φ (en degrés) = (Δt / T) × 360
φ (en radians) = (Δt / T) × 2π = ω × Δt</pre>
<p><b>Méthode</b> : 1) mesurer la période T ; 2) mesurer le décalage Δt entre deux points identiques des deux courbes (deux passages par 0 en montant, ou deux maximums), avec les curseurs ; 3) calculer φ.</p>
<p><b>Signe</b> : si Y2 arrive <b>après</b> Y1 (décalée vers la droite), Y2 est <b>en retard</b> : φ est négatif. Décalée vers la gauche : <b>en avance</b>, φ positif. L'oscilloscope peut afficher le signe autrement selon la voie prise comme référence : toujours dire qui est en avance sur qui.</p>
<p><b>Exemple</b> (TP1) : T = 200 µs et Δt = 32,96 µs → φ = 32,96 / 200 × 360 ≈ <b>59°</b>.</p>
<p>Repères : Δt = T/4 → 90° (quadrature) ; Δt = T/2 → 180° (opposition de phase) ; Δt = 0 → en phase.</p>

<h3>4. Le circuit RC (si c'est au programme)</h3>
<ul><li>Constante de temps : <b>τ = R × C</b> (en secondes). Le condensateur est chargé à 63 % au bout de τ, presque totalement au bout de 5τ.</li>
<li>Fréquence de coupure : <b>f<sub>c</sub> = 1 / (2π R C)</b>. À f<sub>c</sub>, l'amplitude de sortie vaut U<sub>e</sub> / √2 (−3 dB) et le déphasage vaut −45°.</li>
<li>Sortie aux bornes de C : <b>passe-bas</b> (laisse passer les basses fréquences). Sortie aux bornes de R : <b>passe-haut</b>.</li>
<li>Gain en décibels : G = 20 log(U<sub>s</sub> / U<sub>e</sub>).</li></ul>

<h3>Les pièges</h3>
<ol><li>Amplitude = crête à crête ÷ 2.</li><li>Convertir les µs et ms en secondes avant de calculer f.</li><li>Dans la loi des mailles, respecter le sens de chaque flèche.</li><li>Déphasage : Δt entre deux points <b>identiques</b>, et préciser qui est en retard.</li><li>Toutes les masses au même point.</li></ol>
"""}]

Q=[]
def q(t,o,e,c="Révision Salamat"): Q.append({"c":c,"q":t,"o":o,"e":e})
q("À un nœud arrivent I1 = 5 mA ; partent I2 = 2 mA et I3. I3 =",["3 mA","7 mA","2,5 mA","−3 mA"],"Loi des nœuds : 5 = 2 + I3.")
q("E = 12 V alimente R1 et R2 en série. U1 = 4 V. U2 =",["8 V","16 V","4 V","3 V"],"Loi des mailles : E = U1 + U2.")
q("E = 10 V, R1 = 1 kΩ, R2 = 4 kΩ en série. Tension aux bornes de R2 :",["8 V","2 V","5 V","10 V"],"Diviseur : 10 × 4/5.")
q("Calibre 2 V/div, le signal fait 3 divisions crête à crête. Amplitude :",["3 V","6 V","1,5 V","12 V"],"6 V crête à crête, ÷ 2.")
q("Base de temps 0,5 ms/div, une période = 4 divisions. f =",["500 Hz","2 kHz","200 Hz","2 Hz"],"T = 2 ms.")
q("Le couplage AC de l'oscilloscope :",["supprime la composante continue","ajoute un offset","double l'amplitude","mesure le courant"],"")
q("T = 200 µs, Δt = 50 µs. Déphasage :",["90°","45°","180°","25°"],"50/200 × 360.")
q("Y2 est décalée vers la droite par rapport à Y1 : Y2 est",["en retard sur Y1","en avance sur Y1","en phase","en opposition"],"")
q("Deux signaux décalés d'une demi-période sont :",["en opposition de phase","en phase","en quadrature","sans lien"],"180°.")
q("R = 1 kΩ, C = 100 nF : f_c = 1/(2πRC) ≈",["1,6 kHz","10 kHz","160 Hz","16 kHz"],"RC = 10⁻⁴ s.")
q("Un voltmètre en AC affiche 7,07 V pour un sinus. Amplitude :",["10 V","7,07 V","5 V","14,1 V"],"U_max = U_eff × √2.")

E=[{"c":"Révision Salamat","t":"Lois de Kirchhoff","q":"E = 12 V. R1 = 2 kΩ en série avec (R2 = 3 kΩ ∥ R3 = 6 kΩ). Calculer le courant I1 dans R1, la tension U1, la tension U23 aux bornes du groupe parallèle, puis I2 et I3, et vérifier la loi des nœuds.",
"a":"R2 ∥ R3 = 3×6/(3+6) = <b>2 kΩ</b>. R<sub>éq</sub> = 2 + 2 = 4 kΩ → I1 = 12/4000 = <b>3 mA</b>. U1 = 2000 × 0,003 = <b>6 V</b>. Maille : U23 = 12 − 6 = <b>6 V</b>. I2 = 6/3000 = <b>2 mA</b>, I3 = 6/6000 = <b>1 mA</b>. Nœud : 3 = 2 + 1 ✓."},
{"c":"Révision Salamat","t":"Mesures à l'oscilloscope","q":"Réglages : 1 V/div et 0,2 ms/div. Le sinus fait 5 divisions crête à crête et une période occupe 5 divisions. Donner l'amplitude, T, f et la valeur efficace.",
"a":"Crête à crête 5 V → amplitude <b>2,5 V</b>. T = 5 × 0,2 = <b>1 ms</b> → f = <b>1 kHz</b>. U<sub>eff</sub> = 2,5/√2 ≈ <b>1,77 V</b>."},
{"c":"Révision Salamat","t":"Déphasage","q":"Sur l'écran, T = 8 divisions et le décalage entre les deux sinus est de 1 division (Y2 à droite de Y1). Calculer φ en degrés et en radians. Qui est en avance ?",
"a":"φ = 1/8 × 360 = <b>45°</b> = <b>π/4 rad</b>. Y2 est à droite : Y2 est <b>en retard</b> de 45° sur Y1 (φ = −45° pour Y2 si Y1 est la référence)."}]

out="/* Physique — révision de l'évaluation de A. Salamat */\n"
out+="PHYS_COURS.unshift(..."+json.dumps(C,ensure_ascii=False)+");\n"
out+="PHYS_QCM.push(..."+json.dumps(Q,ensure_ascii=False)+");\n"
out+="PHYS_EXOS.push(..."+json.dumps(E,ensure_ascii=False)+");\n"
open('data_rev.js','w').write(out);print('ok')
