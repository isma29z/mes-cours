# -*- coding: utf-8 -*-
import json
C=[]
def ch(t,h): C.append({"t":t,"h":h})
ch("Régime continu : grandeurs et unités", """
<p>En <b>régime continu</b>, les tensions et les courants sont <b>constants dans le temps</b> ; on les note en <b>majuscules</b> (U, I, V). Un circuit est en <b>régime permanent</b> quand le régime transitoire (la montée au démarrage) est terminé : c'est là qu'on lit les valeurs (ex. : le courant de chauffage I<sub>H</sub> fait un pic à t = 5 s puis se stabilise).</p>
<table><tr><th>Grandeur</th><th>Symbole</th><th>Unité</th><th>Se mesure avec</th></tr>
<tr><td>Tension</td><td>U ou V</td><td>volt (V)</td><td>voltmètre, en <b>dérivation</b> (en parallèle)</td></tr>
<tr><td>Intensité</td><td>I</td><td>ampère (A)</td><td>ampèremètre, en <b>série</b></td></tr>
<tr><td>Résistance</td><td>R</td><td>ohm (Ω)</td><td>ohmmètre, composant hors circuit</td></tr>
<tr><td>Puissance</td><td>P</td><td>watt (W)</td><td>wattmètre ou calcul</td></tr>
<tr><td>Énergie</td><td>W ou E</td><td>joule (J), ou Wh</td><td>calcul : W = P·Δt</td></tr>
<tr><td>Charge / capacité</td><td>Q ou C</td><td>coulomb (C = A·s), ou A·h</td><td>calcul : Q = I·Δt</td></tr>
<tr><td>Conductance</td><td>G = 1/R</td><td>siemens (S)</td><td>calcul</td></tr></table>
<h3>Préfixes à connaître par cœur</h3>
<p>G = 10<sup>9</sup>, M = 10<sup>6</sup>, k = 10<sup>3</sup>, m = 10<sup>−3</sup>, µ = 10<sup>−6</sup>, n = 10<sup>−9</sup>. Ex. : 22,12 kΩ = 22 120 Ω ; 2,53 mA = 2,53×10<sup>−3</sup> A ; 5 nA = 5×10<sup>−9</sup> A.</p>
<h3>Conversions de temps et d'énergie</h3>
<p>10 min = 600 s ; 1 h = 3 600 s ; 1 Wh = 3 600 J ; 1 kWh = 3,6×10<sup>6</sup> J ; 1 MWh = 1 000 kWh. Une capacité de batterie en <b>mA·h</b> se convertit en coulombs : 4 352 mA·h = 4,352 A × 3 600 s = 15 667 C.</p>
<h3>Notation scientifique et chiffres significatifs</h3>
<p>Un nombre entre 1 et 10 multiplié par une puissance de 10 : 0,285 W = 2,85×10<sup>−1</sup> W ; 89 Ω = 8,9×10<sup>1</sup> Ω. Garde autant de chiffres significatifs que les données (souvent 3), et écris <b>toujours l'unité</b>.</p>
""")
ch("Conventions récepteur / générateur et loi d'Ohm", """
<ul><li><b>Convention récepteur</b> : flèches de tension et de courant <b>en sens opposés</b>. Si P = U·I &gt; 0, le dipôle <b>reçoit</b> de la puissance.</li>
<li><b>Convention générateur</b> : les deux flèches <b>dans le même sens</b>. Si P = U·I &gt; 0, le dipôle <b>fournit</b> de la puissance.</li></ul>
<p>Une résistance est <b>toujours un récepteur</b> : elle transforme l'énergie électrique en chaleur (<b>effet Joule</b>). Une source se dessine en convention générateur.</p>
<p class="note">À rédiger : « Les flèches de V<sub>H</sub> et de I<sub>H</sub> sont de sens opposés, donc R<sub>H</sub> est en convention récepteur. »</p>
<h3>Loi d'Ohm</h3>
<pre class="cmd">U = R · I    ⇔    I = U / R    ⇔    R = U / I</pre>
<p>Valable pour une résistance en convention récepteur. Si une flèche est inversée (convention générateur), on écrit U = −R·I. <b>Vérifie toujours les flèches</b> avant d'appliquer la loi.</p>
<h3>Mesurer U et I (schéma demandé en TD)</h3>
<p>L'<b>ampèremètre</b> se branche <b>en série</b> (le courant doit le traverser), le <b>voltmètre en parallèle</b> (en dérivation) aux bornes du dipôle. Pour mesurer en convention récepteur, le courant entre par la borne <b>A</b> (ou mA) de l'ampèremètre et sort par <b>COM</b> ; le voltmètre a sa borne <b>V</b> du côté où arrive le courant et <b>COM</b> de l'autre côté.</p>
""")
ch("Puissance, énergie, charge", """
<table><tr><th>Grandeur</th><th>Formule</th><th>Unités</th></tr><tr><td>Puissance</td><td>P = U · I = R · I² = U² / R</td><td>P en W</td></tr><tr><td>Énergie</td><td>W = P · Δt</td><td>W en J si Δt en s ; en Wh si Δt en h</td></tr><tr><td>Charge</td><td>Q = I · Δt</td><td>Q en C (= A·s)</td></tr><tr><td>Nombre d'électrons</td><td>N = Q / e</td><td>e = 1,60×10⁻¹⁹ C</td></tr></table>
<ul><li>Énergie d'une batterie : W = E × C (tension × capacité). 4,5 A·h × 4,35 V = 19,6 Wh.</li>
<li><b>Autonomie</b> : Δt = C / I (C en mA·h et I en mA → Δt en h), ou Δt = W<sub>batterie</sub> / P.</li>
<li>Puissances de plusieurs appareils qui fonctionnent ensemble : elles <b>s'additionnent</b>. Énergie sur une journée : Σ P<sub>i</sub> × durée<sub>i</sub>.</li>
<li><b>Rendement / part utile</b> : si seulement 57 % de la puissance va aux interfaces réseau, la puissance totale vaut P<sub>réseau</sub> / 0,57.</li>
<li>Coût : énergie (en MWh ou kWh) × tarif (€/MWh).</li></ul>
<table><tr><th>On cherche</th><th>Formule</th><th>Exemple</th></tr><tr><td>Courant et résistance</td><td>I = P / E et R = E / I = E² / P</td><td>1,370 W / 4,35 V = 315 mA ; R = 13,8 Ω</td></tr><tr><td>Énergie d'une pile</td><td>W = U × C</td><td>1,5 V × 64 800 A·s = 9,72×10⁴ J</td></tr><tr><td>Piles en série</td><td>tensions et énergies s'additionnent</td><td>2 piles → 1,94×10⁵ J</td></tr><tr><td>Énergie par jour</td><td>W_jour = Σ P_i × t_i</td><td>2,5×4 + 1,2×2 + 0,8×5 + 0,5×1 = 16,9 Wh</td></tr><tr><td>Puissance moyenne</td><td>P_moy = W_jour / 24 h</td><td>puis durée = W_batterie / P_moy</td></tr><tr><td>Nombre de jours</td><td>W_disponible / W_jour</td><td>2 ans = 730 jours</td></tr><tr><td>Coût total</td><td>W_un × nombre × jours × tarif</td><td>19,6 Wh × 1 500 × 150 j = 4,40 MWh × 370 €/MWh</td></tr></table>
<p><b>Heures décimales → h min</b> : 13,82 h = 13 h + 0,82 × 60 = 13 h 49 min.</p>
<p><b>Tableau d'énergie par mode</b> (flamme d'avion) : pour chaque ligne P = U·I puis W = P·Δt (Δt en s) ; l'énergie sur 10 min est la somme des lignes, puis × le nombre de messages par jour.</p>
<p class="note">Erreur classique : oublier de convertir les mA·h en A·s avant de calculer un nombre d'électrons, ou les minutes en secondes avant W = P·Δt.</p>
""")
ch("Associations de résistances", """
<p><b>En série</b> (même courant, un seul chemin) : les résistances s'additionnent.</p>
<pre class="cmd">R_eq = R1 + R2 + … + Rn</pre>
<p><b>En parallèle</b> (mêmes deux nœuds, même tension) : les conductances s'additionnent.</p>
<table><tr><th>Cas</th><th>Formule</th></tr><tr><td>Cas général</td><td>1/R_eq = 1/R1 + 1/R2 + … + 1/Rn</td></tr><tr><td>Deux résistances</td><td>R_eq = R1·R2 / (R1 + R2) (produit sur somme)</td></tr><tr><td>n résistances identiques R</td><td>R_eq = R / n</td></tr></table>
<pre class="cmd">R + (R ∥ R) = R + R/2 = 3R/2
trois en parallèle R2, R1, R1 : R_eq = R1·R2 / (R1 + 2R2)</pre>
<p>« ER uniquement » = donner seulement l'<b>expression littérale</b> (avec des lettres).</p>
<p class="note">Vérification : en série, R<sub>eq</sub> est plus grande que la plus grande ; en parallèle, plus petite que la plus petite. Sinon il y a une erreur.</p>
<p><b>Reconnaître le montage</b> : deux dipôles sont en série s'ils partagent un nœud où rien d'autre n'est connecté ; en parallèle s'ils sont reliés aux <b>deux mêmes nœuds</b>. Pour un montage mixte, on réduit d'abord le groupe le plus éloigné de la source.</p>
""")
ch("Lois de Kirchhoff, diviseurs", """
<ul><li><b>Loi des nœuds</b> : Σ I entrants = Σ I sortants.</li>
<li><b>Loi des mailles</b> : dans une maille fermée, la somme algébrique des tensions est nulle (+ si la flèche suit le sens de parcours choisi, − sinon). Conséquence : deux branches en parallèle ont la même tension ; en série, les tensions s'ajoutent (E = U<sub>1</sub> + U<sub>2</sub>).</li></ul>
<h3>Diviseur de tension</h3>
<p>Deux résistances en série sous une tension E, sans rien branché en sortie :</p>
<pre class="cmd">U2 = E · R2 / (R1 + R2)</pre>
<p>On prend la résistance aux bornes de laquelle on veut la tension au <b>numérateur</b>. Capteur de gaz : V<sub>RL</sub> = V<sub>C</sub>·R<sub>L</sub>/(R<sub>S</sub>+R<sub>L</sub>) = V<sub>C</sub>/(1 + R<sub>S</sub>/R<sub>L</sub>) (on divise haut et bas par R<sub>L</sub>). Photorésistance : v<sub>e</sub> = V<sub>CC</sub>·R<sub>1</sub>/(R<sub>1</sub>+R<sub>LDR</sub>).</p>
<p>Pour isoler R<sub>1</sub> : v<sub>e</sub>R<sub>1</sub> + v<sub>e</sub>R<sub>LDR</sub> = V<sub>CC</sub>R<sub>1</sub> → <b>R<sub>1</sub> = v<sub>e</sub>·R<sub>LDR</sub>/(V<sub>CC</sub> − v<sub>e</sub>)</b>.</p>
<h3>Diviseur de courant</h3>
<table><tr><th>Courant</th><th>Formule</th></tr><tr><td>Dans R1</td><td>I1 = I · R2 / (R1 + R2)</td></tr><tr><td>Dans R2</td><td>I2 = I · R1 / (R1 + R2)</td></tr></table>
<p>Le courant se partage <b>inversement</b> aux résistances : le plus gros courant passe dans la plus petite résistance (attention, c'est l'<b>autre</b> résistance au numérateur).</p>
<h3>Méthode : courant débité par le générateur</h3>
<ol><li>Repérer les groupes série et parallèle, en partant du plus éloigné de la source.</li><li>Remplacer chaque groupe par sa résistance équivalente.</li><li>Obtenir R<sub>e</sub> totale vue par la source.</li><li>I<sub>G</sub> = E / R<sub>e</sub>.</li><li>Revenir en arrière avec les diviseurs ou Kirchhoff.</li></ol>
<h3>Remonter un circuit quand on connaît E et I</h3>
<pre class="cmd">U1 = R1·I   →   U2 = E − U1 (mailles)   →   I2 = U2/R2   →   I3 = I − I2 (nœuds)   →   R = U2/I3</pre>
""")
ch("Générateur réel (modèle de Thévenin)", """
<p>Une batterie réelle n'est pas idéale : sa tension baisse quand elle débite. On la modélise par un <b>générateur idéal E<sub>th</sub></b> (tension à vide) en série avec une <b>résistance interne R<sub>th</sub></b>.</p>
<pre class="cmd">U = E_th − R_th · I            (caractéristique : droite décroissante)</pre>
<ul><li><b>E<sub>th</sub></b> = ordonnée à l'origine (U quand I = 0, « à vide »).</li>
<li><b>R<sub>th</sub></b> = −pente = (U<sub>1</sub> − U<sub>2</sub>) / (I<sub>2</sub> − I<sub>1</sub>), lue sur deux points éloignés de la droite.</li>
<li>Branchée sur une charge R : I = E<sub>th</sub>/(R<sub>th</sub>+R) et U = E<sub>th</sub>·R/(R+R<sub>th</sub>) (diviseur de tension).</li>
<li>Puissance imposée à la charge : nouvelle intensité <b>I = P / U</b>, puis autonomie C / I.</li>
<li>Si R<sub>th</sub> augmente (vieillissement) : U baisse, il faut plus de courant pour la même puissance, les pertes R<sub>th</sub>·I² augmentent (échauffement), l'autonomie diminue.</li></ul>
""")
ch("Capteurs résistifs et graphes logarithmiques", """
<p>Un <b>capteur résistif</b> voit sa résistance varier avec une grandeur physique : la photorésistance (LDR) avec l'éclairement (R baisse quand la lumière augmente), le capteur de gaz (R<sub>S</sub> baisse quand la concentration augmente). On le place dans un <b>pont diviseur</b> pour transformer la variation de résistance en <b>variation de tension</b>, que lit le CAN d'un microcontrôleur.</p>
<ul><li>Capteur de gaz : plus la concentration en H<sub>2</sub> monte, plus R<sub>S</sub>/R<sub>L</sub> baisse, donc V<sub>RL</sub> = V<sub>C</sub>/(1 + R<sub>S</sub>/R<sub>L</sub>) <b>monte</b> : un seuil de tension déclenche l'alarme.</li>
<li>Le chauffage (V<sub>H</sub>, I<sub>H</sub>, R<sub>H</sub>) est un circuit à part.</li>
<li>ppm = parties par million : 1 % = 10 000 ppm, donc 0,4 % = 4 000 ppm.</li></ul>
<h3>Lire un graphe en échelle logarithmique</h3>
<p>Les repères 10, 100, 1 000… sont régulièrement espacés : chaque intervalle est une <b>décade</b> (facteur 10).</p>
<ol><li>Pour 2 000 ppm, place-toi entre 1 000 et 10 000, <b>pas au milieu</b> : 2 est à environ 30 % de la décade (log 2 ≈ 0,30), 3 à 48 %, 5 à 70 %.</li><li>Monte jusqu'à la bonne courbe, puis va horizontalement vers l'axe.</li><li>Lis la valeur avec la même logique.</li><li>Donne une valeur approchée (≈).</li></ol>
<h3>Les 6 réflexes à chaque exercice</h3>
<ol><li><b>Formule littérale d'abord</b>, puis valeurs avec unités, puis résultat avec unité.</li><li><b>Convertir avant de calculer</b> : kΩ → Ω, mA → A, min → s, mA·h → A·s.</li><li><b>Vérifier l'ordre de grandeur</b>.</li><li><b>Justifier la convention</b> par le sens des flèches.</li><li><b>Arrondir à la fin</b>.</li><li><b>Conclure</b> par une phrase.</li></ol>
""")

