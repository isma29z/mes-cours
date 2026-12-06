# -*- coding: utf-8 -*-
# Mathématiques — chapitre 2 : nombres complexes (M. El Handouz)
import json
C=[]
A="Chapitre 2 — Nombres complexes"
def ch(t,h): C.append({"t":t,"h":h,"a":A})
ch("Pourquoi les complexes, puissances de i", """
<p>L'équation x² = −1 n'a pas de solution réelle (un carré réel est toujours positif). On ajoute donc un nombre <b>i</b>, avec une seule règle :</p>
<pre class="cmd">i² = −1</pre>
<p><b>En BTS CIEL</b> : un signal sinusoïdal a deux informations (amplitude et phase), un complexe aussi (module et argument). Un seul nombre complexe résume un signal : c'est la base des calculs sur les circuits et les filtres.</p>
<h3>Puissances de i</h3>
<table><tr><th>Puissance</th><th>i⁰</th><th>i¹</th><th>i²</th><th>i³</th><th>i⁴</th></tr><tr><td>Valeur</td><td>1</td><td>i</td><td>−1</td><td>−i</td><td>1 (puis ça recommence)</td></tr></table>
<p>Pour i<sup>n</sup> : on divise n par 4 et on regarde le <b>reste</b> (0 → 1, 1 → i, 2 → −1, 3 → −i).</p>
<p>Exemple : 87 = 4 × 21 + 3, reste 3, donc i<sup>87</sup> = −i. Et 50 = 4 × 12 + 2, donc i<sup>50</sup> = −1.</p>
""")
ch("Forme algébrique et calculs", """
<p>Tout complexe s'écrit d'une seule façon <b>z = a + ib</b> (a, b réels) : c'est la <b>forme algébrique</b>.</p>
<ul><li>a = <b>Re(z)</b>, partie réelle ; b = <b>Im(z)</b>, partie imaginaire (un réel, sans i !).</li>
<li>b = 0 : z est réel. a = 0 : z est <b>imaginaire pur</b> (ex. −3i). L'ensemble se note <b>ℂ</b>.</li>
<li><b>Égalité</b> : deux complexes sont égaux si parties réelles <b>et</b> imaginaires sont égales → une égalité complexe = deux équations réelles.</li></ul>
<h3>Somme, différence, produit</h3>
<p>On calcule comme avec des lettres, on remplace i² par −1, puis on regroupe.</p>
<pre class="cmd">(5 − 2i) + (1 + 6i) = 6 + 4i
(5 − 2i) − (1 + 6i) = 5 − 2i − 1 − 6i = 4 − 8i
(5 − 2i)(1 + 6i) = 5 + 30i − 2i − 12i² = 5 + 28i + 12 = 17 + 28i
(a + ib)² = a² − b² + 2iab          (a + ib)(a − ib) = a² + b²</pre>
<p class="note">−12i² = +12 car i² = −1. Et un moins devant une parenthèse change <b>tous</b> les signes : −(1 + 6i) = −1 − 6i.</p>
<p><b>Méthode pour une expression longue</b>, ex. 2(3 − i) − 3(1 − 4i) : distribuer avec les signes (6 − 2i − 3 + 12i), remplacer i² s'il y en a, regrouper réels (3) et imaginaires (10i) → <b>3 + 10i</b>.</p>
<p><b>Puissance</b> : par petits pas. (2 + i)² = 3 + 4i, puis (3 + 4i)(2 + i) = 6 + 3i + 8i − 4 = <b>2 + 11i</b> = (2 + i)³.</p>
""")
ch("Le plan complexe", """
<p>Au nombre z = a + ib on associe le point <b>M(a ; b)</b>. z est l'<b>affixe</b> de M (et du vecteur OM), M est l'<b>image</b> de z. Axe horizontal : réels ; axe vertical : imaginaires purs.</p>
<table><tr><th>On cherche</th><th>Formule</th><th>Astuce</th></tr><tr><td>Affixe du vecteur AB</td><td>z_B − z_A</td><td>arrivée moins départ</td></tr><tr><td>Affixe du milieu de [AB]</td><td>(z_A + z_B) / 2</td><td>la moyenne</td></tr><tr><td>Somme de deux vecteurs</td><td>on ajoute les affixes</td><td></td></tr></table>
<p>Exemple : z<sub>A</sub> = 3 + 2i, z<sub>B</sub> = −2 + i. AB a pour affixe −5 − i ; le milieu de [AB] a pour affixe 1/2 + 3i/2.</p>
<p><b>Parallélogramme</b> OACB : il faut <b>OA = BC</b> en vecteurs, donc z<sub>A</sub> = z<sub>C</sub> − z<sub>B</sub>.</p>
<p><b>Alignement</b> : A, B, C sont alignés quand (z<sub>C</sub> − z<sub>A</sub>)/(z<sub>B</sub> − z<sub>A</sub>) est un <b>réel</b>.</p>
""")
ch("Conjugué et quotient", """
<p>Le <b>conjugué</b> de z = a + ib est <b>z̄ = a − ib</b> : on change seulement le signe de la partie imaginaire (symétrie par rapport à l'axe réel). L'opposé −z = −a − ib est le symétrique par rapport à O.</p>
<p>Rappel : pour z = a + ib, Re(z) = a (partie réelle) et Im(z) = b (partie imaginaire, sans le i). Les propriétés du conjugué, chacune avec un exemple (z = 3 + 2i et z' = 1 − i, donc z̄ = 3 − 2i et z̄' = 1 + i) :</p>
<table><tr><th>Propriété</th><th>Ce que ça veut dire</th><th>Exemple</th></tr>
<tr><td>conj(z + z') = z̄ + z̄'</td><td>Additionner puis prendre le conjugué, ou l'inverse : même résultat.</td><td>z + z' = 4 + i → conjugué 4 − i. Et z̄ + z̄' = (3 − 2i) + (1 + i) = 4 − i.</td></tr>
<tr><td>conj(z z') = z̄ z̄'</td><td>Pareil avec la multiplication (et la division).</td><td>z z' = 5 − i → conjugué 5 + i. Et z̄ z̄' = (3 − 2i)(1 + i) = 5 + i.</td></tr>
<tr><td>z z̄ = a² + b²</td><td>Un complexe fois son conjugué donne un réel.</td><td>(3 + 2i)(3 − 2i) = 9 + 4 = 13.</td></tr>
<tr><td>z + z̄ = 2a (on écrit aussi 2 Re(z))</td><td>Les parties imaginaires s'annulent.</td><td>(3 + 2i) + (3 − 2i) = 6 = 2 × 3.</td></tr>
<tr><td>z − z̄ = 2bi (on écrit aussi 2i Im(z))</td><td>Les parties réelles s'annulent.</td><td>(3 + 2i) − (3 − 2i) = 4i = 2i × 2.</td></tr>
<tr><td>z réel ⇔ z̄ = z</td><td>Sans partie imaginaire, le conjugué ne change rien.</td><td>z = 5 → z̄ = 5.</td></tr>
<tr><td>z imaginaire pur ⇔ z̄ = −z</td><td>Sans partie réelle, le conjugué est l'opposé.</td><td>z = 4i → z̄ = −4i = −z.</td></tr></table>
<p class="note"><b>À retenir : z × z̄ = a² + b²</b> (toujours un nombre réel, positif). Pourquoi : (a + ib)(a − ib) = a² − (ib)² = a² − i²b² = a² + b², car i² = −1. Exemple : (3 + 2i)(3 − 2i) = 9 + 4 = 13, le i a disparu. C'est cette formule qui sert à diviser : en multipliant en bas par le conjugué, le dénominateur devient un réel.</p>
<h3>Méthode du quotient</h3>
<ol><li>Repérer le dénominateur et son conjugué.</li><li>Multiplier <b>en haut et en bas</b> par ce conjugué.</li><li>En bas : (a + ib)(a − ib) = a² + b², un réel.</li><li>Développer en haut et séparer partie réelle et imaginaire.</li></ol>
<pre class="cmd">(4 + i)/(2 − 3i) = (4 + i)(2 + 3i) / (4 + 9) = (8 + 12i + 2i − 3)/13 = 5/13 + (14/13) i</pre>
<p class="note">On multiplie par le conjugué du <b>dénominateur</b>, pas du numérateur. Et (2 − 3i)(2 + 3i) = 4 <b>+</b> 9. Raccourci : 1/i = −i.</p>
""")
ch("Module et distance", """
<p>Le <b>module</b> de z = a + ib est la distance OM (Pythagore) :</p>
<table><tr><th>Formule</th><th>Exemple</th></tr><tr><td>|z| = √(a² + b²) = √(z z̄)</td><td>|2 − 5i| = √(4 + 25) = √29</td></tr></table>
<p>On élève <b>b = −5</b> au carré, jamais −5i.</p>
<table><tr><th>Formule</th><th>Ce que ça veut dire</th></tr><tr><td>|z z'| = |z| × |z'|</td><td>le module d'un produit = produit des modules</td></tr><tr><td>|z / z'| = |z| / |z'|</td><td>pareil pour la division</td></tr><tr><td>|zⁿ| = |z|ⁿ</td><td>pareil pour les puissances</td></tr><tr><td>|−z| = |z̄| = |z|</td><td>l'opposé et le conjugué ont le même module</td></tr><tr><td>AB = |z_B − z_A|</td><td>la distance entre deux points</td></tr></table>
<p class="note">Le module d'une somme n'est <b>pas</b> la somme des modules : |1 + i| = √2 mais |1| + |i| = 2. On sait seulement |z + z'| ≤ |z| + |z'|.</p>
<p>Exemple : z<sub>A</sub> = 1 + i, z<sub>B</sub> = 4 − 3i → z<sub>B</sub> − z<sub>A</sub> = 3 − 4i → AB = √(9 + 16) = <b>5</b>.</p>
<p><b>Produit ou puissance</b> : on ne développe pas, on combine les modules. |(1 + 2i)²/(3 − i)| = (√5)²/√10 = 5/√10.</p>
<h3>Ensembles de points</h3>
<ul><li>|z − a| = r (r &gt; 0) : AM = r → <b>cercle</b> de centre A(a) et de rayon r.</li>
<li>|z − a| = |z − b| : AM = BM → <b>médiatrice</b> de [AB].</li></ul>
<p class="note">Attention aux signes : |z + 2 − i| = |z − (−2 + i)|, le centre est <b>−2 + i</b>. |z − 4i| = 3 : cercle de centre 4i, rayon 3.</p>
""")
ch("Argument et forme trigonométrique", """
<p>L'<b>argument</b> de z ≠ 0 est l'angle (en radians) entre l'axe réel et OM, noté arg(z), connu à 2π près. On le choisit souvent dans ]−π ; π]. π rad = 180° (π/6 = 30°, π/4 = 45°, π/3 = 60°, π/2 = 90°).</p>
<table><tr><th>Formule</th><th>Ce que ça veut dire</th></tr><tr><td>z = r (cos θ + i sin θ)</td><td>forme trigonométrique, avec r = |z| et θ = arg(z)</td></tr><tr><td>cos θ = a / r</td><td>pour trouver θ</td></tr><tr><td>sin θ = b / r</td><td>pour trouver θ (avec le cos)</td></tr></table>
<table><tr><th>θ</th><td>0</td><td>π/6</td><td>π/4</td><td>π/3</td><td>π/2</td><td>π</td></tr>
<tr><th>cos θ</th><td>1</td><td>√3/2</td><td>√2/2</td><td>1/2</td><td>0</td><td>−1</td></tr>
<tr><th>sin θ</th><td>0</td><td>1/2</td><td>√2/2</td><td>√3/2</td><td>1</td><td>0</td></tr></table>
<h3>Trouver l'argument hors du premier quadrant</h3>
<p>On cherche l'angle α du premier quadrant tel que cos α = |a|/r et sin α = |b|/r, puis :</p>
<table><tr><th>signe de a</th><th>signe de b</th><th>position</th><th>argument</th></tr>
<tr><td>+</td><td>+</td><td>haut droite</td><td>α</td></tr><tr><td>−</td><td>+</td><td>haut gauche</td><td>π − α</td></tr>
<tr><td>−</td><td>−</td><td>bas gauche</td><td>−π + α</td></tr><tr><td>+</td><td>−</td><td>bas droite</td><td>−α</td></tr></table>
<p>Cas directs : réel positif → 0 ; réel négatif → π ; ib avec b &gt; 0 → π/2 ; b &lt; 0 → −π/2.</p>
<p><b>Méthode</b> : 1) r = √(a² + b²). 2) cos θ et sin θ. 3) Placer le point à main levée. 4) Conclure, puis vérifier en développant.</p>
<pre class="cmd">z = −1 + i√3 : r = 2, cos θ = −1/2, sin θ = √3/2, α = π/3, haut gauche → θ = 2π/3
z = √6 − i√2 : r = 2√2, cos θ = √3/2, sin θ = −1/2, bas droite → θ = −π/6</pre>
<p class="note">Fausses formes : −2(cos π/3 + i sin π/3) (un module ne peut pas être négatif) ; cos θ − i sin θ = cos(−θ) + i sin(−θ), argument −θ ; tan θ = b/a ne suffit pas (deux angles opposés ont la même tangente).</p>
<p>arg(z − a) = θ : <b>demi-droite</b> d'origine A, sans le point A.</p>
""")
ch("Forme exponentielle, Moivre, Euler", """
<table><tr><th>Formule</th><th>Ce que ça veut dire</th></tr><tr><td>e^(iθ) = cos θ + i sin θ</td><td>notation exponentielle</td></tr><tr><td>z = r e^(iθ)</td><td>forme exponentielle (r = |z|, θ = arg z)</td></tr></table><table><tr><th>Valeur</th><th>e^(i0)</th><th>e^(iπ/2)</th><th>e^(iπ)</th><th>e^(−iπ/2)</th></tr><tr><td>Résultat</td><td>1</td><td>i</td><td>−1</td><td>−i</td></tr></table>
<h3>Règles de calcul</h3>
<table><tr><th>Opération</th><th>Formule</th><th>Règle</th></tr><tr><td>Produit</td><td>r e^(iθ) × r' e^(iθ') = r r' e^(i(θ+θ'))</td><td>modules ×, arguments +</td></tr><tr><td>Quotient</td><td>r e^(iθ) / r' e^(iθ') = (r/r') e^(i(θ−θ'))</td><td>modules ÷, arguments −</td></tr><tr><td>Puissance</td><td>(r e^(iθ))ⁿ = rⁿ e^(inθ)</td><td>module puissance n, argument × n</td></tr><tr><td>Conjugué</td><td>conj(r e^(iθ)) = r e^(−iθ)</td><td>argument changé de signe</td></tr><tr><td>Opposé</td><td>arg(−z) = arg z + π</td><td>on ajoute un demi-tour</td></tr><tr><td>Conjugué</td><td>arg(z̄) = −arg z</td><td>(arguments toujours à 2π près)</td></tr></table>
<p>Multiplier par e<sup>iθ</sup> fait <b>tourner</b> le point de θ autour de O ; multiplier par i = quart de tour.</p>
<p><b>Moivre</b> : (cos θ + i sin θ)<sup>n</sup> = cos(nθ) + i sin(nθ).</p>
<pre class="cmd">(1 + i)¹⁰ = (√2 e^(iπ/4))¹⁰ = 32 e^(i 5π/2) = 32 e^(iπ/2) = 32i      (on retire un tour 2π)</pre>
<h3>Reconnaître un triangle avec q = (z_C − z_A)/(z_B − z_A)</h3>
<table><tr><th>q</th><th>triangle ABC</th></tr><tr><td>i ou −i</td><td>rectangle isocèle en A</td></tr><tr><td>imaginaire pur</td><td>rectangle en A</td></tr><tr><td>|q| = 1</td><td>isocèle en A</td></tr><tr><td>e<sup>iπ/3</sup> ou e<sup>−iπ/3</sup></td><td>équilatéral</td></tr></table>
<p><b>Suites géométriques</b> : z<sub>n+1</sub> = q z<sub>n</sub> donne z<sub>n</sub> = z<sub>0</sub> q<sup>n</sup>, |z<sub>n</sub>| = |z<sub>0</sub>| |q|<sup>n</sup> ; l'argument augmente de arg q à chaque étape (spirale ; si |q| &lt; 1 les points se rapprochent de O).</p>
<h3>Formules d'Euler</h3>
<table><tr><th>Formule</th><th>Ce que ça veut dire</th></tr><tr><td>cos θ = (e^(iθ) + e^(−iθ)) / 2</td><td>formule d'Euler pour cos</td></tr><tr><td>sin θ = (e^(iθ) − e^(−iθ)) / (2i)</td><td>formule d'Euler pour sin</td></tr><tr><td>cos²θ = (1 + cos 2θ) / 2</td><td>linéariser : enlever le carré</td></tr></table>
<p><b>Valeurs exactes par les deux formes</b> : π/12 = π/3 − π/4. (1 + i√3)/(1 + i) = √2 e<sup>iπ/12</sup> en exponentielle, et = (1 + √3)/2 + i(√3 − 1)/2 en algébrique. On compare : cos(π/12) = (√6 + √2)/4 ≈ 0,966 et sin(π/12) = (√6 − √2)/4 ≈ 0,259.</p>
""")
ch("Résoudre des équations", """
<h3>Premier degré</h3>
<pre class="cmd">(1 − 2i) z = 3 + 4i  ⇔  z = (3 + 4i)/(1 − 2i) = (3 + 4i)(1 + 2i)/5 = (−5 + 10i)/5 = −1 + 2i</pre>
<p><b>Avec z et z̄</b> (on ne peut pas isoler z) : on pose z = x + iy, donc z̄ = x − iy, on développe, on sépare réel et imaginaire → deux équations réelles.</p>
<pre class="cmd">2z − z̄ = 3 + 6i : 2x + 2iy − x + iy = x + 3iy = 3 + 6i → x = 3, y = 2 → z = 3 + 2i</pre>
<h3>Second degré à coefficients réels : az² + bz + c = 0</h3>
<p>On calcule d'abord <b>Δ = b² − 4ac</b>.</p><table><tr><th>Signe de Δ</th><th>Solutions</th><th>Combien</th></tr><tr><td>Δ > 0</td><td>z = (−b ± √Δ) / 2a</td><td>deux solutions réelles</td></tr><tr><td>Δ = 0</td><td>z = −b / 2a</td><td>une solution double</td></tr><tr><td>Δ < 0</td><td>z = (−b ± i√(−Δ)) / 2a</td><td>deux solutions complexes conjuguées</td></tr></table>
<pre class="cmd">z² − 2z + 5 = 0 : Δ = 4 − 20 = −16, √(−Δ) = 4 → z = (2 ± 4i)/2 = 1 ± 2i
vérification : somme = −b/a = 2, produit = c/a = 5 = (1 + 2i)(1 − 2i) ✓</pre>
<p class="note">On n'écrit jamais √(−16) : le symbole √ est réservé aux réels positifs. On écrit 4i.</p>
<h3>Se ramener au second degré</h3>
<ul><li><b>Puissances paires</b> : poser Z = z². z⁴ − 16 = 0 → Z = ±4 → z = ±2 ou z = ±2i (4 solutions).</li>
<li><b>Degré 3 avec une racine connue</b> : si P(1) = 0, on factorise par (z − 1). z³ − z² + z − 1 = (z − 1)(z² + 1) → solutions 1, i, −i.</li></ul>
<p><b>Application z ↦ z'</b> : z' = iz + z̄. Pour z = 3 + i : z' = 2 + 2i. En général avec z = x + iy : z' = (x − y) + i(x − y), donc tous les points sont sur la droite y = x.</p>
""")
ch("Quelle forme choisir, passer de l'une à l'autre", """
<table><tr><th>On veut…</th><th>Forme</th></tr>
<tr><td>Ajouter, soustraire</td><td>algébrique</td></tr><tr><td>Multiplier/diviser des nombres simples</td><td>algébrique (développer, conjugué)</td></tr>
<tr><td>Multiplier/diviser à angles connus</td><td>exponentielle</td></tr><tr><td>Grande puissance</td><td>exponentielle : (re<sup>iθ</sup>)<sup>n</sup> = r<sup>n</sup>e<sup>inθ</sup></td></tr>
<tr><td>Milieu, vecteur, coordonnées</td><td>algébrique</td></tr><tr><td>Distance, angle, déphasage</td><td>module et argument</td></tr><tr><td>Valeur exacte d'un cos</td><td>les deux, on compare</td></tr></table>
<ul><li><b>Algébrique → exponentielle</b> : module, puis argument (cos et sin).</li>
<li><b>Exponentielle → algébrique</b> : remplacer e<sup>iθ</sup> par cos θ + i sin θ. Ex. 6e<sup>−iπ/6</sup> = 6(√3/2 − i/2) = 3√3 − 3i.</li></ul>
<p><b>Contrôler un résultat</b> : quotient × dénominateur = numérateur ; remplacer la solution dans l'équation ; vérifier le quadrant de l'argument ; comparer les valeurs décimales à la calculatrice.</p>
""")
ch("Les complexes en électronique", """
<p>En électronique, i désigne le courant : on note <b>j</b> le nombre tel que j² = −1.</p>
<p>En régime sinusoïdal, u(t) = U cos(ωt + φ) est remplacée par le complexe <b>U = U e<sup>jφ</sup></b> : module = amplitude, argument = phase. Dériver revient à multiplier par jω.</p>
<table><tr><th>Formule</th><th>Ce que ça veut dire</th></tr><tr><td>U = Z I</td><td>loi d'Ohm en complexe (ω = 2πf)</td></tr><tr><td>Z_R = R</td><td>impédance d'une résistance</td></tr><tr><td>Z_L = jLω</td><td>impédance d'une bobine</td></tr><tr><td>Z_C = 1/(jCω) = −j/(Cω)</td><td>impédance d'un condensateur</td></tr><tr><td>Z = Z1 + Z2</td><td>deux dipôles en série</td></tr><tr><td>Z = Z1 Z2 / (Z1 + Z2)</td><td>deux dipôles en parallèle</td></tr><tr><td>|Z| = U/I</td><td>module de Z (en Ω)</td></tr><tr><td>arg(Z)</td><td>déphasage de la tension sur le courant</td></tr></table>
<p>Bobine : argument π/2 (tension en avance d'un quart de période). Condensateur : −π/2 (en retard).</p>
<p><b>Exemple</b> : R = 30 Ω en série avec Lω = 40 Ω → Z = 30 + 40j, |Z| = √(900 + 1600) = <b>50 Ω</b>, déphasage arctan(40/30) ≈ 0,93 rad ≈ 53°.</p>
<h3>Filtre RC passe-bas</h3>
<table><tr><th>Formule</th><th>Ce que ça veut dire</th></tr><tr><td>H = Z_C / (R + Z_C) = 1 / (1 + jRCω)</td><td>fonction de transfert du filtre RC</td></tr><tr><td>|H| = 1 / √(1 + (RCω)²)</td><td>gain</td></tr><tr><td>arg H = −arctan(RCω)</td><td>déphasage</td></tr><tr><td>ω_c = 1/(RC)</td><td>pulsation de coupure : là, |H| = 1/√2 ≈ 0,71 et arg H = −π/4</td></tr></table>
<p>Basses fréquences : |H| ≈ 1, le signal passe. Hautes fréquences : |H| ≈ 0, il est coupé.</p>
<p><b>Exemple chiffré</b> : R = 10 kΩ, C = 10 nF → RC = 10<sup>−4</sup> s → ω<sub>c</sub> = 10<sup>4</sup> rad/s → f<sub>c</sub> = ω<sub>c</sub>/2π ≈ 1 592 Hz. Un son de 100 Hz passe, un sifflement de 15 kHz est affaibli.</p>
<p><b>Gain en décibels</b> : G = 20 log<sub>10</sub>|H|. À la coupure |H| = 1/√2 → G ≈ −3 dB ; une amplitude divisée par 10 → −20 dB.</p>
""")

