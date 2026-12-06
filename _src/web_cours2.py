# -*- coding: utf-8 -*-
# Cours Web réorganisé : un module = un langage, expliqué pour savoir s'en servir
from web_cours import C as OLD
old = {c['t']: c['h'] for c in OLD}
C = []
def ch(t, h): C.append({"t": t, "h": h})
ESSAI = '<p class="note">▶ <b>À essayer</b> : copie les exemples dans l\'onglet <b>Bac à sable</b> et modifie-les pour voir le résultat tout de suite.</p>'

ch("Le Web : Internet, client/serveur et langages", old["Le Web : Internet, réseaux et client/serveur"])
ch("Le codage : binaire et hexadécimal", old["Le codage : binaire et hexadécimal"])

# ---------------------------------------------------------------- HTML
ch("HTML : le cours complet", ESSAI + """
<h3>3.1 C'est quoi, HTML ?</h3>
<p><b>HTML</b> (<i>HyperText Markup Language</i>) décrit le <b>contenu</b> d'une page : titres, paragraphes, images, liens, listes, formulaires. On dit que c'est le <b>fond</b>. Ce n'est <b>pas</b> un langage de programmation : il n'y a ni variables, ni conditions, ni boucles. La mise en forme (couleurs, positions) est le rôle du <b>CSS</b> ; l'interactivité, celui du <b>JavaScript</b>.</p>
<p>Un fichier HTML est un simple fichier texte qui finit par <code>.html</code>. On l'écrit dans un éditeur (Geany, VS Code…), on <b>enregistre</b>, puis on l'ouvre dans un navigateur (Firefox). Le navigateur lit le fichier sur le disque : si tu n'as pas enregistré, tu vois l'ancienne version.</p>

<h3>3.2 Les balises</h3>
<p>Tout s'écrit avec des <b>balises</b> entre chevrons :</p>
<pre class="cmd">&lt;p&gt;Ceci est un paragraphe.&lt;/p&gt;
 ↑ balise ouvrante          ↑ balise fermante (avec un /)</pre>
<ul>
<li>La plupart des balises vont <b>par paires</b> : <code>&lt;p&gt;…&lt;/p&gt;</code>, <code>&lt;h1&gt;…&lt;/h1&gt;</code>. Le contenu est entre les deux.</li>
<li>Certaines sont <b>uniques</b> (orphelines), sans fermeture : <code>&lt;img&gt;</code>, <code>&lt;br&gt;</code>, <code>&lt;meta&gt;</code>, <code>&lt;link&gt;</code>, <code>&lt;input&gt;</code>, <code>&lt;hr&gt;</code>.</li>
<li>Les balises s'<b>imbriquent</b> : on ferme dans l'ordre inverse. <code>&lt;p&gt;&lt;b&gt;texte&lt;/b&gt;&lt;/p&gt;</code> ✓ ; <code>&lt;p&gt;&lt;b&gt;texte&lt;/p&gt;&lt;/b&gt;</code> ✗.</li>
<li>HTML ne tient pas compte de la casse (<code>&lt;P&gt;</code> = <code>&lt;p&gt;</code>) ni des espaces multiples et retours à la ligne : pour aller à la ligne, il faut une balise.</li>
</ul>

<h3>3.3 Les attributs</h3>
<p>Un <b>attribut</b> est une option placée dans la balise ouvrante, sous la forme <code>nom="valeur"</code> :</p>
<pre class="cmd">&lt;img src="static/images/chien.jpg" alt="Un chien" title="Mon chien"&gt;
&lt;a href="https://www.chelles.fr" target="_blank"&gt;Mairie&lt;/a&gt;</pre>
<p>Deux attributs existent sur <b>toutes</b> les balises et servent à les retrouver en CSS et en JS :</p>
<table><tr><th>Attribut</th><th>Règle</th><th>En CSS</th><th>En JS</th></tr>
<tr><td><code>id="date"</code></td><td><b>unique</b> dans la page</td><td><code>#date { }</code></td><td><code>document.getElementById("date")</code></td></tr>
<tr><td><code>class="image1"</code></td><td>réutilisable sur plusieurs balises</td><td><code>.image1 { }</code></td><td><code>document.getElementsByClassName("image1")</code></td></tr></table>

<h3>3.4 Le squelette obligatoire d'une page</h3>
<pre class="cmd">&lt;!doctype html&gt;
&lt;html lang="fr"&gt;
  &lt;head&gt;
    &lt;meta charset="UTF-8"&gt;
    &lt;title&gt;Météo Chelles&lt;/title&gt;
    &lt;link rel="stylesheet" href="static/css/meteo.css"&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;h1&gt;RELEVES SUR CHELLES&lt;/h1&gt;
    &lt;script src="static/js/meteo.js"&gt;&lt;/script&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre>
<table><tr><th>Ligne</th><th>Rôle</th></tr>
<tr><td><code>&lt;!doctype html&gt;</code></td><td>dit au navigateur que c'est du HTML5</td></tr>
<tr><td><code>&lt;html lang="fr"&gt;…&lt;/html&gt;</code></td><td>contient tout le document ; la langue est le français</td></tr>
<tr><td><code>&lt;head&gt;…&lt;/head&gt;</code></td><td>l'<b>en-tête</b> : informations techniques, <b>rien n'y est affiché</b> dans la page</td></tr>
<tr><td><code>&lt;meta charset="UTF-8"&gt;</code></td><td>l'encodage : permet d'afficher les accents, €, emoji (sinon « é » devient « Ã© »)</td></tr>
<tr><td><code>&lt;title&gt;</code></td><td>le titre affiché dans l'<b>onglet</b> du navigateur (et les favoris)</td></tr>
<tr><td><code>&lt;link rel="stylesheet" href="…"&gt;</code></td><td>relie la feuille de style CSS</td></tr>
<tr><td><code>&lt;body&gt;…&lt;/body&gt;</code></td><td>le <b>corps</b> : tout ce qui est affiché</td></tr>
<tr><td><code>&lt;script src="…"&gt;&lt;/script&gt;</code></td><td>charge le JavaScript, en fin de body pour que les balises existent déjà</td></tr></table>

<h3>3.5 Les balises de texte</h3>
<table><tr><th>Balise</th><th>Rôle</th><th>Exemple</th></tr>
<tr><td><code>&lt;h1&gt;</code> à <code>&lt;h6&gt;</code></td><td>titres, du plus important (h1) au moins important</td><td><code>&lt;h1&gt;RELEVES SUR CHELLES&lt;/h1&gt;</code></td></tr>
<tr><td><code>&lt;p&gt;</code></td><td>paragraphe</td><td><code>&lt;p&gt;Mesures effectuées le :&lt;/p&gt;</code></td></tr>
<tr><td><code>&lt;br&gt;</code></td><td>retour à la ligne</td><td><code>ligne 1&lt;br&gt;ligne 2</code></td></tr>
<tr><td><code>&lt;b&gt;</code> / <code>&lt;strong&gt;</code></td><td>gras / important</td><td></td></tr>
<tr><td><code>&lt;i&gt;</code> / <code>&lt;em&gt;</code></td><td>italique / emphase</td><td></td></tr>
<tr><td><code>&lt;hr&gt;</code></td><td>ligne de séparation horizontale</td><td></td></tr>
<tr><td><code>&lt;!-- … --&gt;</code></td><td>commentaire, invisible dans la page</td><td><code>&lt;!-- à finir --&gt;</code></td></tr></table>

<h3>3.6 Les listes</h3>
<pre class="cmd">&lt;ul&gt;                          &lt;ol&gt;
  &lt;li&gt;TEMPERATURE&lt;/li&gt;          &lt;li&gt;Allumer la VM&lt;/li&gt;
  &lt;li&gt;HYGROMETRIE&lt;/li&gt;          &lt;li&gt;Ouvrir un terminal&lt;/li&gt;
&lt;/ul&gt;                         &lt;/ol&gt;
liste à puces (unordered)      liste numérotée (ordered)</pre>
<p><code>&lt;li&gt;</code> (<i>list item</i>) est un élément de liste ; il doit être <b>directement</b> dans un <code>&lt;ul&gt;</code> ou un <code>&lt;ol&gt;</code>.</p>

<h3>3.7 Images et liens</h3>
<pre class="cmd">&lt;img src="static/images/logo.gif" alt="logo" title="Bella e vita"&gt;</pre>
<ul><li><code>src</code> : le chemin du fichier image (obligatoire).</li><li><code>alt</code> : texte affiché si l'image ne charge pas, lu aux malvoyants.</li><li><code>title</code> : info-bulle au survol.</li><li><code>width</code> / <code>height</code> : taille (mieux en CSS).</li></ul>
<pre class="cmd">&lt;a href="https://meteofrance.com/" target="_blank"&gt;Météo France&lt;/a&gt;</pre>
<ul><li><code>href</code> : la destination du lien (une URL ou un autre fichier : <code>href="creer_compte.php"</code>).</li><li><code>target="_blank"</code> : ouvre dans un <b>nouvel onglet</b> (avec le souligné).</li><li>Pour une <b>image cliquable</b>, on met l'image dans le lien : <code>&lt;a href="…"&gt;&lt;img src="…"&gt;&lt;/a&gt;</code>.</li></ul>

<h3>3.8 Conteneurs : div et span</h3>
<p><code>&lt;div&gt;</code> et <code>&lt;span&gt;</code> n'affichent rien par eux-mêmes : ils servent à <b>regrouper</b> pour styler ou manipuler en JS.</p>
<ul><li><code>&lt;div&gt;</code> : bloc. Ex. <code>&lt;div class="time"&gt;&lt;p&gt;…&lt;/p&gt;&lt;p id="date"&gt;…&lt;/p&gt;&lt;/div&gt;</code>.</li>
<li><code>&lt;span&gt;</code> : en ligne, à l'intérieur d'un texte. Ex. <code>TEMPERATURE : &lt;span id="p1"&gt;30&lt;/span&gt; °C</code> → le JS change seulement le nombre.</li></ul>

<h3>3.9 Bloc ou en ligne ?</h3>
<p>Un élément <b>bloc</b> (<code>h1, p, div, ul, li, form</code>) prend toute la largeur et commence sur une nouvelle ligne, avec des marges par défaut : c'est pourquoi deux <code>&lt;p&gt;</code> sont espacés sans <code>&lt;br&gt;</code>. Un élément <b>en ligne</b> (<code>a, span, img, b, i, input</code>) reste dans le flux du texte.</p>

<h3>3.10 Tableaux</h3>
<pre class="cmd">&lt;table&gt;
  &lt;tr&gt;&lt;th&gt;Mesure&lt;/th&gt;&lt;th&gt;Valeur&lt;/th&gt;&lt;/tr&gt;     ← tr = ligne, th = cellule d'en-tête
  &lt;tr&gt;&lt;td&gt;Température&lt;/td&gt;&lt;td&gt;30 °C&lt;/td&gt;&lt;/tr&gt;  ← td = cellule
&lt;/table&gt;</pre>

<h3>3.11 Formulaires</h3>
<pre class="cmd">&lt;form method="POST" action="login.php"&gt;
  &lt;label for="login"&gt;Login&lt;/label&gt;
  &lt;input type="text" id="login" name="login" placeholder="Votre login" required&gt;
  &lt;input type="password" id="pwd" name="pwd" required&gt;
  &lt;input type="submit" value="Soumettre"&gt;
&lt;/form&gt;</pre>
<table><tr><th>Élément</th><th>Rôle</th></tr>
<tr><td><code>&lt;form method action&gt;</code></td><td>regroupe les champs ; <code>method</code> = GET ou POST, <code>action</code> = fichier PHP qui reçoit les données</td></tr>
<tr><td><code>&lt;input type="…"&gt;</code></td><td><code>text</code>, <code>password</code> (caractères masqués), <code>email</code>, <code>number</code>, <code>date</code>, <code>checkbox</code>, <code>radio</code>, <code>submit</code> (bouton d'envoi), <code>button</code> (bouton pour du JS)</td></tr>
<tr><td><code>name</code></td><td>le <b>nom de la donnée envoyée</b> : devient <code>$_POST["login"]</code> en PHP</td></tr>
<tr><td><code>id</code></td><td>pour le JS et le <code>&lt;label for&gt;</code></td></tr>
<tr><td><code>placeholder</code> / <code>value</code></td><td>texte grisé d'aide / valeur du champ</td></tr>
<tr><td><code>required</code> / <code>disabled</code></td><td>champ obligatoire / champ désactivé</td></tr>
<tr><td><code>&lt;select&gt;&lt;option&gt;</code>, <code>&lt;textarea&gt;</code></td><td>liste déroulante, zone de texte multiligne</td></tr></table>

<h3>3.12 Les chemins vers les fichiers</h3>
<table><tr><th>Système</th><th>Exemple</th><th>Détail</th></tr>
<tr><td>Windows</td><td><code>c:\\dossier1\\mon_fichier.html</code></td><td><code>c:</code> = disque, séparateur <code>\\</code></td></tr>
<tr><td>Linux</td><td><code>/home/moi/dossier1/mon_fichier.html</code></td><td><code>/</code> = racine, séparateur <code>/</code></td></tr>
<tr><td>Web</td><td><code>/static/images/mon_image.jpg</code></td><td><code>/</code> = <b>racine du site</b> (un dossier comme <code>/var/www/html</code>), pas la racine de Linux</td></tr></table>
<ul><li><b>Chemin absolu</b> : commence par <code>/</code>, part de la racine. <code>/home/jean/script</code>.</li>
<li><b>Chemin relatif</b> : part du dossier où se trouve la page. <code>static/images/fond.jpg</code>, <code>./script</code> (<code>.</code> = ici), <code>../css/style.css</code> (<code>..</code> = dossier parent).</li>
<li>Dans <code>www/meteo.html</code>, l'image <code>www/static/images/fond.jpg</code> s'écrit <code>src="static/images/fond.jpg"</code>.</li></ul>

<h3>3.13 Résumé : écrire une page en 5 étapes</h3>
<ol><li>Le squelette (doctype, html, head avec meta charset et title, body).</li><li>Le contenu avec les balises (h1, p, ul/li, img, a).</li><li>Des <code>id</code>/<code>class</code> sur ce qu'il faudra styler ou modifier.</li><li>Le lien vers le CSS dans le head.</li><li>Le script JS en fin de body.</li></ol>
""")

