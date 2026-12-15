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

C.append({"a":A,"t":"Corrigé du TD Électricité générale et de l'évaluation","h":"""
<div class="enbref"><p>Le TD « Électricité générale » (exercices 1 à 5) corrigé pas à pas, puis les questions de l'évaluation avec la bonne réponse et l'erreur à ne pas refaire.</p></div>
<h3>TD — Exercice 1 (R1 en série avec R2 ∥ R3)</h3>
<p>R1 = R2 = R3 = 12 Ω, I = 2 A dans R2.</p>
<ol><li>U<sub>R2</sub> = R2 × I2 = 12 × 2 = <b>24 V</b>.</li>
<li>R2 et R3 sont en parallèle (entre C et B) : <b>U<sub>R3</sub> = U<sub>R2</sub> = 24 V</b>.</li>
<li>I3 = U<sub>R3</sub> / R3 = 24 / 12 = <b>2 A</b>.</li>
<li>Loi des nœuds en C : I<sub>R1</sub> = I2 + I3 = <b>4 A</b>.</li>
<li>U<sub>R1</sub> = 12 × 4 = <b>48 V</b>.</li>
<li>Loi des mailles : U<sub>AB</sub> = U<sub>R1</sub> + U<sub>R2</sub> = 48 + 24 = <b>72 V</b>.</li></ol>
<h3>TD — Exercice 2</h3>
<p>E = 20 V, I3 = 12,5 mA, R3 = 1 kΩ, R2 = 20 Ω.</p>
<ol><li>U<sub>R3</sub> = 1000 × 0,0125 = <b>12,5 V</b>.</li>
<li>Maille M, C, B, M : R2 et R3 sont en parallèle, donc U<sub>R2</sub> = U<sub>R3</sub> = 12,5 V → I2 = 12,5 / 20 = <b>0,625 A</b>.</li>
<li>Nœud B1 : I1 = I2 + I3 = 0,625 + 0,0125 = <b>0,6375 A</b>.</li>
<li>Maille avec le générateur : E = U<sub>R1</sub> + U<sub>R3</sub> → U<sub>R1</sub> = 20 − 12,5 = <b>7,5 V</b>, puis R1 = 7,5 / 0,6375 ≈ <b>11,8 Ω</b>.</li></ol>
<h3>TD — Exercice 3 (potentiomètre)</h3>
<ol><li>Sans charge, c'est un diviseur de tension : <b>U2 = a × U1</b>. Comme a va de 0 à 1, U2 varie de <b>0 à U1</b>.</li>
<li>Avec R<sub>u</sub> entre C et B : R<sub>P</sub> = aR × R<sub>u</sub> / (aR + R<sub>u</sub>). Le reste du potentiomètre vaut (1 − a)R, donc
<b>U2 = U1 × R<sub>P</sub> / (R<sub>P</sub> + (1 − a)R)</b>. La charge fait baisser U2.</li></ol>
<h3>TD — Exercice 4 (relais)</h3>
<p>Diviseur de tension : <b>U2 = E × R<sub>L</sub> / (R1 + R<sub>L</sub>)</b> = 15 × 100 / 120 = <b>12,5 V</b>.</p>
<h3>TD — Exercice 5 (sonde Pt100)</h3>
<ol><li>R<sub>T</sub> = 100 × (1 + 3,85×10⁻³ × 30) = <b>111,55 Ω</b>.</li>
<li>2 fils : le courant traverse les deux fils et la sonde : <b>V<sub>mes</sub> = I<sub>mes</sub> × (2r + R<sub>T</sub>)</b>.</li>
<li>R<sub>mes</sub> = 2r + R<sub>T</sub> = 4 + 111,55 = <b>115,55 Ω</b>.</li>
<li>θ<sub>mes</sub> = (R<sub>mes</sub>/R0 − 1) / α = 0,1555 / 0,00385 ≈ <b>40,4 °C</b>.</li>
<li>Δθ = 40,4 − 30 ≈ <b>10,4 °C</b> d'erreur : énorme, à cause des fils.</li>
<li>3 fils : le 3ᵉ fil n'a pas de courant, il ne fait pas chuter de tension. V2 mesure la chute dans un fil : <b>V2 = r × I<sub>mes</sub></b>.</li>
<li>V<sub>mes</sub> = 2 r I<sub>mes</sub> + V<sub>RT</sub> → <b>V<sub>RT</sub> = V<sub>mes</sub> − 2 V2</b>.</li>
<li>La centrale enlève la chute de tension des fils : la mesure ne dépend plus de leur longueur.</li></ol>

<h3>Évaluation — A et B (écriture scientifique, conversions)</h3>
<ul><li>1 µm = 10⁻⁶ m ; 1 dm = <b>10⁻¹ m</b> ; 1 km = 10³ m ; 1 mm = 10⁻³ m.</li>
<li>27,5 g = 2,75×10⁻² kg (<b>masse</b>) ; 665 dm = 6,65×10¹ m (<b>longueur</b>) ; 126,3 km/h = 126,3 / 3,6 = 3,508×10¹ <b>m/s</b> (<b>vitesse</b>, unité m/s et pas m·s) ; 1,2 ms = <b>1,2×10⁻³ s</b> (<b>temps</b>) ; 1,35 mΩ = 1,35×10⁻³ Ω (<b>résistance</b>) ; 2,5 kV = 2,5×10³ V (<b>tension</b>).</li></ul>
<p class="note">Il fallait aussi écrire à chaque fois le type de grandeur (masse, longueur…), et ne sauter aucune ligne.</p>
<h3>Évaluation — C (lecture d'oscillogramme)</h3>
<ul><li><b>Base de temps</b> : c'est le réglage « M 5,00 ms » écrit en bas de l'écran → <b>5 ms par division</b> (ce n'est pas une durée du signal).</li>
<li><b>Calibres</b> : CH1 500 mV/div, CH2 200 mV/div (écrits en bas à gauche).</li>
<li><b>Période</b> : compter les divisions d'une période × 5 ms. L'oscilloscope affiche aussi 50,0 Hz → <b>T = 1/50 = 20 ms</b> (4 divisions). 3,20 ms était faux.</li>
<li><b>Amplitude</b> : nombre de divisions entre le centre et le sommet × calibre de <b>la bonne voie</b>. V<sub>PP</sub> = 2 × amplitude (de bas en haut). Ne pas prendre les « −20,7 mV » affichés : c'est le niveau de déclenchement, pas une mesure.</li>
<li><b>Déphasage</b> : ta formule était bonne, φ = Δt / T × 360, mais avec T = 20 ms et Δt mesuré en divisions × 5 ms.</li></ul>
<h3>Évaluation — page 2 (lois sur le schéma)</h3>
<p>Schéma : E, R1 de A à B ; de B, R2 descend vers M ; de B à C, puis R3 et R4 en série jusqu'à D, relié à M.</p>
<ul><li><b>Fléchage</b> (convention récepteur) : pour chaque résistance, la flèche de tension est <b>opposée</b> à la flèche du courant. Pour le générateur, la flèche de E va du − vers le + (même sens que le courant).</li>
<li>C-2, nœud B : <b>I<sub>R1</sub> = I<sub>R2</sub> + I<sub>R3</sub></b>.</li>
<li>C-3, nœud M : <b>I<sub>R2</sub> + I<sub>R4</sub> = I<sub>R1</sub></b>.</li>
<li>C-4 : I<sub>R3</sub> = I<sub>R4</sub> (en série) ✓.</li>
<li>C-5, maille BCDM : U<sub>R2</sub> = U<sub>R3</sub> + U<sub>R4</sub> ✓.</li>
<li>C-6, maille ACDM (elle passe par le générateur) : <b>E = U<sub>R1</sub> + U<sub>R3</sub> + U<sub>R4</sub></b>. Une maille qui passe par le générateur contient toujours E.</li>
<li>C-7 : R3 + R4 = 17 kΩ, en parallèle avec R2 : R<sub>P</sub> = 17×100/117 ≈ 14,5 kΩ. R<sub>éq</sub> = 10 + 14,5 = 24,5 kΩ → I<sub>R1</sub> = 24/24 500 ≈ 0,98 mA. U<sub>R2</sub> = 14,5 k × 0,98 mA ≈ 14,2 V. I<sub>R4</sub> = 14,2/17 000 ≈ 0,84 mA → <b>U<sub>R4</sub> = 12 000 × 0,84 mA ≈ 10,0 V</b> (ou diviseur : 14,2 × 12/17).</li>
<li>C-8 : R5 en série avec R2 se place <b>dans la branche de R2</b>, entre B et M (juste au-dessus ou en dessous de R2). Sur le fil du bas, elle serait en série avec tout le circuit.</li></ul>
<p class="note">La 3ᵉ page du TD (Pt100 et thermistance CTN) était floue sur la photo : elle n'est pas encore corrigée ici.</p>
"""})

