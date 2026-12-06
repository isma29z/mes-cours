# -*- coding: utf-8 -*-
# Cours détaillé Programmation Web (M. de Cecco) — BTS CIEL 1
C = []
def ch(t, h): C.append({"t": t, "h": h})

ch("Le Web : Internet, réseaux et client/serveur", """
<p><b>Internet</b> vient de <i>inter-network</i> : c'est un <b>réseau de réseaux</b>. Ce n'est pas le Web : Internet est l'infrastructure (câbles, routeurs, protocoles TCP/IP), le Web n'est qu'un <b>service</b> qui l'utilise (comme le mail, le FTP, SSH…).</p>
<h3>LAN et WAN</h3>
<ul>
<li><b>LAN</b> (<i>Local Area Network</i>) = réseau local : une salle, une maison, un lycée. Les machines y sont reliées par un <b>switch</b> (commutateur).</li>
<li><b>WAN</b> (<i>Wide Area Network</i>) = réseau étendu qui relie plusieurs LAN entre eux. Les LAN sont reliés par des <b>routeurs</b>. Internet est le plus grand WAN.</li>
</ul>
<p class="note">À retenir du cours : <b>LAN = switch</b>, <b>WAN = routeur</b>. Le switch relie des machines d'un même réseau, le routeur relie des réseaux différents.</p>
<h3>Le Web : un modèle client ⇄ serveur</h3>
<p>Le Web fonctionne par <b>demande et réponse</b> :</p>
<ol>
<li>Le <b>client</b> (un navigateur : Firefox, Chrome…) envoie une <b>requête</b> HTTP à travers Internet.</li>
<li>Le <b>serveur</b> (une machine qui fait tourner un logiciel serveur web, par exemple <b>Apache</b>) reçoit la requête, exécute éventuellement du <b>PHP</b>, puis renvoie une <b>réponse</b>.</li>
<li>La réponse contient du <b>HTML, du CSS et du JS</b>, que le navigateur interprète et affiche.</li>
</ol>
<p>Plusieurs clients peuvent interroger le même serveur en même temps.</p>
<p><b>Apache</b> = logiciel de distribution des pages (serveur HTTP). Il équipe environ <b>80 %</b> des serveurs web dans le monde (chiffre donné en TP).</p>
<h3>Les langages du Web</h3>
<table><tr><th>Côté client (exécuté par le navigateur)</th><th>Côté serveur (exécuté par le serveur)</th></tr>
<tr><td><b>HTML</b> : le fond (le contenu)<br><b>CSS</b> : la forme (la présentation)<br><b>JS</b> : la programmation, l'interactivité, les animations</td><td><b>PHP</b> : génère la page, traite les formulaires, gère les sessions<br><b>SQL</b> : interroge la base de données (MySQL)</td></tr></table>
<p class="note">Le code côté client est <b>visible et modifiable</b> par n'importe qui (clic droit → code source, F12). On ne peut donc jamais lui faire confiance pour la sécurité. Le code côté serveur (PHP) n'est jamais envoyé au navigateur : le client ne reçoit que le résultat.</p>
""")

ch("Le codage : binaire et hexadécimal", """
<h3>Le binaire (base 2)</h3>
<p>Un ordinateur ne connaît que <b>2 états</b> électriques : <b>0</b> (0 V) et <b>1</b> (5 V dans le cours). Un chiffre binaire s'appelle un <b>bit</b> ; 8 bits forment un <b>octet</b>.</p>
<p>Comme en décimal, chaque position a un <b>poids</b>, mais ce sont des puissances de 2 :</p>
<table><tr><th>2<sup>7</sup></th><th>2<sup>6</sup></th><th>2<sup>5</sup></th><th>2<sup>4</sup></th><th>2<sup>3</sup></th><th>2<sup>2</sup></th><th>2<sup>1</sup></th><th>2<sup>0</sup></th></tr>
<tr><td>128</td><td>64</td><td>32</td><td>16</td><td>8</td><td>4</td><td>2</td><td>1</td></tr></table>
<p><b>Binaire → décimal</b> : on additionne les poids des bits à 1. Exemple du cours : <code>10011</code> = 16 + 2 + 1 = <b>19</b>.</p>
<p><b>Décimal → binaire</b> : on retire la plus grande puissance de 2 possible et on recommence (ou on divise par 2 et on lit les restes de bas en haut). Exemple : 45 = 32 + 8 + 4 + 1 → <code>101101</code>.</p>
<p>Sur 1 octet, on code 2<sup>8</sup> = <b>256</b> valeurs, de 0 à 255. Sur n bits : 2<sup>n</sup> valeurs.</p>
<h3>L'hexadécimal (base 16)</h3>
<p>16 symboles : <code>0 1 2 3 4 5 6 7 8 9 A B C D E F</code> avec A = 10, B = 11, C = 12, D = 13, E = 14, F = 15. Poids : 16<sup>0</sup> = 1, 16<sup>1</sup> = 16, 16<sup>2</sup> = 256, 16<sup>3</sup> = 4096.</p>
<p>Exemples du cours : 9 → <code>9</code>, 10 → <code>A</code>, 13 → <code>D</code>, 20 → <code>14</code> (1×16 + 4), 33 → <code>21</code> (2×16 + 1).</p>
<p><b>Astuce binaire ⇄ hexa</b> : 1 chiffre hexa = 4 bits (un quartet). <code>1010 1111</code> = <code>AF</code>. Un octet s'écrit donc toujours avec 2 chiffres hexa (00 à FF).</p>
<h3>Le lien avec le Web : les couleurs</h3>
<p>En CSS, <code>#RRVVBB</code> code une couleur sur <b>3 octets</b> : une paire hexa par composante Rouge, Vert, Bleu, de 00 (0) à FF (255). <code>#FF0000</code> = rouge pur, <code>#000000</code> = noir, <code>#FFFFFF</code> = blanc, <code>#4682B4</code> = bleu acier (46 = 70, 82 = 130, B4 = 180 → <code>rgb(70,130,180)</code>).</p>
""")