# ---------------------------------------------------------------- CSS
ch("CSS : le cours complet", ESSAI + """
<h3>4.1 C'est quoi, CSS ?</h3>
<p><b>CSS</b> (<i>Cascading Style Sheets</i>) décrit la <b>forme</b> : couleurs, polices, tailles, positions, animations. Le HTML dit <i>quoi</i> afficher, le CSS dit <i>comment</i>.</p>
<h3>4.2 Où écrire le CSS ?</h3>
<table><tr><th>Méthode</th><th>Exemple</th><th>Quand</th></tr>
<tr><td><b>Fichier séparé</b> (la bonne méthode)</td><td><code>&lt;link rel="stylesheet" href="static/css/meteo.css"&gt;</code> dans le head</td><td>toujours : une feuille pour tout le site</td></tr>
<tr><td>Balise <code>&lt;style&gt;</code></td><td><code>&lt;style&gt; h1 { color: red; } &lt;/style&gt;</code> dans le head</td><td>tests rapides</td></tr>
<tr><td>Attribut <code>style</code></td><td><code>&lt;p style="color:red"&gt;</code></td><td>à éviter (mélange fond et forme)</td></tr></table>
<p><code>rel="stylesheet"</code> indique au navigateur que le fichier lié est une feuille de style.</p>

<h3>4.3 La syntaxe : on vise, puis on décrit</h3>
<pre class="cmd">sélecteur {
    propriété: valeur;
    propriété: valeur;
}
/* ceci est un commentaire CSS */</pre>
<p>Propriété et valeur séparées par <code>:</code>, chaque déclaration finie par <code>;</code>.</p>

<h3>4.4 Les sélecteurs : comment viser un élément</h3>
<table><tr><th>Sélecteur</th><th>Vise</th><th>HTML visé</th></tr>
<tr><td><code>h1</code></td><td>toutes les balises h1</td><td><code>&lt;h1&gt;</code></td></tr>
<tr><td><code>.image1</code></td><td>tous les éléments de classe image1 (<b>point</b>)</td><td><code>&lt;img class="image1"&gt;</code></td></tr>
<tr><td><code>#date</code></td><td>l'élément d'id date (<b>dièse</b>)</td><td><code>&lt;p id="date"&gt;</code></td></tr>
<tr><td><code>h1, h2</code></td><td>h1 <b>et</b> h2</td><td></td></tr>
<tr><td><code>ul li</code></td><td>les li <b>à l'intérieur</b> d'un ul</td><td></td></tr>
<tr><td><code>h1:hover</code></td><td>h1 quand la souris est dessus</td><td></td></tr>
<tr><td><code>*</code></td><td>tous les éléments</td><td></td></tr></table>
<p class="note">Erreur n°1 : oublier le point. <code>image1 { }</code> cherche une balise &lt;image1&gt; qui n'existe pas.</p>

<h3>4.5 Les propriétés les plus utiles</h3>
<table><tr><th>Propriété</th><th>Rôle</th><th>Exemple</th></tr>
<tr><td><code>color</code></td><td>couleur du texte</td><td><code>color: white;</code></td></tr>
<tr><td><code>background-color</code></td><td>couleur de fond</td><td><code>background-color: #4682B4;</code></td></tr>
<tr><td><code>background-image</code></td><td>image de fond</td><td><code>background-image: url("../images/fond.jpg");</code></td></tr>
<tr><td><code>font-size</code>, <code>font-family</code>, <code>font-weight</code></td><td>taille, police, graisse</td><td><code>font-size: 1.5em;</code></td></tr>
<tr><td><code>text-align</code></td><td>alignement : left, center, right</td><td><code>text-align: center;</code></td></tr>
<tr><td><code>width</code>, <code>height</code></td><td>largeur, hauteur</td><td><code>width: 20vw;</code></td></tr>
<tr><td><code>margin</code>, <code>padding</code></td><td>marge extérieure, marge intérieure</td><td><code>padding: 10px;</code></td></tr>
<tr><td><code>border</code></td><td>bordure : épaisseur, style, couleur</td><td><code>border: 2px solid black;</code></td></tr>
<tr><td><code>border-radius</code></td><td>coins arrondis</td><td><code>border-radius: 50%;</code> (rond)</td></tr>
<tr><td><code>display</code></td><td>block, inline, none (cacher), flex</td><td><code>display: none;</code></td></tr>
<tr><td><code>opacity</code></td><td>transparence de 0 à 1</td><td><code>opacity: 0.5;</code></td></tr></table>

<h3>4.6 Le modèle de boîte</h3>
<p>Chaque élément est une boîte : le <b>contenu</b>, entouré du <code>padding</code> (intérieur), de la <code>border</code>, puis de la <code>margin</code> (extérieur, qui l'éloigne des voisins).</p>

<h3>4.7 Positionner un élément</h3>
<table><tr><th>position</th><th>Comportement</th></tr>
<tr><td><b>static</b></td><td>par défaut, suit le flux ; <code>top</code>/<code>left</code> <b>n'ont aucun effet</b></td></tr>
<tr><td><b>relative</b></td><td>reste dans le flux, décalé par rapport à sa place normale</td></tr>
<tr><td><b>absolute</b></td><td>sort du flux, placé par rapport à l'ancêtre positionné (ou la page) ; utilisé au TP2</td></tr>
<tr><td><b>fixed</b></td><td>fixé dans la fenêtre, même quand on fait défiler</td></tr>
<tr><td><b>sticky</b></td><td>normal, puis collé en haut à partir d'un seuil de défilement</td></tr></table>
<pre class="cmd">.image2 {
    position: absolute;
    top: 40vh;      /* à 40 % de la hauteur de la fenêtre depuis le haut */
    left: 5vw;      /* à 5 % de la largeur depuis la gauche */
    width: 20vw;
}</pre>

<h3>4.8 Les unités</h3>
<table><tr><th>Unité</th><th>Signification</th></tr>
<tr><td><code>px</code></td><td>pixel, taille fixe</td></tr>
<tr><td><code>%</code></td><td>pourcentage du <b>parent</b></td></tr>
<tr><td><code>vw</code> / <code>vh</code></td><td>% de la <b>largeur</b> / <b>hauteur</b> de la fenêtre (s'adapte au redimensionnement)</td></tr>
<tr><td><code>vmin</code> / <code>vmax</code></td><td>% de la plus petite / plus grande dimension</td></tr>
<tr><td><code>em</code> / <code>rem</code></td><td>relatif à la police du parent / de l'élément racine</td></tr></table>

<h3>4.9 Les couleurs</h3>
<ul><li>Nom : <code>white</code>, <code>blue</code>, <code>red</code>.</li><li>Hexa <code>#RRVVBB</code> : 3 octets, de <code>00</code> à <code>FF</code> par composante. <code>#FF0000</code> rouge, <code>#4682B4</code> bleu acier.</li><li><code>rgb(70, 130, 180)</code> : composantes de 0 à 255.</li><li><code>rgba(0, 255, 0, 0.5)</code> : + <b>alpha</b>, opacité de 0 (transparent) à 1.</li></ul>

<h3>4.10 Survol, transitions, transformations</h3>
<pre class="cmd">h1 { background-color: #4682B4; color: white; }
h1:hover { background-color: white; color: #4682B4; }   /* inversé au survol */

.image2 { transition: transform 0.5s; }      /* QUOI s'anime et en COMBIEN de temps */
.image2:hover { transform: scale(1.5); }     /* zoom x1,5 */</pre>
<p><code>transform</code> : <code>scale(1.5)</code> zoom, <code>rotate(45deg)</code> rotation, <code>translate(20px, 0)</code> déplacement. Mets la <code>transition</code> dans la règle <b>normale</b> pour que l'effet joue à l'aller et au retour.</p>

<h3>4.11 Les animations @keyframes</h3>
<pre class="cmd">@keyframes arrivee {
    from { left: -30vw; opacity: 0; }
    to   { left: 5vw;   opacity: 1; }
}
.image1 {
    position: absolute;
    animation-name: arrivee;        /* même nom que @keyframes */
    animation-duration: 2s;
    animation-iteration-count: 1;   /* ou infinite */
}</pre>

<h3>4.12 La cascade : qui gagne ?</h3>
<p>Si deux règles visent le même élément : la plus <b>spécifique</b> gagne (<code>#id</code> &gt; <code>.classe</code> &gt; <code>balise</code>) ; à égalité, la <b>dernière écrite</b> gagne. Certaines propriétés (couleur, police) sont <b>héritées</b> par les enfants.</p>
""")