C.append({"a":A,"t":"Mémo contrôle Salamat (à relire juste avant)","h":"""
<div class="enbref"><p>L'essentiel en 2 minutes. Le calculateur de déphasage et toutes les formules sont dans l'onglet <b>Mémo</b>.</p></div>
<h3>1. Fléchage (toujours en premier)</h3>
<ul><li>Résistance (convention récepteur) : flèche de U <b>opposée</b> à la flèche de I.</li>
<li>Générateur : flèche de E du − vers le +, dans le <b>même sens</b> que I.</li></ul>
<h3>2. Nœuds et mailles</h3>
<ul><li>Nœud : ce qui arrive = ce qui part. Ex. en B : I<sub>R1</sub> = I<sub>R2</sub> + I<sub>R3</sub> ; en M : I<sub>R2</sub> + I<sub>R4</sub> = I<sub>R1</sub>.</li>
<li>Deux résistances l'une après l'autre sans nœud entre elles : <b>même courant</b> (I<sub>R3</sub> = I<sub>R4</sub>).</li>
<li>Maille : tour fermé. Si elle passe par le générateur, <b>E est dedans</b> : E = U<sub>R1</sub> + U<sub>R3</sub> + U<sub>R4</sub>.</li>
<li>Branches en parallèle : <b>même tension</b> (U<sub>R2</sub> = U<sub>R3</sub> + U<sub>R4</sub>).</li></ul>
<h3>3. Calculer une tension dans un circuit</h3>
<ol><li>Regrouper : série → on additionne ; parallèle → R1×R2/(R1+R2).</li>
<li>R<sub>éq</sub> totale → I = E / R<sub>éq</sub>.</li>
<li>Redescendre avec U = R × I (ou le diviseur de tension).</li></ol>
<h3>4. Lire l'oscilloscope</h3>
<ul><li>En bas de l'écran : <b>CH1 500 mV</b> = calibre voie 1 ; <b>CH2 200 mV</b> = calibre voie 2 ; <b>M 5,00 ms</b> = base de temps (par carreau).</li>
<li>T = carreaux d'une période × base de temps → f = 1/T. Vérifier avec la fréquence affichée (50 Hz → 20 ms).</li>
<li>Amplitude = carreaux du centre au sommet × calibre de <b>sa</b> voie. V<sub>PP</sub> = 2 × amplitude.</li>
<li>Déphasage : φ = Δt / T × 360, Δt entre deux points identiques ; courbe à droite = en retard.</li></ul>
<h3>5. RC et Bode</h3>
<ul><li>τ = RC ; f<sub>c</sub> = 1/(2πRC) ; G = 20 log(U<sub>s</sub>/U<sub>e</sub>) en dB.</li>
<li>À f<sub>c</sub> : G = −3 dB et φ = −45° (passe-bas) ou +45° (passe-haut).</li>
<li>Passe-bas (sortie sur C) : G ≈ 0 dB en basses fréquences, puis descend de 20 dB par décade. Passe-haut (sortie sur R) : l'inverse.</li>
<li>Bode : axe des fréquences en <b>échelle log</b> (1, 10, 100, 1 k…), une courbe de gain et une de phase.</li></ul>
<h3>6. Conversions</h3>
<ul><li>µ 10⁻⁶ · m 10⁻³ · k 10³ · M 10⁶ ; d (déci) 10⁻¹.</li>
<li>km/h → m/s : ÷ 3,6. Toujours donner l'unité SI et le nom de la grandeur (masse, longueur, temps…).</li></ul>
<h3>Les 5 pièges de la dernière fois</h3>
<ol><li>« M 5 ms » n'est pas la période, c'est la base de temps.</li>
<li>Ne pas prendre la valeur du déclenchement (−20,7 mV) comme mesure.</li>
<li>Oublier E dans une maille qui passe par le générateur.</li>
<li>Flèches de tension dans le mauvais sens.</li>
<li>Laisser une question vide : écrire au moins la formule rapporte des points.</li></ol>
"""})