ch("HTML : les bases (TP1)", """
<p><b>HTML</b> (<i>HyperText Markup Language</i>) est un <b>langage de description</b> (on dit aussi pseudo-langage ou langage de balisage) : il décrit le <b>fond</b>, c'est-à-dire ce que contient la page. Ce n'est <b>pas</b> un langage de programmation (pas de variables, pas de boucles). La <b>forme</b> est le rôle du CSS.</p>
<h3>Méthode de travail du TP1</h3>
<p>On modifie <code>meteo.html</code> avec un <b>éditeur</b> (Geany…) et on regarde le résultat dans <b>Firefox</b>. Il faut <b>enregistrer</b> dans l'éditeur avant de recharger : Firefox lit le fichier <b>sur le disque</b>, pas dans l'éditeur.</p>
<p class="note">Ici Firefox ouvre un fichier local (<code>file://…</code>) : on n'est <b>pas</b> dans un contexte client/serveur, la page n'est pas « servie ». Ce sera le cas à partir du TP5 (PHP).</p>
<h3>Les balises</h3>
<ul>
<li>Une balise s'écrit entre <b>chevrons</b> <code>&lt; &gt;</code>.</li>
<li><b>Balise ouvrante</b> <code>&lt;body&gt;</code> = début, <b>balise fermante</b> <code>&lt;/body&gt;</code> = fin (avec un slash).</li>
<li>Certaines balises sont <b>uniques</b> (orphelines, sans fermeture) : <code>&lt;img&gt;</code>, <code>&lt;br&gt;</code>, <code>&lt;meta&gt;</code>, <code>&lt;link&gt;</code>, <code>&lt;input&gt;</code>, <code>&lt;hr&gt;</code>.</li>
<li>Chaque balise a des <b>attributs</b> (options) : <code>&lt;img src="./static/images/chien.jpg"&gt;</code>. Syntaxe : <code>nom="valeur"</code>.</li>
<li>Les balises s'<b>imbriquent</b> : on ferme dans l'ordre inverse de l'ouverture (<code>&lt;p&gt;&lt;b&gt;…&lt;/b&gt;&lt;/p&gt;</code>).</li>
<li>HTML n'est pas sensible à la casse : <code>&lt;HTML&gt;</code> = <code>&lt;html&gt;</code> (on préfère les minuscules).</li>
</ul>
<h3>La structure d'une page (lignes 1 à 8 du TP)</h3>
<pre class="cmd">&lt;!doctype html&gt;          ← indique au navigateur que c'est du HTML5
&lt;html lang="fr"&gt;          ← début du document, langue française
  &lt;head&gt;                  ← en-tête : infos techniques, non affichées dans la page
    &lt;title&gt;LPO G.&lt;/title&gt;  ← titre affiché dans l'ONGLET du navigateur
    &lt;meta charset="UTF-8"&gt;  ← encodage des caractères (accents, €, emoji)
    &lt;link rel="stylesheet" href="static/css/meteo.css"&gt;  ← lien vers le CSS
  &lt;/head&gt;
  &lt;body&gt;                  ← corps : tout ce qui est AFFICHÉ
    …
  &lt;/body&gt;
&lt;/html&gt;                   ← fin du document (dernières lignes)</pre>
<ul>
<li><code>&lt;html&gt;&lt;/html&gt;</code> : l'ensemble du code.</li>
<li><code>&lt;head&gt;&lt;/head&gt;</code> : l'en-tête, pour le format (titre, encodage, CSS…).</li>
<li><code>&lt;body&gt;&lt;/body&gt;</code> : les données, le « corps du programme ».</li>
</ul>
<h3>Les balises du TP1</h3>
<table>
<tr><th>Balise</th><th>Rôle</th></tr>
<tr><td><code>&lt;h1&gt;…&lt;/h1&gt;</code></td><td>Titre de niveau 1 (le plus important). Il existe <code>h1</code> à <code>h6</code>. Bloc, en gras et grand par défaut.</td></tr>
<tr><td><code>&lt;p&gt;…&lt;/p&gt;</code></td><td>Paragraphe. C'est un élément de type <b>bloc</b> : il a des marges et passe à la ligne tout seul. C'est pour ça qu'il y a un saut de ligne entre deux <code>&lt;p&gt;</code> sans <code>&lt;br&gt;</code>.</td></tr>
<tr><td><code>&lt;br&gt;</code></td><td>Saut de ligne (balise unique).</td></tr>
<tr><td><code>&lt;ul&gt;…&lt;/ul&gt;</code></td><td><i>Unordered List</i> : liste à puces non numérotée. (<code>&lt;ol&gt;</code> = liste numérotée.)</td></tr>
<tr><td><code>&lt;li&gt;…&lt;/li&gt;</code></td><td><i>List Item</i> : un élément de liste, obligatoirement dans un <code>&lt;ul&gt;</code> ou <code>&lt;ol&gt;</code>.</td></tr>
<tr><td><code>&lt;img src="…" alt="…" title="…"&gt;</code></td><td>Image. <code>src</code> = chemin du fichier, <code>alt</code> = texte de remplacement si l'image ne s'affiche pas (et pour les malvoyants), <code>title</code> = info-bulle au survol.</td></tr>
<tr><td><code>&lt;a href="url" target="_blank"&gt;…&lt;/a&gt;</code></td><td><b>Hyperlien</b>. <code>href</code> = cible (URL). <code>target="_blank"</code> ouvre le lien dans un <b>nouvel onglet</b>. On peut mettre une image dans un <code>&lt;a&gt;</code> : elle devient cliquable.</td></tr>
<tr><td><code>&lt;div&gt;…&lt;/div&gt;</code></td><td>Conteneur <b>invisible</b> de type bloc : sert à regrouper des éléments pour les positionner ou les styler en CSS.</td></tr>
<tr><td><code>&lt;span&gt;…&lt;/span&gt;</code></td><td>Conteneur invisible <b>en ligne</b> (ne passe pas à la ligne). Utilisé au TP5 pour les valeurs météo (<code>&lt;span id="p1"&gt;</code>).</td></tr>
<tr><td><code>&lt;progress value="60" max="100"&gt;</code></td><td>Barre de progression (qualité de l'air).</td></tr>
<tr><td><code>&lt;body background="…"&gt;</code></td><td>Image de fond (attribut ancien, remplacé aujourd'hui par le CSS <code>background-image</code>).</td></tr>
<tr><td><code>&lt;font size="-1"&gt;</code>, <code>&lt;i&gt;</code></td><td>Taille de police (obsolète, à faire en CSS) et italique.</td></tr>
</table>
<p class="note"><b>Bloc ou en ligne ?</b> Un élément <b>bloc</b> (<code>p, div, h1, ul, li</code>) prend toute la largeur et commence sur une nouvelle ligne. Un élément <b>en ligne</b> (<code>a, span, img, b, i</code>) reste dans le texte.</p>
<h3>Le lien avec le CSS et le JS : class et id</h3>
<ul>
<li><code>class="truc"</code> : un nom de groupe, <b>réutilisable</b> sur plusieurs balises. En CSS : <code>.truc</code>.</li>
<li><code>id="truc"</code> : un identifiant <b>unique</b> dans la page. En CSS : <code>#truc</code>. En JS : <code>document.getElementById("truc")</code>.</li>
</ul>
""")

ch("Les chemins (absolus, relatifs, web)", """
<p>Un chemin indique où se trouve un fichier. Le TP1 compare trois systèmes :</p>
<table>
<tr><th>Système</th><th>Exemple</th><th>Détail</th></tr>
<tr><td>Windows</td><td><code>c:\\dossier1\\dossier2\\mon_fichier.html</code></td><td><code>c:</code> = nom du disque ; séparateur <b>antislash</b> <code>\\</code>.</td></tr>
<tr><td>*nix (Linux)</td><td><code>/home/moi/dossier1/mon_fichier.html</code></td><td><code>/</code> = la racine (pas de lettre de lecteur) ; séparateur <b>slash</b> <code>/</code>. <code>/home/nom_utilisateur</code> est le standard pour les dossiers personnels.</td></tr>
<tr><td>Web</td><td><code>/static/images/mon_image.jpg</code></td><td><code>/</code> = la <b>racine du site</b>, qui est en réalité un dossier Linux, par exemple <code>/home/moi/www</code>.</td></tr>
</table>
<h3>Absolu ou relatif</h3>
<ul>
<li><b>Absolu</b> : part de la racine, commence par <code>/</code>. Ex. : <code>/home/jean/script</code>. Il désigne le même fichier quel que soit l'endroit où l'on est.</li>
<li><b>Relatif</b> : part du dossier où l'on se trouve. <code>./script</code> (<code>.</code> = dossier courant), <code>../css/meteo.css</code> (<code>..</code> = dossier parent), <code>static/images/fond.jpg</code>.</li>
</ul>
<p>Exemple du cours : si je suis dans <code>/home/jean</code>, alors <code>./script</code> désigne le fichier absolu <code>/home/jean/script</code>.</p>
<p class="note"><b>Piège</b> : la racine du serveur web <code>/</code> n'est <b>pas</b> la racine <code>/</code> de Linux. Pour le serveur, <code>/</code> est le dossier du site (celui qui contient <code>index.php</code> et les sous-dossiers <code>static/css</code>, <code>static/js</code>, <code>static/images</code>). Sous Apache, c'est <code>/var/www/html/</code>.</p>
<p>Arborescence des TP : <code>www/meteo.html</code>, <code>www/static/css/meteo.css</code>, <code>www/static/js/meteo.js</code>, <code>www/static/images/…</code>. Donc dans <code>meteo.html</code> : <code>src="static/images/fond.jpg"</code> (relatif) ou <code>/static/images/fond.jpg</code> (depuis la racine du site, fonctionne seulement si la page est servie par un serveur).</p>
""")