# ---------------------------------------------------------------- JS
ch("JavaScript : le langage", ESSAI + """
<h3>5.1 C'est quoi, JavaScript ?</h3>
<p><b>JavaScript (JS)</b> est un vrai <b>langage de programmation</b>, exécuté par le <b>navigateur</b> (côté client). Il est <b>interprété</b> : pas de compilation, le navigateur lit et exécute le code. Il sert à rendre la page <b>dynamique</b> : réagir à un clic, changer un texte ou une image, afficher l'heure, vérifier un formulaire, demander des données au serveur.</p>

<h3>5.2 Où écrire le JS ?</h3>
<pre class="cmd">&lt;!-- 1. fichier séparé (la bonne méthode), en fin de body --&gt;
&lt;script src="static/js/meteo.js"&gt;&lt;/script&gt;

&lt;!-- 2. directement dans la page --&gt;
&lt;script&gt;
    console.log("Bonjour");
&lt;/script&gt;</pre>
<p>Le code <b>hors fonction</b> s'exécute dès le chargement ; le code <b>dans une fonction</b> attend qu'on l'appelle. Pour voir les messages et les erreurs : <b>F12 → Console</b>, et <code>console.log(x)</code> pour afficher une valeur.</p>

<h3>5.3 Variables et types</h3>
<pre class="cmd">let age = 19;               // nombre (entier ou décimal : 19, 3.5)
let nom = "Jean";           // chaîne de caractères, entre " " ou ' '
let connecte = true;        // booléen : true / false
let jours = ["lun", "mar"]; // tableau
const PI = 3.14;            // constante : ne peut plus changer
var ancien = 5;             // ancienne façon, encore vue dans les TP</pre>
<ul><li><code>let</code> : variable qui n'existe que dans le bloc <code>{ }</code> où elle est déclarée. <code>var</code> : existe dans toute la fonction.</li><li>Une variable déclarée <b>dans une fonction</b> n'existe pas en dehors (variable locale). Pour garder une valeur entre deux appels (un compteur), on la déclare <b>en dehors</b>.</li><li>Pas besoin de dire le type : JS le devine (typage faible).</li></ul>

<h3>5.4 Opérateurs</h3>
<table><tr><th>Opérateur</th><th>Sens</th><th>Exemple</th></tr>
<tr><td><code>+ - * /</code></td><td>calculs</td><td><code>10 / 4</code> → 2.5</td></tr>
<tr><td><code>%</code></td><td>reste de la division (modulo)</td><td><code>7 % 3</code> → 1 ; <code>5 % 5</code> → 0</td></tr>
<tr><td><code>++</code> / <code>--</code></td><td>+1 / −1</td><td><code>compteur++</code></td></tr>
<tr><td><code>+</code> avec une chaîne</td><td><b>concaténation</b></td><td><code>"img" + 1 + ".jpg"</code> → "img1.jpg"</td></tr>
<tr><td><code>===</code> / <code>!==</code></td><td>égal / différent (valeur <b>et</b> type)</td><td><code>1 === "1"</code> → false</td></tr>
<tr><td><code>==</code></td><td>égal avec conversion</td><td><code>1 == "1"</code> → true</td></tr>
<tr><td><code>&lt; &gt; &lt;= &gt;=</code></td><td>comparaisons</td><td></td></tr>
<tr><td><code>&amp;&amp;</code> <code>||</code> <code>!</code></td><td>ET, OU, NON</td><td><code>if (a &gt; 0 &amp;&amp; a &lt; 10)</code></td></tr></table>
<p class="note">Piège : <code>1 + 2 + "a"</code> donne <code>"3a"</code> (calcul de gauche à droite), et <code>"5" + 1</code> donne <code>"51"</code>. Pour convertir : <code>Number("5")</code> ou <code>parseInt("5")</code> (chaîne → nombre) ; <code>x.toString()</code> (nombre → chaîne, comme <code>str(x)</code> en Python).</p>

<h3>5.5 Conditions</h3>
<pre class="cmd">if (temp &gt; 30) {
    message = "Chaud";
} else if (temp &gt; 15) {
    message = "Doux";
} else {
    message = "Froid";
}
let etat = (n &lt; 10) ? "0" + n : n;   // condition en une ligne (ternaire)</pre>

<h3>5.6 Boucles</h3>
<pre class="cmd">for (let i = 0; i &lt; 5; i++) {      // départ ; condition pour continuer ; pas
    console.log(i);                 // 0 1 2 3 4
}
let n = 0;
while (n &lt; 3) { n++; }              // tant que la condition est vraie
for (const j of ["lun", "mar"]) {   // parcourir un tableau
    console.log(j);
}</pre>

<h3>5.7 Fonctions</h3>
<pre class="cmd">function carre(x) {            // déclaration : nom + paramètres
    return x * x;              // renvoie un résultat
}
let r = carre(4);              // appel : r vaut 16

function direBonjour(nom) {    // fonction sans return : elle agit
    alert("Bonjour " + nom);
}
const double = (x) =&gt; x * 2;   // fonction fléchée (écriture courte)
() =&gt; alert("Bonjour")         // fonction fléchée anonyme, sans paramètre</pre>

<h3>5.8 Tableaux</h3>
<pre class="cmd">let T = ["lundi", "mardi", "mercredi"];   // ou Array(...) ou new Array(...)
T[0]              // "lundi" : le premier indice est 0
T.length          // 3
T.push("jeudi")   // ajoute à la fin
T.indexOf("mardi")// 1
T.join(", ")      // "lundi, mardi, mercredi, jeudi"
"25 60 1013".split(" ")   // ["25","60","1013"] : chaîne → tableau</pre>
<p><b>Tableau associatif / objet</b> : des cases repérées par un nom.</p>
<pre class="cmd">let meteo = { temp: 25, hygro: 60 };
meteo.temp        // 25
meteo["hygro"]    // 60</pre>

<h3>5.9 Méthodes utiles sur les chaînes</h3>
<pre class="cmd">s.length            // nombre de caractères
s.toUpperCase()     // en majuscules
s.includes("abc")   // contient ?
s.replace("a", "b") // remplace (ou avec une regex)
s.trim()            // enlève les espaces au début et à la fin
s.slice(0, 3)       // 3 premiers caractères</pre>

<h3>5.10 Les dates</h3>
<pre class="cmd">let d = new Date();   // objet Date = maintenant
d.getDay()       // jour de la SEMAINE : 0 = dimanche … 6 = samedi
d.getDate()      // jour du MOIS : 1 à 31
d.getMonth()     // mois : 0 = janvier … 11 = décembre
d.getFullYear()  // 2026
d.getHours(), d.getMinutes(), d.getSeconds()

let tabJour = ["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"];
tabJour[d.getDay()]   // le nom du jour</pre>
<p>Un <b>objet</b> regroupe des données (attributs) et des fonctions (méthodes) ; <code>new</code> le crée.</p>

<h3>5.11 Le temps : setTimeout et setInterval</h3>
<p>Le JS s'exécute ligne par ligne, mais certaines fonctions sont <b>asynchrones</b> : elles programment une action pour plus tard sans bloquer la suite.</p>
<pre class="cmd">setTimeout(afficherDate, 100);      // UNE fois, après 100 ms
setInterval(afficherDate, 30000);   // TOUTES les 30 s
setInterval(changer, 1000, "chelles1.jpg");   // avec un argument
let id = setInterval(f, 1000);  clearInterval(id);   // arrêter</pre>
<p class="note">On passe le <b>nom</b> de la fonction <b>sans parenthèses</b> : <code>setTimeout(f, 100)</code>. Avec <code>f()</code>, elle s'exécuterait tout de suite.</p>

<h3>5.12 Boîtes de dialogue</h3>
<p><code>alert("message")</code> affiche un message ; <code>confirm("Sûr ?")</code> renvoie true/false ; <code>prompt("Ton nom ?")</code> renvoie le texte saisi.</p>
""")