M=[["Formulaire — régime continu",[
 ["U = R·I","loi d'Ohm (convention récepteur)",""],["P = U·I = R·I² = U²/R","puissance (W)",""],["W = P·Δt","énergie (J si Δt en s, Wh si Δt en h)",""],["Q = I·Δt","charge (C = A·s)",""],["N = Q / 1,60×10⁻¹⁹","nombre d'électrons",""],["Δt = C / I","autonomie d'une batterie",""],
 ["R_eq = R1 + R2","série",""],["R_eq = R1·R2/(R1+R2)","parallèle (2 résistances)",""],["1/R_eq = Σ 1/Ri","parallèle (n résistances)",""],
 ["U2 = E·R2/(R1+R2)","diviseur de tension",""],["I1 = I·R2/(R1+R2)","diviseur de courant",""],["I_G = E/R_e","courant du générateur",""],
 ["U = E_th − R_th·I","générateur réel",""],["V_RL = V_C/(1 + R_S/R_L)","capteur de gaz",""]]],
 ["Unités et conversions",[["k, M, G","10³, 10⁶, 10⁹",""],["m, µ, n","10⁻³, 10⁻⁶, 10⁻⁹",""],["1 h","3 600 s",""],["1 Wh","3 600 J",""],["1 kWh","3,6×10⁶ J",""],["1 A·h","3 600 C",""],["1 %","10 000 ppm",""]]]]