ch("CSS : sélecteurs, propriétés, positionnement (TP2)", """
<p><b>CSS</b> (<i>Cascading Style Sheets</i>, feuilles de style en cascade) est un <b>langage de description</b> de la <b>forme</b> : couleurs, tailles, positions, animations.</p>
<h3>Lier le CSS au HTML</h3>
<p>Le CSS est dans un <b>fichier séparé</b>. On le relie dans le <code>&lt;head&gt;</code> avec la balise <code>&lt;link&gt;</code> :</p>
<pre class="cmd">&lt;link rel="stylesheet" href="static/css/meteo.css"&gt;</pre>
<p><code>rel="stylesheet"</code> dit au navigateur que ce fichier est une <b>feuille de style</b> (« c'est la forme »), <code>href</code> donne le chemin.</p>
<h3>Principe : on désigne un élément, puis on dit ce qu'on en fait</h3>
<pre class="cmd">sélecteur {
    propriété: valeur;
    propriété: valeur;
}</pre>
<p>On sépare propriété et valeur par <code>:</code> et on termine chaque ligne par <code>;</code>. L'indentation n'est pas obligatoire mais rend le code lisible.</p>
<table>
<tr><th>Sélecteur</th><th>Cible</th><th>HTML correspondant</th></tr>
<tr><td><code>h1 { }</code></td><td>toutes les balises de ce nom</td><td><code>&lt;h1&gt;</code></td></tr>
<tr><td><code>.image1 { }</code></td><td>les éléments de cette <b>classe</b> (avec un <b>point</b>)</td><td><code>&lt;img class="image1"&gt;</code></td></tr>
<tr><td><code>#date { }</code></td><td>l'élément de cet <b>id</b> (avec un <b>dièse</b>)</td><td><code>&lt;p id="date"&gt;</code></td></tr>
<tr><td><code>h1:hover { }</code></td><td>l'élément quand la <b>souris est dessus</b></td><td></td></tr>
</table>
<p class="note">Oublier le point devant une classe est l'erreur n°1 : <code>truc { }</code> cherche une balise <code>&lt;truc&gt;</code> qui n'existe pas.</p>
<h3>Propriétés du TP2</h3>
<table>
<tr><th>Propriété</th><th>Rôle</th></tr>
<tr><td><code>background-color</code></td><td>couleur de fond</td></tr>
<tr><td><code>color</code></td><td>couleur du texte</td></tr>
<tr><td><code>position</code></td><td>type de positionnement</td></tr>
<tr><td><code>top, left, right, bottom</code></td><td>distance par rapport au haut, à gauche, à droite, au bas</td></tr>
<tr><td><code>text-align</code></td><td>texte à gauche (<code>left</code>), centré (<code>center</code>), à droite (<code>right</code>)</td></tr>
<tr><td><code>width, height</code></td><td>largeur, hauteur</td></tr>
<tr><td><code>font-size</code></td><td>taille de la police</td></tr>
<tr><td><code>transition, transform</code></td><td>effets et transformations (zoom, rotation…)</td></tr>
</table>
<h3>Les valeurs de position</h3>
<ul>
<li><b>static</b> : valeur par défaut, l'élément suit le flux normal. <code>top/left</code> n'ont <b>aucun effet</b>.</li>
<li><b>relative</b> : l'élément garde sa place dans le flux mais est <b>décalé par rapport à sa position normale</b>.</li>
<li><b>absolute</b> : l'élément <b>sort du flux</b> et se place par rapport à son ancêtre positionné le plus proche (ou à la page s'il n'y en a pas). C'est celui utilisé au TP.</li>
<li><b>fixed</b> : sort du flux et reste <b>fixe dans la fenêtre</b>, même quand on fait défiler.</li>
<li><b>sticky</b> : normal jusqu'à un seuil de défilement, puis collé à l'écran.</li>
</ul>
<h3>Les unités</h3>
<table>
<tr><th>Unité</th><th>Signification</th></tr>
<tr><td><code>px</code></td><td>pixel : unité <b>absolue</b>, ne change pas avec la taille de l'écran</td></tr>
<tr><td><code>%</code></td><td>pourcentage de la dimension du <b>parent</b> (le parent d'un <code>&lt;li&gt;</code> est le <code>&lt;ul&gt;</code>)</td></tr>
<tr><td><code>vw</code> / <code>vh</code></td><td>% de la <b>largeur</b> / <b>hauteur</b> de la zone d'affichage (viewport). S'adaptent quand on redimensionne la fenêtre.</td></tr>
<tr><td><code>vmin</code> / <code>vmax</code></td><td>% de la plus petite / plus grande dimension de l'affichage</td></tr>
<tr><td><code>em</code></td><td>relatif à la taille de police du parent (pour <code>font-size</code>) ou de l'élément</td></tr>
<tr><td><code>rem</code></td><td>relatif à la taille de police de l'élément <b>racine</b> (<code>html</code>)</td></tr>
</table>
<h3>Les couleurs</h3>
<ul>
<li><b>Nom</b> : <code>white</code>, <code>blue</code>, <code>red</code>… simple mais choix limité (environ 140 noms).</li>
<li><b>Hexadécimal</b> : <code>#RRVVBB</code>, 3 octets, chaque paire de <code>00</code> (0 %) à <code>FF</code> (255, 100 %). <code>#00FF00</code> = vert. Forme courte <code>#0F0</code>.</li>
<li><b>rgb(r, v, b)</b> : chaque composante de 0 à 255. <code>rgb(0, 255, 0)</code> = vert.</li>
<li><b>rgba(r, v, b, a)</b> : idem + <b>alpha</b> = opacité de 0 (transparent) à 1 (opaque). <code>rgba(0,255,0,0.5)</code> = vert à moitié transparent.</li>
</ul>
<h3>Exemple complet (titre du TP2)</h3>
<pre class="cmd">h1 {
    background-color: #4682B4;   /* bleu acier */
    color: white;
    position: relative;
    text-align: center;
    top: 5%;
    left: 0%;
}
h1:hover {                       /* couleurs inversées au survol */
    background-color: white;
    color: #4682B4;
}</pre>
<h3>Transition et transformation (zoom de la mairie)</h3>
<pre class="cmd">.image2 {
    position: absolute;
    top: 40vh; left: 5vw;
    width: 20vw;
    transition: transform 0.5s;  /* sur QUOI et en COMBIEN de temps */
}
.image2:hover {
    transform: scale(1.5);       /* zoom x1,5 au survol */
}</pre>
<p class="note">La <code>transition</code> se met dans la règle <b>normale</b> (sans <code>:hover</code>) : ainsi l'animation joue à l'aller <b>et</b> au retour. Si elle est seulement dans <code>:hover</code>, l'image « saute » brutalement quand la souris part. Valeurs de <code>transform</code> : <code>scale()</code> (zoom), <code>rotate(45deg)</code>, <code>translate(x,y)</code>.</p>
<h3>Animation @keyframes (TP3)</h3>
<pre class="cmd">@keyframes arrivee {
    from { left: -30vw; opacity: 0; }
    to   { left: 5vw;   opacity: 1; }
}
.image1 {
    position: absolute;
    animation-name: arrivee;      /* même nom que dans @keyframes */
    animation-duration: 2s;
}</pre>
<p>Le nom de l'animation doit être identique dans <code>@keyframes</code> et dans <code>animation-name</code>. On peut aussi utiliser des pourcentages (<code>0%</code>, <code>50%</code>, <code>100%</code>) à la place de <code>from</code>/<code>to</code>.</p>
<h3>La « cascade »</h3>
<p>Si plusieurs règles visent le même élément, la plus <b>spécifique</b> gagne (id &gt; classe &gt; balise), et à spécificité égale, la <b>dernière écrite</b> gagne.</p>
""")

ch("JavaScript : le langage (TP3)", """
<p><b>JavaScript (JS)</b> est un <b>langage de programmation</b> côté client, <b>interprété</b> par le navigateur (pas compilé). Il sert à <b>dynamiser</b> la page : changer un texte, une image, réagir à un clic, afficher l'heure, animer…</p>
<p>Comme C, C++ ou Python, il a des <b>structures communes</b> (variables, tableaux, conditions, boucles, fonctions) mais avec une <b>syntaxe particulière</b>.</p>
<h3>Charger le JS</h3>
<pre class="cmd">&lt;script type="text/javascript" src="static/js/meteo.js"&gt;&lt;/script&gt;</pre>
<p>Placé en fin de <code>&lt;body&gt;</code> pour que les balises existent déjà quand le script s'exécute. Au chargement, tout le code qui n'est <b>pas</b> dans une fonction est exécuté immédiatement ; le code dans une fonction attend qu'on l'appelle.</p>
<h3>Variables</h3>
<pre class="cmd">var a = 5;        // ancienne façon : portée = toute la fonction
let b = "texte";  // moderne : portée = le bloc { } où elle est déclarée
const PI = 3.14;  // constante, ne peut pas être réaffectée</pre>
<p>Une variable déclarée dans une fonction n'existe <b>qu'à l'intérieur</b> de cette fonction (variable locale). JS est <b>faiblement typé</b> : pas besoin de dire le type, il est deviné.</p>
<h3>Conversion nombre → chaîne</h3>
<p>En Python : <code>s = str(a)</code>. En JS : <code>s = a.toString();</code>. Le <code>+</code> <b>concatène</b> les chaînes mais <b>additionne</b> les nombres : <code>"chelles" + 1 + ".jpg"</code> donne <code>"chelles1.jpg"</code>, mais <code>1 + 2 + "a"</code> donne <code>"3a"</code>.</p>
<h3>Tableaux</h3>
<pre class="cmd">var T = ["lundi", "mardi", "mercredi"];   // tableau indicé
var T = Array("lundi", "mardi");
var T = new Array("lundi", "mardi");
T[0]          // "lundi" : les indices commencent à 0
T.length      // nombre d'éléments
var meteo = {"temp": 25, "hygro": 60};     // tableau associatif (comme un dictionnaire Python)
meteo["temp"] // 25</pre>
<p>En mémoire (RAM), les cases d'un tableau sont rangées les unes à la suite des autres : l'indice 0 est la première case.</p>
<h3>Boucle for</h3>
<pre class="cmd">for (let i = 0; i &lt; 5; i++) {   // départ ; condition ; pas
    tab[i] = "static/images/chelles" + (i + 1).toString() + ".jpg";
}</pre>
<p>i prend les valeurs 0, 1, 2, 3, 4. À 5, la condition <code>i &lt; 5</code> est fausse : on sort.</p>
<h3>Conditions</h3>
<pre class="cmd">if (indice &gt;= 4) { indice = 0; } else { indice++; }
// ===  égalité stricte (valeur ET type) : 1 === "1" est false
// ==   égalité avec conversion : 1 == "1" est true
// &amp;&amp; ET   ||  OU   !  NON</pre>
<h3>Fonctions</h3>
<pre class="cmd">function changer(source1) {               // nom + arguments
    var im1 = document.getElementById("image1");
    im1.src = "static/images/" + source1;
}
changer("chelles2.jpg");                  // appel
() =&gt; alert('Bonjour')                    // fonction fléchée, sans nom</pre>
<h3>Le JS est séquentiel… sauf l'asynchrone</h3>
<p>Le code s'exécute <b>dans l'ordre</b> des lignes. Mais certaines fonctions sont <b>asynchrones</b> : elles programment une action pour plus tard sans bloquer la suite.</p>
<ul>
<li><code>setTimeout(fonction, délai_ms, args…)</code> : appelle la fonction <b>une seule fois</b> après le délai.</li>
<li><code>setInterval(fonction, période_ms, args…)</code> : appelle la fonction <b>périodiquement</b>, toutes les « période » millisecondes.</li>
</ul>
<pre class="cmd">setTimeout(afficherDate, 100);      // une fois, 100 ms après le chargement
setInterval(afficherDate, 30000);   // toutes les 30 s
setInterval(changer, 1000, "chelles1.jpg");  // avec un argument
setTimeout(() =&gt; alert('Bonjour'), 1000);</pre>
<p class="note">On passe le <b>nom</b> de la fonction, <b>sans parenthèses</b> : <code>setTimeout(afficherDate, 100)</code>. Avec <code>afficherDate()</code>, on l'exécuterait tout de suite et on passerait son résultat.</p>
<h3>Les objets : exemple de Date</h3>
<p>Un <b>objet</b> contient des <b>données</b> (attributs) et des <b>fonctions</b> (méthodes). <code>new</code> crée un objet (une variable dynamique).</p>
<pre class="cmd">var date = new Date();   // objet Date = maintenant
date.getDay()       // jour de la SEMAINE : 0 = dimanche, 1 = lundi … 6 = samedi
date.getDate()      // jour du MOIS : 1 à 31
date.getMonth()     // mois : 0 = janvier … 11 = décembre  (attention !)
date.getFullYear()  // année sur 4 chiffres : 2026
date.getHours()     // 0 à 23
date.getMinutes()   // 0 à 59
date.getSeconds()</pre>
<p>Pour avoir le nom du jour : un tableau indexé par le numéro.</p>
<pre class="cmd">var tabJour = ["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"];
var tabMois = ["janvier","février","mars","avril","mai","juin","juillet",
               "août","septembre","octobre","novembre","décembre"];
tabJour[date.getDay()]   // "mardi"</pre>
""")