ch("JavaScript : agir sur la page (DOM et événements)", ESSAI + """
<p>Le <b>DOM</b> (<i>Document Object Model</i>) est la page vue par le JS : chaque balise est un <b>objet</b> qu'on peut retrouver, lire et modifier. <code>document</code> représente toute la page. Il y a toujours 3 étapes : <b>1. récupérer</b> l'élément, <b>2. lire ou modifier</b> une de ses propriétés, <b>3. le faire au bon moment</b> (événement).</p>

<h3>6.1 Étape 1 : récupérer un élément</h3>
<table><tr><th>Méthode</th><th>Cherche par</th><th>Renvoie</th></tr>
<tr><td><code>document.getElementById("date")</code></td><td>l'<code>id</code></td><td><b>un</b> élément (ou <code>null</code>)</td></tr>
<tr><td><code>document.getElementsByClassName("image1")</code></td><td>la <code>class</code></td><td>une <b>liste</b> → <code>[0]</code> pour le premier</td></tr>
<tr><td><code>document.getElementsByTagName("li")</code></td><td>le nom de balise</td><td>une liste</td></tr>
<tr><td><code>document.getElementsByName("login")</code></td><td>l'attribut <code>name</code></td><td>une liste</td></tr>
<tr><td><code>document.querySelector(".image1")</code></td><td>un <b>sélecteur CSS</b> (<code>#id</code>, <code>.classe</code>, <code>balise</code>)</td><td>le <b>premier</b> trouvé</td></tr>
<tr><td><code>document.querySelectorAll("li")</code></td><td>un sélecteur CSS</td><td><b>tous</b> (liste)</td></tr></table>
<pre class="cmd">let titre = document.getElementById("titre");
let img   = document.getElementsByClassName("image1")[0];
let items = document.querySelectorAll("ul li");     // puis items.forEach(...)</pre>

<h3>6.2 Étape 2 : lire ou modifier — innerHTML n'est PAS la seule méthode</h3>
<table><tr><th>Propriété</th><th>Sert à</th><th>Exemple</th></tr>
<tr><td><code>.innerHTML</code></td><td>le contenu <b>HTML</b> entre les balises (interprète les balises)</td><td><code>p.innerHTML = "&lt;b&gt;30&lt;/b&gt; °C";</code></td></tr>
<tr><td><code>.textContent</code></td><td>le contenu en <b>texte brut</b> (les balises s'affichent telles quelles, plus sûr)</td><td><code>p.textContent = nom;</code></td></tr>
<tr><td><code>.value</code></td><td>la valeur d'un <b>champ</b> (input, select, textarea, progress)</td><td><code>let v = champ.value;</code></td></tr>
<tr><td><code>.src</code>, <code>.href</code>, <code>.alt</code></td><td>les attributs d'une image ou d'un lien</td><td><code>img.src = "static/images/chelles3.jpg";</code></td></tr>
<tr><td><code>.style.propriete</code></td><td>un style CSS (nom en camelCase)</td><td><code>p.style.backgroundColor = "red";</code></td></tr>
<tr><td><code>.classList</code></td><td>ajouter / retirer / basculer une classe CSS</td><td><code>el.classList.add("rouge"); el.classList.toggle("cache");</code></td></tr>
<tr><td><code>.disabled</code>, <code>.checked</code>, <code>.hidden</code></td><td>désactiver un bouton, case cochée, cacher</td><td><code>bouton.disabled = true;</code></td></tr>
<tr><td><code>.setAttribute(n, v)</code> / <code>.getAttribute(n)</code></td><td>n'importe quel attribut</td><td><code>a.setAttribute("target", "_blank");</code></td></tr></table>
<p class="note"><b>innerHTML ou textContent ?</b> Utilise <code>innerHTML</code> quand tu veux insérer des balises. Pour afficher du texte venant de l'utilisateur, préfère <code>textContent</code> : avec innerHTML, un pirate pourrait injecter du code (faille XSS).</p>

<h3>6.3 Créer et supprimer des éléments</h3>
<pre class="cmd">let li = document.createElement("li");    // crée une balise &lt;li&gt;
li.textContent = "PRESSION : 1013 mB";
document.querySelector("ul").appendChild(li);   // l'ajoute à la fin de la liste
li.remove();                                     // la supprime</pre>

<h3>6.4 Étape 3 : réagir aux événements</h3>
<p>Deux façons de relier une action de l'utilisateur à une fonction :</p>
<pre class="cmd">&lt;!-- 1. dans le HTML (méthode des TP) --&gt;
&lt;img src="static/images/bouton.png" onclick="mesurer()"&gt;

// 2. en JS (méthode moderne, garde le HTML propre)
document.getElementById("btn").addEventListener("click", mesurer);
document.getElementById("btn").onclick = mesurer;</pre>
<table><tr><th>Événement (attribut / addEventListener)</th><th>Quand</th></tr>
<tr><td><code>onclick</code> / <code>"click"</code></td><td>clic</td></tr>
<tr><td><code>onload</code> / <code>"load"</code></td><td>page ou image chargée</td></tr>
<tr><td><code>onmouseover</code>, <code>onmouseout</code></td><td>souris qui entre / sort</td></tr>
<tr><td><code>onmousemove</code>, <code>onmousedown</code></td><td>souris qui bouge / bouton enfoncé</td></tr>
<tr><td><code>oninput</code> / <code>"input"</code></td><td>à chaque frappe dans un champ</td></tr>
<tr><td><code>onchange</code></td><td>champ modifié puis quitté, choix d'une liste</td></tr>
<tr><td><code>onsubmit</code></td><td>envoi d'un formulaire</td></tr>
<tr><td><code>onkeydown</code></td><td>touche du clavier</td></tr></table>

<h3>6.5 Exemple complet : la page du TP3</h3>
<pre class="cmd">var tabJour = ["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"];
var tabMois = ["janvier","février","mars","avril","mai","juin","juillet","août",
               "septembre","octobre","novembre","décembre"];
function deux(n) { return (n &lt; 10 ? "0" : "") + n; }      // 2 → "02"

function afficherDate() {
    var d = new Date();                                    // recréée à chaque appel
    document.getElementById("date").innerHTML =
        tabJour[d.getDay()] + " " + deux(d.getDate()) + " " + tabMois[d.getMonth()]
        + " " + d.getFullYear() + " à " + d.getHours() + " h " + deux(d.getMinutes());
}
setTimeout(afficherDate, 100);
setInterval(afficherDate, 30000);

// Diaporama : chelles1.jpg … chelles5.jpg
var tab = [];
for (let i = 0; i &lt; 5; i++) tab[i] = "static/images/chelles" + (i + 1) + ".jpg";
var indice = 0;
function changer() {
    indice = (indice + 1) % tab.length;                    // 0,1,2,3,4,0,1…
    document.getElementById("image2").src = tab[indice];
}
setInterval(changer, 2000);

// Bouton + compteur de clics
var compteur = 0;                                          // hors de la fonction !
function changer_logo() {
    compteur++;
    document.getElementById("compteur").textContent = compteur + " clic(s)";
}</pre>

<h3>6.6 Méthode pour toute question « fais réagir la page »</h3>
<ol><li>Donner un <code>id</code> à la balise à modifier (et au bouton).</li><li>Écrire une fonction qui récupère l'élément et change la bonne propriété (innerHTML, src, value, style…).</li><li>Brancher la fonction sur un événement (onclick, oninput) ou un minuteur (setInterval).</li><li>Tester avec F12 → Console.</li></ol>
""")