M=[["Formulaire — contrôle Salamat",[
["U = R × I","loi d'Ohm : U en volts (V), R en ohms (Ω), I en ampères (A)","12 Ω × 2 A = 24 V"],
["Σ I arrivent = Σ I partent","loi des nœuds : à un point où se rejoignent 3 fils ou plus","IR1 = IR2 + IR3"],
["Σ U = 0 sur un tour","loi des mailles : on fait le tour d'une boucle ; si elle passe par le générateur, E y est","E = UR1 + UR3 + UR4"],
["Req = R1 + R2","résistances en série (même courant)","10 k + 14,5 k = 24,5 kΩ"],
["Req = R1×R2 / (R1+R2)","deux résistances en parallèle (même tension)","12×12/24 = 6 Ω"],
["U2 = E × R2 / (R1+R2)","diviseur de tension (sans charge)","15 × 100/120 = 12,5 V"],
["U = nb de carreaux × calibre","tension lue à l'oscilloscope ; calibre en V/div (ex. 500 mV/div)","2 div × 0,5 V = 1 V"],
["t = nb de carreaux × base de temps","durée lue à l'oscilloscope ; base de temps « M » en s/div","4 div × 5 ms = 20 ms"],
["Vpp = 2 × amplitude","crête à crête : du bas au haut de la courbe ; amplitude = du centre au sommet","amplitude 1 V → Vpp 2 V"],
["f = 1 / T","fréquence f en hertz (Hz), période T en secondes (s)","T = 20 ms → f = 50 Hz"],
["ω = 2π f","pulsation en rad/s","f = 50 Hz → ω ≈ 314 rad/s"],
["Ueff = Umax / √2","valeur efficace d'un sinus (ce qu'affiche le voltmètre en AC)","10 V → 7,07 V"],
["φ = Δt / T × 360","déphasage en degrés ; Δt = décalage entre deux points identiques ; à droite = en retard","5 ms / 20 ms × 360 = 90°"],
["φ = Δt / T × 2π","déphasage en radians","T/4 → π/2"],
["τ = R × C","constante de temps du circuit RC (s) ; 63 % de charge au bout de τ","1 kΩ × 1 µF = 1 ms"],
["fc = 1 / (2π R C)","fréquence de coupure du filtre RC","1 kΩ, 100 nF → 1,6 kHz"],
["G = 20 log(Us / Ue)","gain en décibels (dB), utilisé dans le diagramme de Bode ; à fc : −3 dB","Us = Ue/√2 → −3 dB"],
["RT = R0 [1 + α (θ − θ0)]","Pt100 : résistance qui augmente avec la température ; R0 = 100 Ω à 0 °C","30 °C → 111,55 Ω"],
["Vmes = Imes (2r + RT)","mesure 2 fils : la résistance r des fils fausse la mesure","r = 2 Ω → erreur ≈ 10 °C"],
["VRT = Vmes − 2 V2","mesure 3 fils : on retire la chute dans les fils (V2 = r × Imes)",""],
["µ = 10⁻⁶ · m = 10⁻³ · k = 10³ · M = 10⁶","préfixes ; km/h → m/s : diviser par 3,6","126,3 km/h = 35,08 m/s"]]]]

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