ch("JavaScript et la page : le DOM (TP3)", """
<p>Le <b>DOM</b> (<i>Document Object Model</i>) est la représentation de la page sous forme d'objets que le JS peut lire et modifier. <code>document</code> représente la page entière.</p>
<h3>Récupérer un élément</h3>
<table>
<tr><th>Fonction</th><th>Cherche par</th><th>Renvoie</th></tr>
<tr><td><code>document.getElementById("image1")</code></td><td>l'attribut <code>id</code></td><td><b>un</b> élément (ou <code>null</code>)</td></tr>
<tr><td><code>document.getElementsByClassName("image1")</code></td><td>l'attribut <code>class</code></td><td>une <b>liste</b> d'éléments → <code>[0]</code> pour le premier</td></tr>
<tr><td><code>document.getElementsByName("btn")</code></td><td>l'attribut <code>name</code></td><td>une liste</td></tr>
<tr><td><code>document.querySelector(".image1")</code></td><td>un sélecteur CSS</td><td>le premier trouvé</td></tr>
</table>
<p class="note">Le sujet du TP3 associe <code>class</code> à <code>getElementsByName</code> : c'est inexact. <code>getElementsByName</code> cherche l'attribut <b>name</b> ; pour une classe c'est <code>getElementsByClassName</code>. Et il faut toujours écrire <code>document.</code> devant.</p>
<h3>Modifier un élément</h3>
<pre class="cmd">var b = document.getElementById("date");
b.innerHTML = "mardi 2 septembre";   // remplace le contenu HTML de la balise
document.getElementById("image2").src = "static/images/chelles3.jpg";  // change l'image
b.style.color = "red";               // change un style CSS
document.getElementById("p4").value = 87;   // valeur d'une barre &lt;progress&gt;</pre>
<p><code>innerHTML</code> permet de <b>lire ou de modifier le contenu HTML</b> d'une balise (ce qu'il y a entre l'ouvrante et la fermante).</p>
<h3>Les événements</h3>
<p>On relie une action de l'utilisateur à une fonction JS directement dans la balise :</p>
<pre class="cmd">&lt;img src="static/images/bouton.png" onclick="mesurer()"&gt;
&lt;body onload="mesurer()"&gt;
&lt;form onsubmit="return valider()"&gt;</pre>
<table>
<tr><th>Événement</th><th>Déclenché quand…</th></tr>
<tr><td><code>onclick</code></td><td>on clique sur l'élément</td></tr>
<tr><td><code>onload</code></td><td>la page (ou l'image) a fini de charger</td></tr>
<tr><td><code>onmouseover</code> / <code>onmouseout</code></td><td>la souris entre / sort de l'élément</td></tr>
<tr><td><code>onmousemove</code></td><td>la souris bouge sur l'élément</td></tr>
<tr><td><code>onmousedown</code></td><td>on appuie sur le bouton de la souris</td></tr>
<tr><td><code>onsubmit</code></td><td>un formulaire est envoyé</td></tr>
<tr><td><code>oninput</code> / <code>onchange</code></td><td>le contenu d'un champ change</td></tr>
</table>
<h3>Code complet du TP3</h3>
<pre class="cmd">var tabJour = ["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"];
var tabMois = ["janvier","février","mars","avril","mai","juin","juillet","août",
               "septembre","octobre","novembre","décembre"];
function deux(n) { return (n &lt; 10 ? "0" : "") + n; }   // 2 -&gt; "02"

function afficherDate() {
    var date = new Date();          // recréée à chaque appel pour avoir l'heure à jour
    var myDate = tabJour[date.getDay()] + " " + deux(date.getDate()) + " "
               + tabMois[date.getMonth()] + " " + date.getFullYear()
               + " à " + date.getHours() + " h " + deux(date.getMinutes());
    document.getElementById("date").innerHTML = myDate;
}
setTimeout(afficherDate, 100);
setInterval(afficherDate, 30000);

// Diaporama
var tab = [];
for (let i = 0; i &lt; 5; i++) {
    tab[i] = "static/images/chelles" + (i + 1).toString() + ".jpg";
}
var indice_img = 0;
function changer() {
    indice_img++;
    if (indice_img &gt; 4) indice_img = 0;     // ou : indice_img = (indice_img + 1) % 5;
    document.getElementById("image2").src = tab[indice_img];
}
setInterval(changer, 2000);

// Bouton logo + compteur
var logos = ["static/images/logo1.gif", "static/images/logo2.gif"];
var nLogo = 0, compteur = 0;
function changer_logo() {
    nLogo = (nLogo + 1) % logos.length;
    document.getElementById("image1").src = logos[nLogo];
    compteur++;
    document.getElementById("compteur").innerHTML = compteur + " clic(s)";
}</pre>
<p class="note">Le modulo <code>%</code> donne le reste de la division : <code>5 % 5 = 0</code>, <code>6 % 5 = 1</code>. C'est l'astuce pour « boucler » un indice de 0 à 4.</p>
""")