Q=[]
def q(c,t,o,e): Q.append({"c":c,"q":t,"o":o,"e":e})
G="Bases"
q(G,"En régime continu permanent, tension et courant sont :",["constants","sinusoïdaux","croissants","nuls"],"Notés en majuscules U, I.")
q(G,"L'unité de la résistance :",["l'ohm (Ω)","le siemens (S)","le watt (W)","le volt (V)"],"La conductance G = 1/R est en siemens.")
q(G,"Un ampèremètre se branche :",["en série","en parallèle","aux bornes du générateur seulement","n'importe comment"],"Le courant doit le traverser.")
q(G,"Un voltmètre se branche :",["en parallèle (dérivation)","en série","à la place de la résistance","sur la borne COM seulement"],"Aux bornes du dipôle.")
q(G,"2,53 mA vaut :",["2,53×10⁻³ A","2,53×10³ A","2,53×10⁻⁶ A","253 A"],"m = 10⁻³.")
q(G,"22,12 kΩ vaut :",["2,212×10⁴ Ω","2,212×10³ Ω","22,12×10⁻³ Ω","2,212×10⁵ Ω"],"22 120 Ω.")
q(G,"µ vaut :",["10⁻⁶","10⁻³","10⁻⁹","10⁶"],"micro.")
q(G,"10 min en secondes :",["600 s","100 s","60 s","1 000 s"],"Toujours convertir avant W = P·Δt.")
q(G,"1 kWh vaut :",["3,6×10⁶ J","3 600 J","1 000 J","3,6×10⁹ J"],"1 000 W × 3 600 s.")
q(G,"0,4 % en ppm :",["4 000 ppm","400 ppm","40 ppm","40 000 ppm"],"1 % = 10 000 ppm.")
G="Conventions"
q(G,"Convention récepteur : les flèches U et I sont :",["en sens opposés","dans le même sens","perpendiculaires","sans importance"],"Générateur = même sens.")
q(G,"Une résistance est :",["toujours un récepteur","toujours un générateur","récepteur ou générateur selon le circuit","ni l'un ni l'autre"],"Effet Joule.")
q(G,"En convention générateur, P = U·I > 0 signifie :",["le dipôle fournit de la puissance","le dipôle reçoit de la puissance","le dipôle est éteint","erreur"],"")
q(G,"Si la flèche de U d'une résistance est dans le même sens que I :",["U = −R·I","U = R·I","U = R/I","U = 0"],"Convention générateur.")
G="Ohm & puissance"
q(G,"R = 10 kΩ, I = 2 mA : U =",["20 V","5 V","0,2 V","20 mV"],"10⁴ × 2×10⁻³.")
q(G,"U = 12 V, R = 4 Ω : P =",["36 W","3 W","48 W","16 W"],"U²/R.")
q(G,"P = 5 V × 0,042 A =",["0,21 W","2,1 W","0,021 W","210 W"],"2,1×10⁻¹ W.")
q(G,"Énergie de 0,21 W pendant 10 min :",["126 J","2,1 J","12,6 J","1 260 J"],"0,21 × 600.")
q(G,"Une batterie 4 352 mA·h contient une charge de :",["1,57×10⁴ C","4 352 C","4,352 C","2,72×10¹⁹ C"],"4,352 × 3 600.")
q(G,"Nombre d'électrons pour Q = 1 C :",["6,25×10¹⁸","1,6×10⁻¹⁹","1,6×10¹⁹","6,25×10⁻¹⁸"],"1/1,6×10⁻¹⁹.")
q(G,"Autonomie : C = 4 000 mA·h, I = 200 mA :",["20 h","0,05 h","800 h","2 h"],"C/I.")
q(G,"Énergie d'une batterie 4 A·h sous 3,7 V :",["14,8 Wh","1,08 Wh","7,7 Wh","148 Wh"],"E × C.")
q(G,"Des appareils allumés en même temps : leurs puissances",["s'additionnent","se multiplient","se moyennent","s'annulent"],"")
G="Associations"
q(G,"10 kΩ et 22 kΩ en série :",["32 kΩ","6,88 kΩ","12 kΩ","220 kΩ"],"")
q(G,"10 kΩ et 22 kΩ en parallèle :",["6,88 kΩ","32 kΩ","16 kΩ","11 kΩ"],"Produit sur somme.")
q(G,"Trois résistances identiques R en parallèle :",["R/3","3R","R","R/9"],"R/n.")
q(G,"En parallèle, R_eq est :",["plus petite que la plus petite","plus grande que la plus grande","égale à la moyenne","égale à la somme"],"")
q(G,"Deux dipôles en parallèle ont en commun :",["la même tension","le même courant","la même résistance","la même puissance"],"Mêmes deux nœuds.")
q(G,"Deux dipôles en série ont en commun :",["le même courant","la même tension","la même résistance","rien"],"")
q(G,"R + (R ∥ R) vaut :",["1,5 R","2 R","R/2","3 R"],"R + R/2.")
G="Kirchhoff & diviseurs"
q(G,"Loi des nœuds :",["Σ I entrants = Σ I sortants","Σ U = 0","U = R·I","P = U·I"],"")
q(G,"Loi des mailles :",["somme algébrique des tensions d'une maille = 0","somme des courants = 0","U = E","R_eq = ΣR"],"")
q(G,"Diviseur de tension : U2 =",["E·R2/(R1+R2)","E·R1/(R1+R2)","E·(R1+R2)/R2","E/R2"],"Résistance de sortie au numérateur.")
q(G,"Diviseur de courant : I1 =",["I·R2/(R1+R2)","I·R1/(R1+R2)","I·(R1+R2)/R1","I/R1"],"L'autre résistance au numérateur.")
q(G,"E = 90,5 V et U1 = 55,96 V en série avec le reste : U2 =",["34,5 V","146 V","55,96 V","90,5 V"],"Maille : U2 = E − U1.")
q(G,"V_RL = V_C·R_L/(R_S+R_L) s'écrit aussi :",["V_C/(1 + R_S/R_L)","V_C/(1 + R_L/R_S)","V_C·R_S/R_L","V_C − R_S"],"On divise par R_L.")
q(G,"Le plus gros courant d'un diviseur passe dans :",["la plus petite résistance","la plus grande résistance","les deux autant","aucune"],"")
G="Générateur réel"
q(G,"Caractéristique d'un générateur réel :",["U = E_th − R_th·I","U = E_th + R_th·I","U = R_th·I","U = E_th"],"Droite décroissante.")
q(G,"E_th se lit :",["à I = 0 (tension à vide)","à U = 0","à la pente","au milieu"],"Ordonnée à l'origine.")
q(G,"R_th se lit :",["avec la pente de la droite","à I = 0","à U = 0","sur l'axe des abscisses"],"−ΔU/ΔI.")
q(G,"Si R_th augmente, la tension U délivrée :",["diminue","augmente","ne change pas","s'annule"],"Chute R_th·I plus grande.")
G="Capteurs & graphes"
q(G,"Quand la concentration en H₂ monte, R_S/R_L :",["baisse","monte","reste constant","s'annule"],"La courbe descend.")
q(G,"Quand R_S/R_L baisse, V_RL :",["monte","baisse","reste à 5 V","s'annule"],"V_C/(1+R_S/R_L).")
q(G,"Sur une échelle log, 2 000 est placé entre 1 000 et 10 000 :",["à environ 30 % de la décade","au milieu","à 20 %","à 2 %"],"log 2 ≈ 0,30.")
q(G,"Une photorésistance éclairée davantage :",["voit sa résistance diminuer","voit sa résistance augmenter","produit de la tension","ne change pas"],"")
q(G,"Le régime permanent se lit sur la courbe :",["après la stabilisation","au pic","à t = 0","au démarrage"],"")