M=[["Calculs",[["i² = −1","i³ = −i, i⁴ = 1 (cycle de 4)",""],["z = a + ib","Re(z) = a, Im(z) = b",""],["(a+ib)(a−ib) = a² + b²","sert pour les quotients",""],["z̄ = a − ib","conjugué",""],["z/z'","× conjugué du dénominateur",""]]],
 ["Plan, module, argument",[["|z| = √(a²+b²)","module",""],["AB = |z_B − z_A|","distance",""],["(z_A+z_B)/2","milieu",""],["cos θ = a/r, sin θ = b/r","argument",""],["|z−a| = r","cercle",""],["|z−a| = |z−b|","médiatrice",""]]],
 ["Exponentielle",[["e^(iθ) = cos θ + i sin θ","",""],["r e^(iθ) × r' e^(iθ')","= rr' e^(i(θ+θ'))",""],["(r e^(iθ))ⁿ","= rⁿ e^(inθ)",""],["cos θ = (e^(iθ)+e^(−iθ))/2","Euler",""],["sin θ = (e^(iθ)−e^(−iθ))/2i","Euler",""]]],
 ["Équations",[["Δ = b² − 4ac","",""],["Δ < 0 : (−b ± i√(−Δ))/2a","solutions conjuguées",""],["z et z̄","poser z = x + iy",""]]],
 ["Électronique (j)",[["Z_R = R, Z_L = jLω, Z_C = 1/(jCω)","impédances",""],["H = 1/(1 + jRCω)","RC passe-bas",""],["ω_c = 1/RC, |H| = 1/√2","coupure, −3 dB",""]]]]