ch("Les expressions régulières (regex) (TP4)", """
<p>Une <b>expression régulière</b> (regex, regexp) est un <b>motif</b> qui décrit une famille de chaînes de caractères. Elle sert à <b>rechercher</b>, <b>vérifier</b> ou <b>remplacer</b> du texte : vérifier qu'un champ ne contient que des chiffres, qu'une date est au bon format, chercher un mot dans un long texte. On l'utilise en JS, en PHP, en Python et sous Linux (<code>grep</code>, <code>sed</code>).</p>
<p>Elle mélange des caractères normaux et des <b>méta-caractères</b>, qui ont un sens spécial. On peut tester sur <code>https://regex101.com/</code>.</p>
<h3>Méta-caractères de base</h3>
<table>
<tr><th>Méta</th><th>Sens</th><th>Exemple</th></tr>
<tr><td><code>^</code></td><td>commence par (début de ligne)</td><td><code>^Bien</code></td></tr>
<tr><td><code>$</code></td><td>finit par (fin de ligne)</td><td><code>mal$</code></td></tr>
<tr><td><code>.</code></td><td>n'importe quel caractère, y compris l'espace</td><td><code>m.s</code> → mas, mos, m s</td></tr>
<tr><td><code>|</code></td><td>alternance : OU</td><td><code>chat|chien</code></td></tr>
<tr><td><code>[ ]</code></td><td>groupe : <b>un</b> caractère parmi la liste</td><td><code>[aeiouy]</code> = une voyelle</td></tr>
<tr><td><code>[^ ]</code></td><td>un caractère qui n'est <b>pas</b> dans la liste (le ^ est une négation dans [ ])</td><td><code>[^0-9]</code></td></tr>
<tr><td><code>( )</code></td><td>regroupement (pour appliquer un quantificateur à un bloc)</td><td><code>(ab)+</code></td></tr>
<tr><td><code>\\</code></td><td><b>échappement</b> : le caractère suivant perd son sens spécial</td><td><code>\\$</code> = le dollar, <code>\\.</code> = un vrai point, <code>\\?</code> = un vrai point d'interrogation</td></tr>
</table>
<h3>Intervalles et classes</h3>
<table>
<tr><th>Écriture</th><th>Équivalent</th></tr>
<tr><td><code>[a-z]</code></td><td>une minuscule de a à z</td></tr>
<tr><td><code>[A-Z]</code></td><td>une majuscule</td></tr>
<tr><td><code>[0-9]</code> = <code>\\d</code></td><td>un chiffre</td></tr>
<tr><td><code>[A-Za-z]</code></td><td>une lettre (⚠ <code>[A-z]</code> est faux : il inclut <code>[ \\ ] ^ _ `</code> qui sont entre Z et a dans la table ASCII)</td></tr>
<tr><td><code>\\w</code></td><td><code>[a-zA-Z0-9_]</code> : lettre, chiffre ou souligné</td></tr>
<tr><td><code>\\W</code>, <code>\\D</code>, <code>\\S</code></td><td>le contraire de \\w, \\d, \\s</td></tr>
<tr><td><code>\\s</code></td><td>un blanc (espace, tabulation)</td></tr>
<tr><td><code>\\n</code>, <code>\\t</code></td><td>saut de ligne, tabulation</td></tr>
<tr><td><code>\\b</code></td><td><b>frontière de mot</b> (boundary) : transition entre un caractère de mot et un non-mot. Ne consomme aucun caractère.</td></tr>
</table>
<h3>Quantificateurs (ils s'appliquent à ce qui est juste avant)</h3>
<table>
<tr><th>Quantif.</th><th>Sens</th><th>Équivalent</th></tr>
<tr><td><code>*</code></td><td>0 ou plusieurs fois (« n fois quelconque »)</td><td><code>{0,}</code></td></tr>
<tr><td><code>+</code></td><td>au moins 1 fois</td><td><code>{1,}</code></td></tr>
<tr><td><code>?</code></td><td>au plus 1 fois (0 ou 1)</td><td><code>{0,1}</code></td></tr>
<tr><td><code>{n}</code></td><td>exactement n fois</td><td></td></tr>
<tr><td><code>{min,max}</code></td><td>entre min et max fois</td><td></td></tr>
<tr><td><code>{min,}</code></td><td>au moins min fois</td><td></td></tr>
</table>
<h3>Lookahead (pour les mots de passe)</h3>
<p><code>(?=.*[A-Z])</code> = « il existe plus loin une majuscule ». Il vérifie sans consommer de caractère : on peut en enchaîner plusieurs en début de motif. <code>(?!…)</code> = « n'est pas suivi de ».</p>
<h3>Exemples du cours</h3>
<table>
<tr><th>But</th><th>Regex</th></tr>
<tr><td>mots, mois ou mais (commence par m, finit par s)</td><td><code>^m.+s$</code> (trop large : accepte « mousses ») → <code>^m[ao]is$|^mots$</code> ou <code>^m(ai|oi|ot)s$</code></td></tr>
<tr><td>date jj/mm/aaaa</td><td><code>[0-9]{2}/[0-9]{2}/[0-9]{4}</code> ou <code>([0-9]{2}/){2}[0-9]{4}</code></td></tr>
<tr><td>date plus stricte</td><td><code>^(0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/[0-9]{4}$</code></td></tr>
<tr><td>mot de 4 lettres au milieu d'une phrase</td><td><code>\\s[a-zA-Z]{4}\\s</code></td></tr>
<tr><td>mot de 4 lettres n'importe où</td><td><code>\\b[A-Za-z]{4}\\b</code></td></tr>
<tr><td>mot de 4 lettres finissant une phrase</td><td><code>\\s[a-z]{4}\\.</code></td></tr>
<tr><td>uniquement des chiffres</td><td><code>^[0-9]+$</code> ou <code>^\\d+$</code></td></tr>
<tr><td>uniquement des lettres</td><td><code>^[A-Za-z]+$</code></td></tr>
<tr><td>uniquement des minuscules</td><td><code>^[a-z]+$</code></td></tr>
<tr><td>login : lettres, chiffres, _ et rien d'autre</td><td><code>^\\w+$</code> = <code>^[a-zA-Z0-9_]+$</code></td></tr>
<tr><td>mot de passe : ≥ 8 car., 1 maj., 1 min., 1 chiffre, seuls spéciaux * et !</td><td><code>^(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])[A-Za-z0-9*!]{8,}$</code></td></tr>
<tr><td>adresse mail simple</td><td><code>^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$</code></td></tr>
</table>
<p class="note"><b>Le piège n°1</b> : sans <code>^</code> et <code>$</code>, la regex cherche le motif <b>quelque part</b> dans la chaîne. <code>/[0-9]+/</code> accepte « abc1def » (il y a un chiffre dedans). Pour vérifier une saisie <b>entière</b>, il faut ancrer : <code>/^[0-9]+$/</code>.</p>
<h3>Regex en JS</h3>
<pre class="cmd">var ch = "Une chaine a tester, une simple chaine de caractères";
var mask = /[aeiou]{2,3}n/g;      // entre / /, g = global (toutes les occurrences), i = insensible à la casse
ch.match(mask);            // ["ain", "ain"]
ch.search(mask);           // 7 : position de la 1re occurrence
ch.replace(mask, "en");    // "Une chene a tester, une simple chene de caractères"
ch.split(mask);            // ["Une ch", "e a tester, une simple ch", "e de caractères"]
mask.test(ch);             // true si le motif est trouvé</pre>
<h3>Regex en PHP</h3>
<p><code>preg_match()</code> (true/false… en fait 1/0), <code>preg_match_all()</code>, <code>preg_replace()</code>, <code>preg_grep()</code>, <code>preg_split()</code>, <code>preg_quote()</code>. Le motif doit être entouré de <b>délimiteurs</b> : <code>~ # % @</code> ou <code>/</code> (tout sauf espace et antislash). Si le délimiteur apparaît dans le motif, il faut l'échapper : <code>/http:\\/\\//</code> ; plus simple : <code>~http://~</code>.</p>
<pre class="cmd">if (preg_match('~^\\w+$~', $_POST["login"])) { … }</pre>
<h3>Sous Linux : grep</h3>
<p><code>grep [options] motif fichier</code> filtre les lignes qui contiennent le motif (chaîne ou regex). <code>grep -E</code> active les regex étendues (<code>+ ? | {} ()</code> sans antislash). Options utiles : <code>-i</code> (ignore la casse), <code>-v</code> (inverse), <code>-n</code> (numéros de ligne), <code>-c</code> (compte), <code>-o</code> (affiche seulement la partie trouvée).</p>
<pre class="cmd">grep -E '^[0-9]{2}/[0-9]{2}/[0-9]{4}$' dates.txt</pre>
""")

ch("Formulaires et contrôle de saisie en JS (TP4, TP6)", """
<h3>Un formulaire HTML</h3>
<pre class="cmd">&lt;form method="POST" action="login.php" onsubmit="return valider()"&gt;
    &lt;label for="login"&gt;Login :&lt;/label&gt;
    &lt;input type="text" id="login" name="login" required&gt;
    &lt;label for="pwd"&gt;Mot de passe :&lt;/label&gt;
    &lt;input type="password" id="pwd" name="pwd" required&gt;
    &lt;input type="submit" value="Valider"&gt;
&lt;/form&gt;</pre>
<table>
<tr><th>Élément / attribut</th><th>Rôle</th></tr>
<tr><td><code>&lt;form&gt;</code></td><td>regroupe les champs à envoyer</td></tr>
<tr><td><code>method</code></td><td><code>GET</code> (dans l'URL) ou <code>POST</code> (dans le corps de la requête)</td></tr>
<tr><td><code>action</code></td><td>le fichier PHP qui va <b>traiter</b> les données</td></tr>
<tr><td><code>onsubmit="return valider()"</code></td><td>appelle la fonction JS avant l'envoi ; si elle renvoie <code>false</code>, le formulaire n'est <b>pas</b> envoyé</td></tr>
<tr><td><code>&lt;label&gt;</code></td><td>texte qui décrit le champ (cliquer dessus active le champ grâce à <code>for</code>)</td></tr>
<tr><td><code>&lt;input type="text|password|submit|button|email|number|date"&gt;</code></td><td>champ de saisie ; <code>password</code> masque les caractères ; <code>submit</code> = bouton d'envoi</td></tr>
<tr><td><code>name</code></td><td>le <b>nom de la donnée envoyée</b> : devient la clé de <code>$_POST["…"]</code> en PHP</td></tr>
<tr><td><code>id</code></td><td>pour le JS (<code>getElementById</code>) et le CSS</td></tr>
<tr><td><code>required</code></td><td>champ obligatoire (le navigateur refuse l'envoi s'il est vide)</td></tr>
<tr><td><code>disabled</code></td><td>désactive (grise) un bouton ou un champ</td></tr>
<tr><td><code>pattern="regex"</code></td><td>regex de validation intégrée au HTML5</td></tr>
</table>
<h3>Déverrouiller le bouton d'envoi (TP4)</h3>
<pre class="cmd">&lt;input type="text" id="saisie" oninput="verifier()"&gt;
&lt;input type="submit" id="envoyer" value="Envoyer" disabled&gt;

function verifier() {
    var v = document.getElementById("saisie").value;     // .value = ce qui est tapé
    var ok = /^[0-9]+$/.test(v);                          // uniquement des chiffres
    document.getElementById("envoyer").disabled = !ok;    // déverrouille si ok
}</pre>
<h3>Pourquoi contrôler en JS si ce n'est pas sûr ?</h3>
<p>Le JS s'exécute chez le client : un pirate peut le désactiver ou le modifier (F12). Il ne garantit <b>aucune sécurité</b>. Il sert à :</p>
<ul><li>aider l'utilisateur (message immédiat, sans attendre le serveur) ;</li><li><b>ne pas surcharger le serveur</b> avec des requêtes manifestement fausses.</li></ul>
<p class="note">La vraie vérification doit <b>toujours</b> être refaite côté serveur, en PHP.</p>
<h3>La fonction valider() fournie au TP6 (et son défaut)</h3>
<pre class="cmd">function valider() {
    return true;                      // ← tout ce qui suit n'est jamais exécuté !
    var log = document.getElementById("login");
    var mdp = document.getElementById("pwd");
    if (!log.value.match(/[a-zA-Z0-9_]/) || !mdp.value.match(/[a-zA-Z0-9_]/)) {
        alert("Veuillez entrer un login/mot de passe correct, SVP");
        return false;
    }
    else { return true; }
}</pre>
<ul>
<li><code>getElementById</code> récupère les deux champs, <code>.value</code> leur contenu.</li>
<li><code>.match(regex)</code> renvoie les correspondances ou <code>null</code> si rien n'est trouvé ; <code>!</code> inverse.</li>
<li>Si l'un des deux ne correspond pas : message <code>alert()</code> et <code>return false</code> → envoi bloqué.</li>
<li><b>Défaut 1</b> : <code>return true;</code> en première ligne → la fonction sort tout de suite, le reste est du code mort.</li>
<li><b>Défaut 2</b> : la regex n'est pas ancrée : <code>/[a-zA-Z0-9_]/</code> est vraie dès qu'il y a <b>un seul</b> caractère autorisé. « jean&lt;script&gt; » passe.</li>
</ul>
<p><b>Correction</b> :</p>
<pre class="cmd">function valider() {
    var log = document.getElementById("login").value;
    var mdp = document.getElementById("pwd").value;
    var re = /^[a-zA-Z0-9_]+$/;          // ou /^\\w+$/
    if (!re.test(log) || !re.test(mdp)) {
        alert("Veuillez entrer un login/mot de passe correct, SVP");
        return false;
    }
    return true;
}</pre>
""")