ch("JavaScript : formulaires et contrôle de saisie", old["Formulaires et contrôle de saisie en JS (TP4, TP6)"])
ch("Les expressions régulières (regex)", old["Les expressions régulières (regex) (TP4)"])
ch("HTTP et AJAX : parler au serveur en JS", old["HTTP, AJAX, XMLHttpRequest et fetch (TP5, cours VI)"])

# ---------------------------------------------------------------- PHP
ch("PHP : comprendre et démarrer", ESSAI + """
<h3>10.1 C'est quoi, PHP, et pourquoi ?</h3>
<p><b>PHP</b> est un <b>langage de programmation côté serveur</b>. HTML, CSS et JS s'exécutent dans le navigateur et ne peuvent ni enregistrer des données, ni vérifier un mot de passe de façon sûre. PHP s'exécute sur le <b>serveur</b> : il peut lire et écrire des fichiers, interroger une base de données (MySQL), gérer des comptes et des sessions.</p>
<h3>10.2 Ce qui se passe quand on demande une page .php</h3>
<ol><li>Le navigateur demande <code>http://localhost:8888/index.php</code> (requête HTTP).</li><li>Le serveur (Apache ou <code>php -S</code>) voit l'extension <code>.php</code> et donne le fichier au <b>moteur PHP</b>.</li><li>PHP exécute le code entre <code>&lt;?php</code> et <code>?&gt;</code> ; tout ce qui est hors de ces balises est recopié tel quel.</li><li>Le résultat, du <b>HTML pur</b>, est envoyé au navigateur.</li></ol>
<p class="note">Le navigateur <b>ne voit jamais le code PHP</b>, seulement ce qu'il a produit (essaie « afficher le code source » : il n'y a que du HTML). C'est pour ça qu'on ne peut pas ouvrir un fichier .php en double-cliquant dessus : il faut un serveur.</p>
<h3>10.3 Lancer un serveur</h3>
<pre class="cmd">sudo apt install php-cli     # installer PHP
mkdir www &amp;&amp; cd www          # le dossier du site
php -S localhost:8888        # lancer le mini-serveur (port 8888)
# navigateur : http://localhost:8888  → sert index.php par défaut</pre>
<ul><li><code>localhost</code> = la machine elle-même (127.0.0.1). <code>8888</code> = le port (1024 à 49151 utilisables ; 0-1023 réservés, ex. 80 pour HTTP).</li>
<li>La racine <code>/</code> du site est le dossier où on a lancé la commande.</li>
<li>En vrai : <b>Apache</b> (<code>sudo apt install libapache2-mod-php</code>), site dans <code>/var/www/html/</code>, adresse <code>http://localhost</code>.</li></ul>
<h3>10.4 Intégrer du PHP dans une page HTML</h3>
<p>Un fichier <code>.php</code> est une page HTML dans laquelle on insère des blocs PHP où l'on veut :</p>
<pre class="cmd">&lt;!doctype html&gt;
&lt;html lang="fr"&gt;
&lt;head&gt;&lt;meta charset="UTF-8"&gt;&lt;title&gt;Météo&lt;/title&gt;&lt;/head&gt;
&lt;body&gt;
    &lt;h1&gt;Bonjour &lt;?php echo "Jean"; ?&gt;&lt;/h1&gt;
    &lt;p&gt;Nous sommes le &lt;?php echo date("d/m/Y"); ?&gt;.&lt;/p&gt;
    &lt;?php
        $temp = rand(10, 35);
        echo "&lt;p&gt;Température : $temp °C&lt;/p&gt;";
    ?&gt;
    &lt;p&gt;Écriture courte : &lt;?= $temp ?&gt; °C&lt;/p&gt;
&lt;/body&gt;
&lt;/html&gt;</pre>
<ul><li><code>&lt;?php … ?&gt;</code> : ouvre et ferme un bloc PHP. Chaque instruction finit par <code>;</code>.</li>
<li><code>echo</code> écrit dans la page à cet endroit ; on peut écrire du HTML avec. <code>&lt;?= x ?&gt;</code> est un raccourci de <code>&lt;?php echo x; ?&gt;</code>.</li>
<li>Commentaires : <code>// une ligne</code>, <code># une ligne</code>, <code>/* plusieurs lignes */</code>.</li>
<li>Si le fichier ne contient que du PHP, on peut omettre le <code>?&gt;</code> final.</li></ul>
<h3>10.5 Afficher et déboguer</h3>
<pre class="cmd">echo "Bonjour";                 // affiche
print "Bonjour";                // pareil
printf("%s a %d ans", $n, $a);  // formaté : %s chaîne, %d entier, %.2f réel à 2 décimales
var_dump($t);                   // affiche type et contenu (pratique pour déboguer)
print_r($tableau);              // affiche un tableau lisiblement</pre>
<p>Erreur fréquente : page blanche ou « Parse error … line 12 » → il manque souvent un <code>;</code>, une accolade ou un guillemet à la ligne indiquée ou juste avant.</p>
""")