Q=[]
def q(c,t,o,e): Q.append({"c":c,"q":t,"o":o,"e":e})
q("Calculs","i² =",["−1","1","i","−i"],"")
q("Calculs","i⁸⁷ =",["−i","i","1","−1"],"87 = 4×21 + 3.")
q("Calculs","i⁵⁰ =",["−1","1","i","−i"],"Reste 2.")
q("Calculs","(5 − 2i)(1 + 6i) =",["17 + 28i","5 − 12i","−7 + 28i","17 + 32i"],"5 + 30i − 2i + 12.")
q("Calculs","Partie imaginaire de (2 + i)(3 − 4i) :",["−5","−5i","10","5"],"6 − 8i + 3i + 4 = 10 − 5i ; Im = −5 (sans i).")
q("Calculs","2(3 − i) − 3(1 − 4i) =",["3 + 10i","3 − 14i","9 + 10i","3 + 2i"],"")
q("Calculs","2/(1 + i) =",["1 − i","1 + i","2 − 2i","(1 − i)/2"],"2(1 − i)/2.")
q("Calculs","1/i =",["−i","i","1","−1"],"i × (−i) = 1.")
q("Calculs","Le conjugué de −3 + 4i :",["−3 − 4i","3 − 4i","3 + 4i","4 − 3i"],"")
q("Plan","A(1 − 2i), B(5 + i). Affixe de AB :",["4 + 3i","6 − i","−4 − 3i","3 + 1,5i"],"z_B − z_A.")
q("Plan","Milieu de A(2 + 4i) et B(4 − 2i) :",["3 + i","6 + 2i","1 − 3i","3 + 3i"],"")
q("Module","|3 − 4i| =",["5","7","1","√7"],"")
q("Module","|2 − 5i| =",["√29","√21","7","29"],"4 + 25.")
q("Module","|(1 + i)⁴| =",["4","2","√2","16"],"(√2)⁴.")
q("Module","|z − 4i| = 3 est :",["le cercle de centre 4i et de rayon 3","le cercle de centre −4i","la médiatrice","une droite"],"")
q("Module","|z − 1| = |z + i| est :",["une médiatrice","un cercle","une demi-droite","un point"],"AM = BM.")
q("Argument","Un argument de −2 :",["π","0","π/2","−π/2"],"")
q("Argument","Un argument de 3i :",["π/2","−π/2","0","3"],"")
q("Argument","Argument de −3 − 3i dans ]−π ; π] :",["−3π/4","3π/4","π/4","−π/4"],"Bas gauche : −π + π/4.")
q("Argument","Argument de 1 + i√3 :",["π/3","π/6","2π/3","π/4"],"cos = 1/2, sin = √3/2.")
q("Exponentielle","2e^(iπ/6) × 3e^(iπ/3) =",["6i","5e^(iπ/2)","6","6e^(iπ/18)"],"6 e^(iπ/2) = 6i.")
q("Exponentielle","e^(iπ) =",["−1","1","i","0"],"")
q("Exponentielle","Forme exponentielle de −5e^(iπ/4) :",["5e^(i5π/4) (ou 5e^(−i3π/4))","−5e^(iπ/4)","5e^(−iπ/4)","5e^(iπ/4)"],"−1 = e^(iπ).")
q("Exponentielle","(1 + i)¹⁰ =",["32i","−32","32","1024i"],"(√2)¹⁰ e^(i10π/4).")
q("Exponentielle","(1 − i√3)⁹ =",["−512","512","512i","−512i"],"(2e^(−iπ/3))⁹ = 512 e^(−3iπ) = −512.")
q("Équations","z² + 25 = 0 :",["z = 5i ou z = −5i","z = 5 ou −5","z = 25i","pas de solution"],"")
q("Équations","z² − 2z + 5 = 0 :",["1 + 2i et 1 − 2i","2 ± 4i","−1 ± 2i","1 ± 4i"],"Δ = −16.")
q("Équations","Pour une équation avec z et z̄ on :",["pose z = x + iy","divise par z̄","prend le module","utilise Δ"],"")
q("Électronique","Z_L d'une bobine :",["jLω","1/(jLω)","L","−jLω"],"")
q("Électronique","Z = 30 + 40j. |Z| =",["50 Ω","70 Ω","10 Ω","1 200 Ω"],"")
q("Électronique","R = 20 Ω en série avec 1/(Cω) = 20 Ω : Z =",["20 − 20j, |Z| = 20√2, arg = −π/4","20 + 20j","40 Ω","20√2, arg π/4"],"Z_C = −j/(Cω).")
q("Électronique","À la coupure d'un RC, le gain vaut :",["≈ −3 dB","0 dB","−20 dB","+3 dB"],"|H| = 1/√2.")