ch("HTTP, AJAX, XMLHttpRequest et fetch (TP5, cours VI)", """
<h3>Le protocole HTTP</h3>
<p><b>HTTP</b> (<i>HyperText Transfer Protocol</i>) est le langage de dialogue entre le client et le serveur web. Le client envoie une <b>requête</b> sous forme de <b>chaîne de caractères</b> au format très particulier ; le serveur renvoie une <b>réponse</b>.</p>
<p>La requête passe par un réseau <b>Ethernet</b> (et IP, TCP) ; par-dessus, on « greffe » HTTP pour dialoguer avec le serveur web : c'est l'<b>encapsulation</b>. Port par défaut : <b>80</b> (HTTP) et <b>443</b> (HTTPS, chiffré).</p>
<pre class="cmd">GET /mesures.php HTTP/1.1          ← méthode, ressource, version
Host: localhost:8888
User-Agent: Firefox

HTTP/1.1 200 OK                     ← réponse : code de statut
Content-Type: text/html

25 60 1013 87</pre>
<h3>Méthodes</h3>
<ul>
<li><b>GET</b> : demande une ressource ; les paramètres sont <b>dans l'URL</b> (<code>?user=Jean</code>). Visibles, gardés dans l'historique, limités en taille. Pour lire des données.</li>
<li><b>POST</b> : envoie des données <b>dans le corps</b> de la requête, pas dans l'URL. Pour les formulaires (connexion, création de compte).</li>
</ul>
<h3>Codes de statut</h3>
<table><tr><th>Code</th><th>Sens</th></tr>
<tr><td>200</td><td>OK, succès</td></tr><tr><td>301 / 302</td><td>redirection (ce que produit <code>header('location: …')</code>)</td></tr>
<tr><td>403</td><td>accès interdit</td></tr><tr><td>404</td><td>page non trouvée</td></tr><tr><td>500</td><td>erreur interne du serveur (ex. : erreur PHP)</td></tr></table>
<h3>AJAX</h3>
<p><b>AJAX</b> (<i>Asynchronous JavaScript And XML</i>) = technique qui permet au JS de demander des données au serveur <b>sans recharger toute la page</b>. Elle est <b>asynchrone</b> : la requête part, le reste du code continue de s'exécuter, et une fonction est appelée <b>plus tard</b>, quand la réponse arrive. La page reste utilisable pendant l'attente. Au TP5, on récupère ainsi les valeurs météo de <code>mesures.php</code> en cliquant sur le bouton.</p>
<h3>Outil 1 : XMLHttpRequest</h3>
<p><code>XMLHttpRequest</code> est un <b>objet</b> qui contient des <b>données</b> (attributs : <code>readyState</code>, <code>status</code>, <code>responseText</code>…) et des <b>fonctions</b> (méthodes : <code>open()</code>, <code>send()</code>…) : tout ce qu'il faut pour envoyer une requête et recevoir la réponse, plus la gestion des erreurs (réseau indisponible, serveur non connecté…).</p>
<pre class="cmd">var xhr = new XMLHttpRequest(),
    method = "GET",
    url = "mesures.php";

function mesurer() {
    xhr.open(method, url, true);              // true = asynchrone
    xhr.onreadystatechange = function () {    // appelée à chaque changement d'état
        if (xhr.readyState === 4 &amp;&amp; xhr.status === 200) {
            console.log(xhr.responseText);    // "25 60 1013 87"
            changeValues(xhr.responseText.split(" "));
        }
    };
    xhr.send();                               // envoi de la requête
}

function changeValues(t) {                   // t = ["25","60","1013","87"]
    document.getElementById("p1").innerHTML = t[0];   // température
    document.getElementById("p2").innerHTML = t[1];   // hygrométrie
    document.getElementById("p3").innerHTML = t[2];   // pression
    document.getElementById("p4").value     = t[3];   // qualité de l'air (progress)
}</pre>
<ul>
<li><code>readyState</code> : 0 non initialisé, 1 ouvert, 2 envoyé, 3 en réception, <b>4 terminé</b>.</li>
<li><code>status</code> : code HTTP de la réponse, <b>200 = OK</b>.</li>
<li><code>responseText</code> : la réponse du serveur sous forme de <b>chaîne</b> (ici ce qu'affiche le <code>printf</code> de mesures.php).</li>
<li><code>split(" ")</code> découpe une chaîne selon un séparateur et renvoie un <b>tableau</b>.</li>
</ul>
<p class="note">Le sujet écrit <code>xhr.v === 4</code> : c'est une coquille, le vrai attribut est <code>xhr.readyState</code>.</p>
<h3>Outil 2 : fetch()</h3>
<p>Version moderne, plus courte, basée sur les <b>promesses</b> :</p>
<pre class="cmd">function mesurer() {
    fetch("mesures.php")
        .then(r =&gt; r.text())                       // quand la réponse arrive : lire le texte
        .then(t =&gt; changeValues(t.split(" ")))
        .catch(e =&gt; console.log("Erreur réseau", e));   // gestion des erreurs
}</pre>
<h3>Le mini-projet côté client : la barrière</h3>
<p>Créer une page web (HTML, CSS, JS) qui <b>pilote une barrière</b>. Le client envoie une requête HTTP au <b>serveur web</b>, qui commande la barrière par un <b>bus I2C</b>. Il faut gérer les erreurs : réseau indisponible, serveur web de la barrière non connecté.</p>
""")