E=[]
def ex(t,qq,a): E.append({"c":"TD régime continu","t":t,"q":qq,"a":a})
ex("TD Ex. 01 — Résistances équivalentes","R<sub>1</sub> = 10,0 kΩ ; R<sub>2</sub> = 22,0 kΩ ; R<sub>3</sub> = 4,70 kΩ. A : R<sub>1</sub> ∥ R<sub>2</sub>. B : R<sub>1</sub> + R<sub>3</sub>. C : R<sub>1</sub> en série avec (R<sub>1</sub> ∥ R<sub>1</sub>), expression littérale. D : R<sub>2</sub>, R<sub>1</sub>, R<sub>1</sub> en parallèle entre les deux mêmes nœuds, expression littérale.",
"<b>A</b> : R<sub>eq</sub> = R<sub>1</sub>R<sub>2</sub>/(R<sub>1</sub>+R<sub>2</sub>) = 10,0×22,0/32,0 = <b>6,88 kΩ</b> (plus petit que 10 kΩ ✓).<br><b>B</b> : R<sub>eq</sub> = R<sub>1</sub> + R<sub>3</sub> = <b>14,7 kΩ</b>.<br><b>C</b> : R<sub>1</sub> ∥ R<sub>1</sub> = R<sub>1</sub>/2, donc R<sub>eq</sub> = R<sub>1</sub> + R<sub>1</sub>/2 = <b>3R<sub>1</sub>/2</b> (= 15,0 kΩ).<br><b>D</b> : 1/R<sub>eq</sub> = 1/R<sub>2</sub> + 2/R<sub>1</sub> → <b>R<sub>eq</sub> = R<sub>1</sub>R<sub>2</sub>/(R<sub>1</sub> + 2R<sub>2</sub>)</b> (= 4,07 kΩ). <i>Si sur ton schéma la résistance du milieu est partagée entre deux boucles, vérifie avec ton prof : la lecture la plus probable est trois branches en parallèle.</i>")
ex("TD Ex. 02 — Kirchhoff et loi d'Ohm","E = 90,5 V, I = 2,53 mA, R<sub>1</sub> = 22,12 kΩ en série avec un groupe (R<sub>2</sub> ∥ [R<sub>3</sub> + R<sub>3</sub>]). R<sub>2</sub> = 30,51 kΩ. 1) Flécher U<sub>1</sub>. 2) U<sub>1</sub>. 3) U<sub>2</sub>. 4) I<sub>2</sub>. 5) R<sub>3</sub>.",
"1) Convention récepteur : flèche de U<sub>1</sub> <b>opposée</b> à I (I va vers la droite dans R<sub>1</sub>, donc U<sub>1</sub> pointe vers la gauche).<br>2) U<sub>1</sub> = R<sub>1</sub>·I = 22,12×10<sup>3</sup> × 2,53×10<sup>−3</sup> = <b>5,60×10<sup>1</sup> V</b> (55,96 V).<br>3) Loi des mailles : E = U<sub>1</sub> + U<sub>2</sub> → U<sub>2</sub> = 90,5 − 55,96 = <b>3,45×10<sup>1</sup> V</b>.<br>4) I<sub>2</sub> = U<sub>2</sub>/R<sub>2</sub> = 34,54/30,51×10<sup>3</sup> = <b>1,13×10<sup>−3</sup> A</b>.<br>5) Loi des nœuds : I<sub>3</sub> = I − I<sub>2</sub> = 2,53 − 1,13 = 1,40 mA dans la branche des deux R<sub>3</sub>, sous la même tension U<sub>2</sub> : 2R<sub>3</sub> = U<sub>2</sub>/I<sub>3</sub> = 34,54/1,398×10<sup>−3</sup> = 24,7 kΩ → <b>R<sub>3</sub> = 1,24×10<sup>1</sup> kΩ</b>.")
ex("TD Ex. 03 — Carte de contrôle de luminosité","Pont diviseur : R<sub>LDR</sub> en haut, R<sub>1</sub> en bas, v<sub>e</sub> aux bornes de R<sub>1</sub>, alimentation V<sub>CC</sub>. 1) v<sub>e</sub> littérale. 2) R<sub>1</sub> littérale. 3) Lire v<sub>e</sub> et R<sub>LDR</sub> à 30 lux. 4) R<sub>1</sub> pour V<sub>CC</sub> = 5,0 V et 30 lux.",
"1) Diviseur de tension : <b>v<sub>e</sub> = V<sub>CC</sub> · R<sub>1</sub>/(R<sub>1</sub> + R<sub>LDR</sub>)</b>.<br>2) v<sub>e</sub>(R<sub>1</sub> + R<sub>LDR</sub>) = V<sub>CC</sub>R<sub>1</sub> → R<sub>1</sub>(V<sub>CC</sub> − v<sub>e</sub>) = v<sub>e</sub>R<sub>LDR</sub> → <b>R<sub>1</sub> = v<sub>e</sub>·R<sub>LDR</sub>/(V<sub>CC</sub> − v<sub>e</sub>)</b>.<br>3) 30 lux est à 48 % de la décade 10–100 (log 3 ≈ 0,48). Sur la courbe v<sub>e</sub>(E) : <b>v<sub>e</sub> ≈ 1,9 V</b>. Sur la droite R<sub>LDR</sub>(E) : <b>R<sub>LDR</sub> ≈ 1×10<sup>4</sup> Ω</b>. (Lectures graphiques : ±0,1 V et ±20 %.)<br>4) R<sub>1</sub> = 1,9 × 1,0×10<sup>4</sup>/(5,0 − 1,9) ≈ <b>6×10<sup>3</sup> Ω</b> (≈ 6,1 kΩ ; une valeur normalisée proche : 6,2 kΩ).")
ex("TD Ex. 04 — Interfaces réseau du smartphone (Q1 à Q6)","Bluetooth 70,0 mW, Wi-Fi 400 mW, 4G 900 mW. Batterie idéale C = 4 352 mA·h, E = 4,35 V. 1) N électrons. 2) Schéma de mesure. 3) I (mA). 4) R. 5) Autonomie. 6) Autonomie réelle si 57 % de la puissance va aux interfaces.",
"1) Q = C = 4,352 A × 3 600 s = 1,567×10<sup>4</sup> C ; N = Q/|q| = 1,567×10<sup>4</sup>/1,60×10<sup>−19</sup> = <b>9,79×10<sup>22</sup> électrons</b>. <i>Sur ta copie tu as écrit 2,72×10<sup>19</sup> : les mA·h n'ont pas été convertis en A·s (et il faut prendre la valeur absolue de q).</i><br>2) Batterie E branchée sur R ; <b>ampèremètre en série</b> (courant entrant par A, sortant par COM) ; <b>voltmètre en parallèle</b> sur R ; flèche U opposée à I (récepteur). Les trois interfaces sont modélisées par <b>une seule</b> résistance R, pas trois blocs.<br>3) Les puissances s'additionnent : P = 70 + 400 + 900 = 1 370 mW = 1,370 W. I = P/E = 1,370/4,35 = <b>3,15×10<sup>2</sup> mA</b>. <i>Il fallait le courant total, pas un courant par interface.</i><br>4) R = E/I = 4,35/0,3149 = <b>1,38×10<sup>1</sup> Ω</b> (ou E²/P).<br>5) Δt = C/I = 4 352/314,9 = 13,82 h = <b>13 h 49 min</b>.<br>6) P<sub>totale</sub> = 1,370/0,57 = 2,40 W → I = 2,40/4,35 = 552 mA → Δt = 4 352/552 = 7,88 h = <b>7 h 53 min</b>.")
ex("TD Ex. 04 — Batterie réelle (Q7 à Q14)","Caractéristique U = f(I) : U ≈ 4,35 V à I = 0 et ≈ 4,31 V vers 0,45 A. Batterie réelle (E<sub>th</sub>, R<sub>th</sub>) branchée sur R.",
"7) E<sub>th</sub> = U à I = 0 = <b>4,35 V</b>. R<sub>th</sub> = −pente ≈ (4,35 − 4,31)/(0,45 − 0) ≈ <b>9×10<sup>−2</sup> Ω</b> (lecture graphique, à préciser selon ta courbe).<br>8) <b>U = 4,35 − 0,09·I</b>.<br>9) Flèche de U aux bornes de R <b>opposée</b> au sens de I (récepteur).<br>10) Diviseur : <b>U = E<sub>th</sub>·R/(R + R<sub>th</sub>)</b>.<br>11) U = 4,35 × 13,8/(13,8 + 0,09) = <b>4,32 V</b>.<br>12) I = P/U = 1,370/4,32 = <b>3,17×10<sup>2</sup> mA</b>.<br>13) Δt = 4 352/317 = 13,7 h = <b>13 h 44 min</b>.<br>14) Si R<sub>th</sub> augmente, la chute R<sub>th</sub>·I augmente donc <b>U diminue</b>. Pour garder P = 1,370 W, I = P/U <b>augmente</b> ; les pertes par effet Joule dans la batterie R<sub>th</sub>·I² augmentent (elle chauffe) ; l'autonomie C/I <b>diminue</b>.")
ex("TD Ex. 05 — « Monsieur, je peux charger mon téléphone ? »","C = 4 500 mA·h, E = 4,35 V, 1 500 apprenants, 370 €/MWh, une recharge par jour pendant 30 semaines.",
"Énergie d'une recharge : W = E·C = 4,35 × 4,5 = 19,6 Wh. Par jour : 19,6 × 1 500 = 2,94×10<sup>4</sup> Wh = 29,4 kWh. Sur 30 semaines de <b>5 jours de cours</b> = 150 jours : 4,40×10<sup>3</sup> kWh = 4,40 MWh. Coût = 4,40 × 370 ≈ <b>1,6×10<sup>3</sup> €</b> (≈ 1 630 €). <i>Si on compte 7 jours par semaine (210 jours) : 6,17 MWh, soit ≈ 2 280 €. Précise ton hypothèse.</i>")
ex("TD Ex. 06 — Concentration de dihydrogène (SNEC 2021)","Seuil 0,4 %. V<sub>C</sub> = V<sub>H</sub> = 5 V. Figure 2 : I<sub>H</sub>(t).",
"1) 1 % = 10 000 ppm → <b>S<sub>H</sub> = 4 000 ppm</b>.<br>2) En régime permanent (après le pic à 5 s) : <b>I<sub>H</sub> ≈ 42 mA</b> (palier juste au-dessus de 40 mA).<br>3) Flèches V<sub>H</sub> et I<sub>H</sub> de sens opposés → <b>convention récepteur</b>.<br>4) P<sub>H</sub> = V<sub>H</sub>·I<sub>H</sub> = 5 × 0,042 = <b>2,1×10<sup>−1</sup> W</b>.<br>5) W = P·Δt = 0,21 × 600 = <b>1,26×10<sup>2</sup> J</b>.<br>6) R<sub>H</sub> = V<sub>H</sub>/I<sub>H</sub> = 5/0,042 = <b>1,19×10<sup>2</sup> Ω</b>.<br>7) <b>V<sub>RL</sub> = V<sub>C</sub>·R<sub>L</sub>/(R<sub>S</sub> + R<sub>L</sub>) = V<sub>C</sub>/(1 + R<sub>S</sub>/R<sub>L</sub>)</b>.<br>8) Courbe dihydrogène à 4 000 ppm (60 % de la décade 1 000–10 000) : <b>R<sub>S</sub>/R<sub>L</sub> ≈ 0,2</b>.<br>9) V<sub>RL_seuil</sub> = 5/(1 + 0,2) ≈ <b>4,2 V</b>.")
ex("TD Ex. 07 — Autonomie de la flamme d'un avion (SNIR 2019)","Alimentation 3 V. Puissances manquantes : modem Sigfox économique (5 nA) et capteur d'humidité actif (22 µA). Puis E<sub>1</sub>, E<sub>2</sub> (140 messages/jour) et autonomie avec 2 piles 1,5 V / 64 800 A·s en série.",
"1) P = U·I : Sigfox éco : 3 × 5×10<sup>−9</sup> = <b>1,5×10<sup>−8</sup> W</b> (15 nW) ; humidité actif : 3 × 22×10<sup>−6</sup> = <b>6,6×10<sup>−5</sup> W</b> (66 µW). Vérif. : 66 µW × 10 s = 6,6×10<sup>−4</sup> J ✓.<br>2) E<sub>1</sub> = 0,23 + 0,087 + 0,6 + 8,91×10<sup>−6</sup> + 0,375 + 0,015 + 6,6×10<sup>−4</sup> + 0,002 ≈ <b>1,3 J</b>.<br>3) E<sub>2</sub> = 140 × 1,31 ≈ <b>1,8×10<sup>2</sup> J</b> par jour.<br>4) E<sub>pile</sub> = 1,5 × 64 800 = 9,72×10<sup>4</sup> J ; deux piles : 1,94×10<sup>5</sup> J. Durée = 1,94×10<sup>5</sup>/1,83×10<sup>2</sup> ≈ <b>1,06×10<sup>3</sup> jours ≈ 2,9 ans</b> &gt; 2 ans (730 jours) : <b>exigence respectée</b>.")
ex("TD Ex. 08 — Autonomie d'un smartphone","Écran 2,5 W × 4 h, processeur 1,2 W × 2 h, Wi-Fi 0,8 W × 5 h, haut-parleur 0,5 W × 1 h par jour. Batterie 4 000 mA·h, 3,7 V. Cahier des charges : plus de 20 h.",
"1) Énergie de la batterie : W = 3,7 × 4,0 = 14,8 Wh. Énergie consommée par jour : 2,5×4 + 1,2×2 + 0,8×5 + 0,5×1 = 10 + 2,4 + 4 + 0,5 = 16,9 Wh, soit une puissance moyenne de 16,9/24 = 0,704 W. Durée = 14,8/0,704 = <b>21,0 h</b>.<br>2) 21 h &gt; 20 h : <b>le cahier des charges est validé</b> (de justesse). <i>Si tous les composants fonctionnaient en même temps en continu (P = 5,0 W), la durée ne serait que de 14,8/5,0 = 3,0 h.</i>")