E=[]
def ex(t,qq,a): E.append({"c":"Nombres complexes","t":t,"q":qq,"a":a})
ex("Forme algébrique","Écrire sous forme algébrique : a) (3 − 2i)² ; b) (1 + 2i)/(3 − i) ; c) i<sup>2026</sup>.",
"a) 9 − 12i − 4 = <b>5 − 12i</b>. b) (1 + 2i)(3 + i)/10 = (3 + i + 6i − 2)/10 = <b>1/10 + 7i/10</b>. c) 2026 = 4 × 506 + 2 → <b>−1</b>.")
ex("Module et argument","Forme trigonométrique et exponentielle de z<sub>1</sub> = 1 − i, z<sub>2</sub> = −√3 + i et z<sub>3</sub> = −4i.",
"z<sub>1</sub> : r = √2, cos = √2/2, sin = −√2/2 → θ = −π/4 : <b>√2 e<sup>−iπ/4</sup></b>. z<sub>2</sub> : r = 2, cos = −√3/2, sin = 1/2 → θ = 5π/6 : <b>2e<sup>i5π/6</sup></b>. z<sub>3</sub> : <b>4e<sup>−iπ/2</sup></b>.")
ex("Équation avec conjugué","Résoudre 3z + 2z̄ = 10 − i.",
"z = x + iy : 3x + 3iy + 2x − 2iy = 5x + iy = 10 − i → <b>x = 2, y = −1</b> → <b>z = 2 − i</b>. Vérif : 6 − 3i + 4 + 2i = 10 − i ✓")
ex("Second degré","Résoudre z² + 4z + 13 = 0 et vérifier avec la somme et le produit.",
"Δ = 16 − 52 = −36, √(−Δ) = 6 → z = (−4 ± 6i)/2 = <b>−2 ± 3i</b>. Somme −4 = −b/a ✓, produit 4 + 9 = 13 = c/a ✓.")
ex("Géométrie","A(1 + i), B(4 + 2i), C(4i). Calculer q = (z<sub>C</sub> − z<sub>A</sub>)/(z<sub>B</sub> − z<sub>A</sub>). Nature du triangle ?",
"z<sub>C</sub> − z<sub>A</sub> = −1 + 3i, z<sub>B</sub> − z<sub>A</sub> = 3 + i. i(3 + i) = −1 + 3i, donc <b>q = i</b> : triangle <b>rectangle isocèle en A</b>.")
ex("Puissance","Calculer (1 − i√3)<sup>9</sup>.",
"1 − i√3 = 2e<sup>−iπ/3</sup> → (2e<sup>−iπ/3</sup>)<sup>9</sup> = 512 e<sup>−3iπ</sup> = 512 e<sup>−iπ</sup> = <b>−512</b>.")
ex("Impédance","Un condensateur tel que 1/(Cω) = 20 Ω est en série avec R = 20 Ω. Module et argument de Z ?",
"Z = 20 − 20j → |Z| = 20√2 ≈ <b>28,3 Ω</b>, arg Z = <b>−π/4</b> (−45°) : la tension est en retard sur le courant.")
ex("Filtre RC","R = 10 kΩ, C = 10 nF. Calculer f<sub>c</sub>, puis |H| et G en dB à f = f<sub>c</sub>.",
"RC = 10<sup>−4</sup> s, ω<sub>c</sub> = 10<sup>4</sup> rad/s, f<sub>c</sub> = 10<sup>4</sup>/2π ≈ <b>1 592 Hz</b>. À f<sub>c</sub> : |H| = 1/√2 ≈ 0,71 → G = 20 log(0,71) ≈ <b>−3 dB</b>.")