ch("PHP : les bases, le serveur (TP5)", """
<p><b>PHP</b> (<i>PHP: Hypertext Preprocessor</i>) est un <b>langage de programmation côté serveur</b>. Il est <b>interprété par le serveur</b> (le moteur PHP, appelé par Apache) qui produit du <b>HTML pur</b> envoyé au navigateur. Le client ne voit jamais le code PHP.</p>
<p>Pourquoi PHP ? HTML/CSS/JS ne permettent pas de se connecter, de traiter un formulaire, d'enregistrer des données. Pour stocker durablement, il faut une <b>base de données</b> (MySQL), interrogée en <b>SQL</b>.</p>
<h3>Le serveur de développement</h3>
<pre class="cmd">mkdir www              # make directory : crée le dossier
cd www                 # change directory
sudo apt install php-cli
php -S localhost:8888  # lance le mini-serveur PHP sur le port 8888</pre>
<ul>
<li><code>php -S</code> : lance le serveur intégré. <code>localhost</code> : nom du serveur, équivalent de l'IP <b>127.0.0.1</b> (la machine elle-même, utilisable localement). <code>:</code> séparateur. <code>8888</code> : n° de port.</li>
<li>Dans le navigateur : <code>localhost:8888</code>. S'il n'y a aucun fichier, page blanche ; si le serveur ne tourne pas : « connexion impossible ».</li>
<li>Le fichier servi par défaut est <b><code>index.php</code></b> (la page d'accueil).</li>
<li>La racine du serveur est le dossier où l'on a lancé la commande (pas le <code>/</code> de Linux).</li>
</ul>
<h3>Les ports</h3>
<table><tr><th>Plage</th><th>Usage</th></tr>
<tr><td>0 – 1023</td><td>réservés (ports « bien connus » : 22 SSH, 80 HTTP, 443 HTTPS) ; il faut être root</td></tr>
<tr><td>1024 – 49151</td><td>utilisables (ports enregistrés) : 8888, 8080, 3306 MySQL</td></tr>
<tr><td>49152 – 65535</td><td>dynamiques et privés</td></tr></table>
<p>Un port est comme une <b>porte</b> par laquelle une application communique avec le réseau.</p>
<h3>Apache (TP7)</h3>
<pre class="cmd">sudo apt install libapache2-mod-php   # Apache + module PHP
# site à déposer dans /var/www/html/   →  http://localhost  (port 80)</pre>
<h3>Syntaxe</h3>
<pre class="cmd">&lt;?php                           // signature d'ouverture
    $a = 5;                     // variables : toujours avec $
    $nom = "Jean";
    echo "Bonjour " . $nom;     // . = concaténation (pas +)
    echo("&lt;h1&gt;Titre&lt;/h1&gt;");   // on peut générer du HTML
?&gt;                              // fermeture</pre>
<p>Un fichier <code>.php</code> mélange HTML et blocs <code>&lt;?php … ?&gt;</code>. Chaque instruction finit par <code>;</code>.</p>
<h3>Structures</h3>
<pre class="cmd">for ($i = 0; $i &lt; 5; $i++) { echo $i; }
while ($x &lt; 10) { $x++; }
if ($a == 5) { … } elseif ($a &gt; 5) { … } else { … }
foreach ($tableau as $valeur) { … }
foreach ($tableau as $cle =&gt; $valeur) { … }
function carre($n) { return $n * $n; }
$t = array(1, 2, 3);  $t = [1, 2, 3];
$assoc = ["login" =&gt; "Jean", "pwd" =&gt; "123"];   // tableau associatif
count($t)   // nombre d'éléments</pre>
<h3>Simple ou double quote (TP7)</h3>
<ul>
<li><code>'…'</code> : chaîne <b>brute</b>, non interprétée. <code>'Bonjour $name'</code> affiche littéralement <code>Bonjour $name</code>.</li>
<li><code>"…"</code> : chaîne <b>interprétée</b>. <code>"Bonjour $name"</code> affiche <code>Bonjour Jean</code>. Les échappements fonctionnent : <code>\\n</code> saut de ligne, <code>\\t</code> tabulation, <code>\\$</code> dollar, <code>\\"</code> guillemet.</li>
<li><code>'Bonjour M'sieur'</code> → erreur (la chaîne se ferme à M) ; il faut <code>'Bonjour M\\'sieur'</code> ou <code>"Bonjour M'sieur"</code>.</li>
<li><code>"20$"</code> → erreur ou comportement inattendu (PHP attend un nom de variable) ; il faut <code>"20\\$"</code> ou <code>'20$'</code>.</li>
</ul>
<h3>Fonctions vues au TP5</h3>
<table><tr><th>Fonction</th><th>Rôle</th></tr>
<tr><td><code>file("meteo.txt")</code></td><td>lit un fichier et renvoie un <b>tableau</b> : une case par ligne (avec le <code>\\n</code> final)</td></tr>
<tr><td><code>rand(min, max)</code></td><td>entier <b>aléatoire</b> entre min et max inclus</td></tr>
<tr><td><code>explode(" ", $chaine)</code></td><td>découpe une chaîne selon un séparateur → tableau (l'équivalent de <code>split</code> en JS)</td></tr>
<tr><td><code>printf("%s %s", $a, $b)</code></td><td>affiche une chaîne <b>formatée</b> (<code>%s</code> chaîne, <code>%d</code> entier, <code>%f</code> réel)</td></tr>
<tr><td><code>count($t)</code></td><td>nombre d'éléments d'un tableau</td></tr>
</table>
<h3>mesures.php expliqué</h3>
<pre class="cmd">&lt;?php
    $meteo = file("meteo.txt");                // tableau des lignes du fichier
    $index = rand(0, count($meteo) - 1);       // numéro de ligne au hasard (0 à 8)
    $m = explode(" ", $meteo[$index]);         // découpe la ligne : [temp, hygro, pression, air]
    printf("%s %s %s %s", $m[0], $m[1], $m[2], $m[3]);   // renvoie "25 60 1013 87"
?&gt;</pre>
<p>Globalement : il tire au hasard une ligne de relevés et renvoie ses 4 valeurs séparées par des espaces. Ce texte est la <code>responseText</code> reçue par le JS.</p>
<h3>Générer du HTML en PHP (logo aléatoire)</h3>
<pre class="cmd">&lt;?php
    $src = "static/images/logo" . rand(1, 2) . ".gif";
    echo('&lt;img class="image1" id="image1" src="' . $src . '" alt="logo" title="Bella e vita"&gt;');
?&gt;</pre>
<p>Le navigateur reçoit directement <code>&lt;img … src="static/images/logo2.gif"&gt;</code>. À chaque rechargement, le logo peut changer.</p>
""")

ch("PHP : GET, POST, formulaires et fichiers (TP5, TP6)", """
<h3>Passer des variables dans l'URL : GET</h3>
<pre class="cmd">http://localhost:8888/?user=TYSON&amp;prenom=Mike</pre>
<p><code>?</code> = début des variables, <code>nom=valeur</code>, <code>&amp;</code> = variable suivante. En PHP, on les récupère dans la <b>super-globale</b> <code>$_GET</code>, un <b>tableau associatif</b> :</p>
<pre class="cmd">$_GET["user"]    // "TYSON"
$_GET["prenom"]  // "Mike"
echo("&lt;h1&gt;RELEVES SUR CHELLES pour M. " . $_GET["user"] . " " . $_GET["prenom"] . "&lt;/h1&gt;");</pre>
<p>Un <b>tableau associatif</b> est un tableau dont les cases sont repérées par une <b>clé texte</b> (un nom) au lieu d'un numéro, comme un dictionnaire Python.</p>
<h3>Les super-globales</h3>
<p>Variables accessibles <b>partout</b>, dans tous les fichiers PHP : <code>$_GET</code>, <code>$_POST</code>, <code>$_SESSION</code>, <code>$_COOKIE</code>, <code>$_SERVER</code>, <code>$_FILES</code>.</p>
<h3>GET ou POST ?</h3>
<table><tr><th></th><th>GET</th><th>POST</th></tr>
<tr><td>Où sont les données</td><td>dans l'URL (barre d'adresse)</td><td>dans le corps de la requête HTTP</td></tr>
<tr><td>Visibles</td><td>oui, en clair, historique, favoris</td><td>non dans l'URL (mais pas chiffrées sans HTTPS)</td></tr>
<tr><td>Taille</td><td>limitée</td><td>grande</td></tr>
<tr><td>Usage</td><td>recherche, lien, lecture</td><td>connexion, création de compte, envoi de données</td></tr>
<tr><td>PHP</td><td><code>$_GET["nom"]</code></td><td><code>$_POST["nom"]</code></td></tr></table>
<p class="note">POST n'est pas « sécurisé » pour autant : les données passent en clair sur le réseau tant qu'on n'utilise pas <b>HTTPS</b>. Il évite seulement qu'elles apparaissent dans l'URL.</p>
<p>La clé de <code>$_POST</code> est l'attribut <b><code>name</code></b> du champ : <code>&lt;input name="pwd"&gt;</code> → <code>$_POST["pwd"]</code>.</p>
<h3>login.php (TP6)</h3>
<pre class="cmd">&lt;?php
$data = file("logins.txt");               // L3 : tableau des lignes "Jean 123"
foreach ($data as $d) {                   // L6 : parcourt chaque ligne
    $logs = explode(" ", $d);             // L7 : ["Jean", "123\\n"]
    $logs[1] = trim($logs[1]);            // L9 : enlève le \\n et les espaces → "123"
    if (strcmp($logs[0], $_POST["login"]) == 0
        and strcmp($logs[1], $_POST["pwd"]) == 0) {   // L11 : login ET mdp identiques ?
        header('location: meteo.php');    // L13 : redirection vers la page météo
        break;                            // on arrête la boucle
    } else {
        header('location: index.php');    // L18 : retour à la connexion
    }
}
?&gt;</pre>
<table><tr><th>Fonction</th><th>Rôle</th></tr>
<tr><td><code>file()</code></td><td>lit tout le fichier dans un tableau, une ligne par case</td></tr>
<tr><td><code>foreach</code></td><td>boucle sur chaque élément d'un tableau</td></tr>
<tr><td><code>explode()</code></td><td>découpe la ligne en [login, mdp] selon l'espace</td></tr>
<tr><td><code>trim()</code></td><td>supprime les espaces et sauts de ligne au début et à la fin (sinon "123\\n" ≠ "123")</td></tr>
<tr><td><code>strcmp(a, b)</code></td><td>compare deux chaînes : renvoie <b>0 si elles sont identiques</b>, &lt; 0 ou &gt; 0 sinon</td></tr>
<tr><td><code>header('location: …')</code></td><td>envoie un en-tête HTTP de <b>redirection</b> : le navigateur va sur l'autre page. Doit être appelé <b>avant tout affichage</b> (pas d'echo ni de HTML avant).</td></tr>
</table>
<p class="note">Pourquoi ça marche malgré le <code>header('location: index.php')</code> dans le <code>else</code> ? Chaque nouvel <code>header('location: …')</code> <b>remplace</b> le précédent. Si une ligne correspond, la dernière redirection posée est <code>meteo.php</code> et le <code>break</code> arrête tout.</p>
<h3>creation_compte.php commenté (TP6)</h3>
<pre class="cmd">&lt;?php
// Vérifie que login ET mot de passe font entre 4 et 8 caractères
// (iconv_strlen compte les caractères, même accentués)
if (iconv_strlen($_POST['login']) &gt;= 4 AND iconv_strlen($_POST['login']) &lt;= 8
    AND iconv_strlen($_POST['pwd']) &gt;= 4 AND iconv_strlen($_POST['pwd']) &lt;= 8) {
    // Lit le fichier des comptes : une ligne "login mdp" par case
    $data = file("logins.txt");
    // Indicateur : 0 = login libre, 1 = login déjà pris
    $logExist = 0;
    // Parcourt chaque compte existant
    foreach ($data as $d) {
        // Sépare login et mot de passe, enlève le saut de ligne du mdp
        $logs = explode(" ", $d);
        $logs[1] = trim($logs[1]);
        // Si le login saisi existe déjà, on lève l'indicateur
        if (strcmp($logs[0], $_POST["login"]) == 0) { $logExist = 1; }
    }
    // Login déjà utilisé : redirection vers la page d'avertissement
    if ($logExist == 1) {
        header('location: login_deja_utilise.php');
    }
    // Sinon : ouvre le fichier en mode ajout ("a" = append, écrit à la fin),
    // ajoute "login mdp\\n", ferme le fichier, puis informe l'utilisateur
    else {
        $fich = fopen("logins.txt", "a");
        fwrite($fich, $_POST["login"] . " " . $_POST["pwd"] . "\\n");
        fclose($fich);
        header('location: info_compte_cree.php');
    }
}
// Longueurs incorrectes : redirection vers la page des caractères autorisés
else {
    header('location: adv_caract_autor.php');
}
?&gt;</pre>
<p>Fichiers : <code>fopen(fichier, mode)</code> ouvre (<code>"r"</code> lecture, <code>"w"</code> écriture en écrasant, <code>"a"</code> ajout à la fin), <code>fwrite()</code> écrit, <code>fclose()</code> ferme.</p>
<h3>Découper le site : require (TP6)</h3>
<pre class="cmd">&lt;?php require("tete.php"); ?&gt;    // insère le contenu de tete.php ici
…
&lt;?php require("pied.php"); ?&gt;</pre>
<p><code>require("fic.php")</code> copie le contenu du fichier dans la page appelante <b>avant</b> l'interprétation. Avantage : l'en-tête et le pied de page sont écrits <b>une seule fois</b> et partagés par toutes les pages. Si le fichier est absent, <code>require</code> provoque une <b>erreur fatale</b> (alors que <code>include</code> ne donne qu'un avertissement).</p>
""")