q("Une maille qui passe par le générateur :",["contient toujours E","ne contient jamais E","ne contient que E","n'existe pas"],"Ex. : E = UR1 + UR3 + UR4.")
q("Base de temps 5 ms/div, une période = 4 divisions. T =",["20 ms","5 ms","1,25 ms","4 ms"],"4 × 5 ms.")
q("126,3 km/h en m/s :",["35,08 m/s","454,7 m/s","126,3 m/s","3,5 m/s"],"On divise par 3,6.")
q("Mesure Pt100 à 3 fils : V_RT =",["V_mes − 2 V2","V_mes + 2 V2","V_mes − V2","2 V2"],"On enlève la chute dans les deux fils parcourus par le courant.")
E=[{"c":"Révision Salamat","t":"Lois de Kirchhoff","q":"E = 12 V. R1 = 2 kΩ en série avec (R2 = 3 kΩ ∥ R3 = 6 kΩ). Calculer le courant I1 dans R1, la tension U1, la tension U23 aux bornes du groupe parallèle, puis I2 et I3, et vérifier la loi des nœuds.",
"a":"R2 ∥ R3 = 3×6/(3+6) = <b>2 kΩ</b>. R<sub>éq</sub> = 2 + 2 = 4 kΩ → I1 = 12/4000 = <b>3 mA</b>. U1 = 2000 × 0,003 = <b>6 V</b>. Maille : U23 = 12 − 6 = <b>6 V</b>. I2 = 6/3000 = <b>2 mA</b>, I3 = 6/6000 = <b>1 mA</b>. Nœud : 3 = 2 + 1 ✓."},
{"c":"Révision Salamat","t":"Mesures à l'oscilloscope","q":"Réglages : 1 V/div et 0,2 ms/div. Le sinus fait 5 divisions crête à crête et une période occupe 5 divisions. Donner l'amplitude, T, f et la valeur efficace.",
"a":"Crête à crête 5 V → amplitude <b>2,5 V</b>. T = 5 × 0,2 = <b>1 ms</b> → f = <b>1 kHz</b>. U<sub>eff</sub> = 2,5/√2 ≈ <b>1,77 V</b>."},
{"c":"Révision Salamat","t":"Déphasage","q":"Sur l'écran, T = 8 divisions et le décalage entre les deux sinus est de 1 division (Y2 à droite de Y1). Calculer φ en degrés et en radians. Qui est en avance ?",
"a":"φ = 1/8 × 360 = <b>45°</b> = <b>π/4 rad</b>. Y2 est à droite : Y2 est <b>en retard</b> de 45° sur Y1 (φ = −45° pour Y2 si Y1 est la référence)."}]

out="/* Physique — révision de l'évaluation de A. Salamat */\n"
out+="PHYS_COURS.unshift(..."+json.dumps(C,ensure_ascii=False)+");\n"
out+="PHYS_MEMO.unshift(..."+json.dumps(M,ensure_ascii=False)+");\n"
out+="PHYS_QCM.push(..."+json.dumps(Q,ensure_ascii=False)+");\n"
out+="PHYS_EXOS.push(..."+json.dumps(E,ensure_ascii=False)+");\n"
open('data_rev.js','w').write(out);print('ok')