ch("PHP : le langage (variables, chaînes, tableaux, conditions, boucles, fonctions)", ESSAI + """
<h3>11.1 Variables</h3>
<pre class="cmd">$nom = "Jean";        // chaîne
$age = 19;            // entier
$moyenne = 12.5;      // réel (point, pas virgule)
$connecte = true;     // booléen
$rien = null;</pre>
<ul><li>Toujours un <b><code>$</code></b> devant le nom, sans espace. Sensible à la casse : <code>$Nom</code> ≠ <code>$nom</code>.</li><li>Pas de déclaration de type : la variable existe dès qu'on lui donne une valeur.</li><li><code>isset($x)</code> : la variable existe-t-elle ? <code>empty($x)</code> : est-elle vide ?</li></ul>

<h3>11.2 Opérateurs</h3>
<table><tr><th>Opérateur</th><th>Sens</th></tr>
<tr><td><code>+ - * / %</code></td><td>calculs, modulo</td></tr>
<tr><td><code>.</code></td><td><b>concaténation</b> (pas le +) : <code>"Bonjour " . $nom</code></td></tr>
<tr><td><code>.=</code></td><td>ajouter à la fin : <code>$s .= "!";</code></td></tr>
<tr><td><code>++ --</code>, <code>+=</code></td><td>incrémenter</td></tr>
<tr><td><code>==</code> / <code>===</code> / <code>!=</code></td><td>égal / égal et même type / différent</td></tr>
<tr><td><code>&amp;&amp;</code> (<code>and</code>), <code>||</code> (<code>or</code>), <code>!</code></td><td>ET, OU, NON</td></tr></table>

<h3>11.3 Les chaînes : simples ou doubles quotes</h3>
<pre class="cmd">$name = "Jean";
echo 'Bonjour $name';       // Bonjour $name     → simple quote : texte BRUT
echo "Bonjour $name";       // Bonjour Jean      → double quote : variables REMPLACÉES
echo "Bonjour {$name}s";    // accolades pour coller du texte à la variable
echo "ligne 1\\nligne 2";    // \\n saut de ligne, \\t tabulation (doubles quotes seulement)
echo 'M\\'sieur';            // échapper la quote ; ou "M'sieur"
echo "Prix : 20\\$";         // \\$ pour un vrai dollar</pre>
<p>Fonctions utiles : <code>strlen($s)</code> (longueur en octets), <code>iconv_strlen($s)</code> ou <code>mb_strlen($s)</code> (en caractères, accents compris), <code>strtoupper</code>, <code>trim</code> (enlève espaces et sauts de ligne autour), <code>explode(" ", $s)</code> (découpe en tableau), <code>implode(", ", $t)</code> (tableau → chaîne), <code>str_replace("a","b",$s)</code>, <code>strcmp($a,$b)</code> (0 si identiques).</p>

<h3>11.4 Tableaux</h3>
<pre class="cmd">// indicé (numéros à partir de 0)
$jours = ["lundi", "mardi", "mercredi"];      // ou array("lundi", …)
echo $jours[0];          // lundi
$jours[] = "jeudi";      // ajoute à la fin
echo count($jours);      // 4

// associatif (clés texte, comme un dictionnaire Python)
$compte = ["login" =&gt; "Jean", "pwd" =&gt; "123"];
echo $compte["login"];   // Jean
$compte["age"] = 19;     // ajoute une case</pre>
<p><code>in_array("mardi", $jours)</code> : présent ? <code>sort($t)</code> : trier. <code>$_GET</code>, <code>$_POST</code>, <code>$_SESSION</code> sont des tableaux associatifs.</p>

<h3>11.5 Conditions</h3>
<pre class="cmd">if ($age &gt;= 18) {
    echo "majeur";
} elseif ($age &gt;= 16) {
    echo "presque";
} else {
    echo "mineur";
}
$msg = ($age &gt;= 18) ? "majeur" : "mineur";    // ternaire
switch ($jour) { case "lundi": echo "cours"; break; default: echo "?"; }</pre>

<h3>11.6 Boucles</h3>
<pre class="cmd">for ($i = 0; $i &lt; 5; $i++) { echo $i; }           // 01234
$n = 0; while ($n &lt; 3) { $n++; }
foreach ($jours as $j) { echo "&lt;li&gt;$j&lt;/li&gt;"; }      // chaque valeur
foreach ($compte as $cle =&gt; $val) { echo "$cle = $val&lt;br&gt;"; }   // clé ET valeur
break;     // sortir de la boucle   continue;  // passer au tour suivant</pre>

<h3>11.7 Fonctions</h3>
<pre class="cmd">function carre($x) {
    return $x * $x;
}
echo carre(4);          // 16

function saluer($nom = "inconnu") {   // valeur par défaut
    return "Bonjour $nom";
}</pre>
<p>Les variables créées dans une fonction n'existent pas dehors.</p>

<h3>11.8 Générer du HTML avec une boucle (très utilisé)</h3>
<pre class="cmd">&lt;?php $mesures = ["TEMPERATURE" =&gt; 30, "HYGROMETRIE" =&gt; 50]; ?&gt;
&lt;ul&gt;
&lt;?php foreach ($mesures as $nom =&gt; $val) { ?&gt;
    &lt;li&gt;&lt;?= $nom ?&gt; : &lt;?= $val ?&gt;&lt;/li&gt;
&lt;?php } ?&gt;
&lt;/ul&gt;

&lt;?php   // logo aléatoire (TP5)
    $src = "static/images/logo" . rand(1, 2) . ".gif";
    echo '&lt;img id="image1" src="' . $src . '" alt="logo"&gt;';
?&gt;</pre>
<h3>11.9 Fonctions vues en TP</h3>
<table><tr><th>Fonction</th><th>Rôle</th></tr>
<tr><td><code>rand(a, b)</code></td><td>entier aléatoire entre a et b inclus</td></tr>
<tr><td><code>count($t)</code></td><td>nombre d'éléments</td></tr>
<tr><td><code>explode(" ", $s)</code></td><td>chaîne → tableau (comme <code>split</code> en JS)</td></tr>
<tr><td><code>trim($s)</code></td><td>enlève espaces et <code>\\n</code> autour</td></tr>
<tr><td><code>strcmp($a, $b)</code></td><td>compare : <b>0</b> si identiques</td></tr>
<tr><td><code>printf()</code></td><td>affichage formaté</td></tr>
<tr><td><code>date("d/m/Y H:i")</code></td><td>date du jour formatée</td></tr>
<tr><td><code>file()</code>, <code>fopen/fwrite/fclose</code></td><td>lire / écrire des fichiers (chapitre suivant)</td></tr></table>
""")