P=[]
def p(a,b): P.append({"q":a,"a":b})
p("Ampèremètre en série ou en parallèle ?","En <b>série</b>. Le voltmètre en parallèle.")
p("Convention récepteur ?","Flèches U et I en <b>sens opposés</b>.")
p("mA·h dans un calcul d'électrons ?","Convertir d'abord en A·s : 4 352 mA·h = 4,352 A × 3 600 s = 15 667 C.")
p("Δt en minutes dans W = P·Δt ?","Non : en <b>secondes</b> pour des joules.")
p("Diviseur de courant : quelle résistance au numérateur ?","L'<b>autre</b> résistance que celle traversée par le courant cherché.")
p("Parallèle : R_eq plus grande ?","Non, toujours <b>plus petite</b> que la plus petite.")
p("Où lire une valeur sur une courbe de démarrage ?","En <b>régime permanent</b>, après stabilisation, pas au pic.")
p("2 000 au milieu de la décade log ?","Non, à environ 30 % (log 2 ≈ 0,30).")
p("Plusieurs interfaces dans un appareil : un courant chacune ?","Les puissances s'additionnent : on calcule le courant <b>total</b>.")
p("Signe de la charge de l'électron dans N = Q/q ?","Prendre la <b>valeur absolue</b> : N est positif.")