P=[]
def p(a,b): P.append({"q":a,"a":b})
p("Im(3 − 5i) = −5i ?","Non : <b>−5</b>, un réel sans i.")
p("Quotient : multiplier par le conjugué du numérateur ?","Non : du <b>dénominateur</b>.")
p("|z + z'| = |z| + |z'| ?","Faux en général. Seulement |zz'| = |z||z'|.")
p("√(−16) = 4i ?","On n'écrit jamais √ d'un négatif : on écrit directement 4i.")
p("Argument avec tan θ = b/a seulement ?","Insuffisant : vérifier le quadrant (cos et sin).")
p("|z + 2 − i| = 3 : centre 2 − i ?","Non : <b>−2 + i</b>.")
p("−2e^(iπ/3) est une forme exponentielle ?","Non : module négatif. C'est 2e^(i4π/3) = 2e^(−i2π/3).")

out="/* Mathématiques — nombres complexes */\n"
for n,v in [("MATHS_COURS",C),("MATHS_MEMO",M),("MATHS_QCM",Q),("MATHS_EXOS",E),("MATHS_PIEGES",P)]:
    out+=f"const {n}="+json.dumps(v,ensure_ascii=False)+";\n"
open('data_maths.js','w').write(out);print(len(C),len(Q),len(E),len(P))