ch("PHP : formulaires, GET, POST, fichiers, require", old["PHP : GET, POST, formulaires et fichiers (TP5, TP6)"] + """
<h3>Le schéma complet d'un formulaire</h3>
<ol><li><code>index.php</code> affiche le formulaire : <code>&lt;form method="POST" action="login.php"&gt;</code> avec des champs <code>name="login"</code> et <code>name="pwd"</code>.</li><li>(Optionnel) le JS vérifie la saisie avec <code>onsubmit="return valider()"</code>.</li><li>Le navigateur envoie la requête à <code>login.php</code> avec les données.</li><li><code>login.php</code> lit <code>$_POST["login"]</code> et <code>$_POST["pwd"]</code>, compare avec <code>logins.txt</code>.</li><li>Il <b>redirige</b> avec <code>header('location: meteo.php')</code> ou vers <code>index.php</code>.</li></ol>
<h3>Lire mesures.php</h3>
<pre class="cmd">&lt;?php
    $meteo = file("meteo.txt");                 // tableau des lignes
    $index = rand(0, count($meteo) - 1);        // une ligne au hasard
    $m = explode(" ", $meteo[$index]);          // [temp, hygro, pression, air]
    printf("%s %s %s %s", $m[0], $m[1], $m[2], $m[3]);
?&gt;</pre>
""")
ch("PHP : sessions, cookies et sécurité", old["Sécurité, sessions et cookies (TP5, TP7)"])