ch("Sécurité, sessions et cookies (TP5, TP7)", """
<h3>La faille XSS (TP5)</h3>
<p>Le code <code>echo("… pour M. " . $_GET["user"] . "…")</code> affiche <b>sans contrôle</b> ce que l'utilisateur a mis dans l'URL. Un pirate peut donc injecter du HTML ou du JS : c'est la faille <b>XSS</b> (<i>Cross-Site Scripting</i>).</p>
<table><tr><th>Envoi</th><th>Résultat</th></tr>
<tr><td><code>?user=&lt;script&gt;alert("coucou");&lt;/script&gt;</code></td><td>une boîte « coucou » s'affiche : le script a été <b>exécuté</b></td></tr>
<tr><td><code>?user=&lt;a href="http://www.google.fr"&gt;Jean&lt;/a&gt;</code></td><td>« Jean » apparaît comme un <b>lien</b> vers Google</td></tr>
<tr><td>avec un site pirate</td><td>la victime clique en confiance (le lien est sur un site légitime) et arrive sur un faux site : vol d'identifiants (hameçonnage), virus…</td></tr>
<tr><td><code>?user=&lt;script&gt;alert(document.cookie);&lt;/script&gt;</code></td><td>rien ici car aucun cookie n'est utilisé ; mais sur un vrai site, on pourrait voler le <b>cookie de session</b> et se connecter au compte de la victime</td></tr></table>
<p><b>Protection</b> : ne jamais afficher une donnée utilisateur brute. On la transforme avec <code>htmlspecialchars()</code>, qui remplace <code>&lt; &gt; " ' &amp;</code> par des entités (<code>&amp;lt;</code>…) : le navigateur les affiche comme du texte au lieu de les exécuter.</p>
<pre class="cmd">echo "&lt;h1&gt;RELEVES SUR CHELLES pour M. " . htmlspecialchars($_GET["user"]) . "&lt;/h1&gt;";</pre>
<p class="note">Règle d'or : <b>toute donnée venant de l'utilisateur est dangereuse</b> (GET, POST, cookies). On la vérifie (regex, longueur) et on l'échappe à l'affichage.</p>
<h3>Le problème d'accès direct (TP7)</h3>
<p>Après DECONNEXION, si on tape <code>localhost:8888/meteo.php</code> dans la barre d'adresse, la page météo s'affiche quand même. Ce n'est <b>pas normal</b> : rien ne vérifie que l'utilisateur est connecté. C'est au programmeur de vérifier si une page doit être servie.</p>
<h3>Les sessions</h3>
<p>Une <b>session</b> permet de mémoriser des informations sur l'utilisateur <b>d'une page à l'autre</b>, sans redemander le mot de passe. Les données sont stockées <b>côté serveur</b> dans la super-globale <code>$_SESSION</code>. Le navigateur ne garde qu'un <b>identifiant de session</b> (dans un cookie, souvent <code>PHPSESSID</code>).</p>
<table><tr><th>Fonction</th><th>Rôle</th></tr>
<tr><td><code>session_start()</code></td><td>démarre ou reprend la session. À appeler <b>au tout début</b>, avant tout envoi au navigateur.</td></tr>
<tr><td><code>session_id()</code></td><td>renvoie l'identifiant de la session courante</td></tr>
<tr><td><code>session_name()</code></td><td>lit ou change le nom de la session (du cookie)</td></tr>
<tr><td><code>$_SESSION["cle"]</code></td><td>tableau associatif des données de session</td></tr>
<tr><td><code>session_destroy()</code></td><td>détruit la session (déconnexion)</td></tr></table>
<h3>login.php avec session</h3>
<pre class="cmd">&lt;?php
$data = file("logins.txt");
foreach ($data as $d) {
    $logs = explode(" ", $d);
    $logs[1] = trim($logs[1]);
    if (strcmp($logs[0], $_POST["login"]) == 0 and strcmp($logs[1], $_POST["pwd"]) == 0) {
        session_start();                     // démarre la session
        $_SESSION["id"] = session_id();      // mémorise l'identifiant
        $_SESSION["login"] = $_POST["login"];// mémorise le login (pour "Bonjour Jean")
        header('location: meteo.php');
        break;
    } else {
        header('location: index.php');
    }
}
?&gt;</pre>
<h3>redir.php</h3>
<pre class="cmd">&lt;?php
    session_start();                         // reprend la session
    if (session_id() != $_SESSION["id"]) {   // l'id mémorisé ne correspond pas = pas connecté
        $_SESSION["id"] = "";                // on vide l'id
        header('location: index.php');       // retour à la page de connexion
    }
?&gt;</pre>
<p>On l'ajoute avec <code>require("redir.php");</code> <b>en tout début</b> de chaque page qui ne doit être vue que connecté : <b>meteo.php</b> (la page protégée) et <b>mesures.php</b> (sinon on peut toujours lire les données en tapant son URL). <b>Pas</b> sur <code>index.php</code>, <code>login.php</code>, <code>creer_compte.php</code>, <code>creation_compte.php</code> et les pages d'information : elles doivent rester accessibles sans être connecté, sinon personne ne pourrait se connecter ni créer de compte (et index.php redirigerait vers lui-même en boucle).</p>
<p class="note">Ajouter un <code>exit;</code> après <code>header('location: …')</code> est une bonne pratique : sinon le reste de la page est quand même exécuté (et peut être envoyé).</p>
<h3>logout.php</h3>
<pre class="cmd">&lt;?php
    session_start();
    $_SESSION["id"] = "";     // efface l'identifiant mémorisé
    session_destroy();        // détruit la session
    header('location: index.php');
?&gt;</pre>
<p><b>Pourquoi <code>$_SESSION["id"] = "";</code> ?</b> <code>session_destroy()</code> détruit les données sur le serveur mais ne vide pas le tableau <code>$_SESSION</code> dans le script en cours, et le cookie peut subsister. En vidant explicitement l'id, on est certain que le test de <code>redir.php</code> échouera ensuite : l'accès direct à meteo.php renverra vers la connexion.</p>
<h3>Les cookies</h3>
<p>Un <b>cookie HTTP</b> est un petit fichier texte stocké <b>côté client</b> par le navigateur, à la demande du serveur. Il est renvoyé automatiquement au serveur à chaque requête. Usages : identifiant de session, panier, préférences, pistage publicitaire. En PHP : <code>setcookie("nom", "valeur", time()+3600);</code> et <code>$_COOKIE["nom"]</code>.</p>
<table><tr><th></th><th>Session</th><th>Cookie</th></tr>
<tr><td>Stockage</td><td>serveur</td><td>client (navigateur)</td></tr>
<tr><td>Modifiable par l'utilisateur</td><td>non</td><td>oui</td></tr>
<tr><td>Durée</td><td>jusqu'à la fermeture / destruction</td><td>date d'expiration choisie</td></tr></table>
<h3>Autres failles à connaître</h3>
<ul>
<li><b>Mots de passe en clair</b> dans <code>logins.txt</code> : en vrai, on les hache avec <code>password_hash()</code> et on vérifie avec <code>password_verify()</code>.</li>
<li><b>Injection SQL</b> (avec une base MySQL) : on utilise des requêtes préparées.</li>
<li><b>Contrôle uniquement en JS</b> : contournable, toujours revérifier en PHP.</li>
<li>Un login avec un <b>espace</b> casserait le format « login mdp » du fichier : il faut interdire les espaces (regex <code>^\\w+$</code>).</li>
</ul>
<h3>Vers MySQL</h3>
<p>Le fichier texte sera remplacé par une base <b>MySQL</b> : une table <code>comptes(login, mdp)</code>, interrogée en SQL (<code>SELECT * FROM comptes WHERE login = ?</code>) depuis PHP avec PDO ou mysqli.</p>
""")