D=[{"p":"Exercice 1 — Résistances et Kirchhoff (8 pts)","q":[
 ["Calculer R1 ∥ R2 avec R1 = 4,7 kΩ et R2 = 10 kΩ.","2","4,7×10/14,7 = 3,20 kΩ."],
 ["Un générateur E = 12 V alimente R1 = 1,0 kΩ en série avec (R2 = 2,2 kΩ ∥ R3 = 3,3 kΩ). Calculer I_G.","3","R2∥R3 = 1,32 kΩ ; R_e = 2,32 kΩ ; I_G = 12/2 320 = 5,17 mA."],
 ["En déduire U1 et la tension du groupe parallèle.","3","U1 = 1 000 × 5,17×10⁻³ = 5,17 V ; U = 12 − 5,17 = 6,83 V."]]},
 {"p":"Exercice 2 — Puissance et autonomie (6 pts)","q":[
 ["Une lampe 3,0 W sous 6,0 V : courant et résistance ?","2","I = 0,50 A ; R = 12 Ω."],
 ["Énergie consommée en 2 h 30 en J et en Wh.","2","7,5 Wh = 2,7×10⁴ J."],
 ["Batterie 2 000 mA·h : autonomie ?","2","2 000/500 = 4,0 h."]]},
 {"p":"Exercice 3 — Capteur et générateur réel (6 pts)","q":[
 ["Donner V_RL en fonction de V_C, R_S, R_L. Calculer pour V_C = 5 V et R_S/R_L = 0,5.","3","V_C/(1+R_S/R_L) = 3,33 V."],
 ["Une pile a E_th = 9,0 V et R_th = 2,0 Ω. Tension aux bornes pour I = 0,25 A ?","3","U = 9 − 2×0,25 = 8,5 V."]]}]
out="/* Physique — régime continu */\n"
for n,v in [("PHYS_COURS",C),("PHYS_MEMO",M),("PHYS_QCM",Q),("PHYS_EXOS",E),("PHYS_PIEGES",P),("PHYS_DS",D)]:
    out+="var %s=%s;\n"%(n,json.dumps(v,ensure_ascii=False).replace('</','<\\/'))
open('data_phys.js','w').write(out);print(len(C),len(Q),len(E),len(P))
