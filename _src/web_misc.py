# -*- coding: utf-8 -*-
# QCM (bonne réponse en premier), exercices, pièges, DS blanc, mémo — Web (Cecco)
Q = []
def q(c, txt, o, e): Q.append({"c": c, "q": txt, "o": o, "e": e})

G = "Web & réseaux"
q(G, "Internet, c'est :", ["un réseau de réseaux", "le Web", "un navigateur", "un langage"], "Inter-network : un réseau de réseaux. Le Web n'est qu'un service qui l'utilise.")
q(G, "Le Web est :", ["un service qui utilise Internet", "un synonyme d'Internet", "un câble sous-marin", "un protocole réseau bas niveau"], "Le Web (pages, HTTP) est un service parmi d'autres (mail, FTP, SSH).")
q(G, "Un LAN est relié en interne par :", ["un switch", "un routeur", "un serveur DNS", "un pare-feu"], "LAN = switch ; WAN = routeur.")
q(G, "Ce qui relie des LAN entre eux pour former un WAN :", ["un routeur", "un switch", "un câble USB", "un navigateur"], "Le routeur relie des réseaux différents.")
q(G, "LAN signifie :", ["Local Area Network", "Large Area Network", "Linked Access Node", "Local Access Number"], "Réseau local : salle, maison, lycée.")
q(G, "WAN signifie :", ["Wide Area Network", "Web Access Network", "Wireless Area Node", "World Applied Network"], "Réseau étendu, Internet est le plus grand.")
q(G, "Dans le modèle client/serveur, le navigateur est :", ["le client", "le serveur", "le routeur", "la base de données"], "Le client envoie la requête, le serveur répond.")
q(G, "Apache est :", ["un logiciel serveur web", "un navigateur", "un langage de programmation", "une base de données"], "Logiciel de distribution des pages, environ 80 % des serveurs.")
q(G, "Lequel est un langage côté serveur ?", ["PHP", "HTML", "CSS", "JavaScript (dans le navigateur)"], "Côté serveur : PHP, SQL. Côté client : HTML, CSS, JS.")
q(G, "Lequel est exécuté par le navigateur ?", ["JavaScript", "PHP", "SQL", "Apache"], "HTML, CSS et JS sont interprétés par le navigateur.")
q(G, "SQL sert à :", ["interroger une base de données", "mettre en forme une page", "animer une image", "décrire le contenu"], "SQL interroge la base (MySQL).")
q(G, "Le code PHP d'une page :", ["n'est jamais envoyé au navigateur", "est visible avec F12", "est exécuté par Firefox", "est stocké dans un cookie"], "Le serveur l'exécute et n'envoie que le résultat (HTML).")

G = "Codage"
q(G, "10011 en binaire vaut en décimal :", ["19", "17", "21", "35"], "16 + 2 + 1 = 19.")
q(G, "Combien de valeurs sur 1 octet ?", ["256", "255", "128", "8"], "2^8 = 256 valeurs, de 0 à 255.")
q(G, "En hexadécimal, D vaut :", ["13", "12", "14", "11"], "A=10, B=11, C=12, D=13, E=14, F=15.")
q(G, "20 en décimal s'écrit en hexa :", ["14", "20", "1A", "12"], "1×16 + 4 = 20.")
q(G, "33 en décimal s'écrit en hexa :", ["21", "33", "1F", "2A"], "2×16 + 1 = 33.")
q(G, "FF en hexa vaut :", ["255", "256", "15", "100"], "15×16 + 15 = 255.")
q(G, "Un chiffre hexadécimal correspond à :", ["4 bits", "8 bits", "2 bits", "16 bits"], "Un quartet ; 2 chiffres hexa = 1 octet.")
q(G, "Les 2 états du binaire dans le cours :", ["0 V et 5 V", "0 V et 230 V", "-5 V et +5 V", "1 V et 2 V"], "« 0 » (0 V) et « 1 » (5 V).")
q(G, "45 en binaire :", ["101101", "110101", "100101", "101011"], "32 + 8 + 4 + 1 = 45.")

G = "HTML"
q(G, "HTML est :", ["un langage de description (balisage)", "un langage de programmation", "un langage de style", "un serveur"], "Il décrit le fond, sans variables ni boucles.")
q(G, "HTML définit :", ["le fond (le contenu)", "la forme", "les animations", "la base de données"], "Fond = HTML, forme = CSS.")
q(G, "Une balise fermante s'écrit :", ["</body>", "<body/>", "<\\body>", "<end body>"], "Avec un slash après le chevron.")
q(G, "Laquelle est une balise unique (sans fermeture) ?", ["<img>", "<p>", "<div>", "<ul>"], "Aussi : br, meta, link, input, hr.")
q(G, "<!doctype html> indique :", ["que le document est en HTML5", "le titre de la page", "l'encodage", "le début du body"], "Déclaration du type de document.")
q(G, "Le contenu affiché de la page est dans :", ["<body>", "<head>", "<title>", "<meta>"], "head = en-tête technique non affiché.")
q(G, "<title> s'affiche :", ["dans l'onglet du navigateur", "en haut de la page en gros", "dans le pied de page", "nulle part"], "Et dans les favoris / moteurs de recherche.")
q(G, "<meta charset=\"UTF-8\"> sert à :", ["définir l'encodage des caractères", "lier le CSS", "définir le titre", "charger le JS"], "Pour les accents, €, emoji.")
q(G, "<ul> crée :", ["une liste à puces non ordonnée", "une liste numérotée", "un tableau", "un lien"], "Unordered List ; ol = numérotée.")
q(G, "<li> est :", ["un élément de liste", "un lien", "une ligne de tableau", "un label"], "List Item, dans ul ou ol.")
q(G, "<br> sert à :", ["sauter une ligne", "mettre en gras", "faire une bordure", "insérer une image"], "Balise unique de saut de ligne.")
q(G, "La balise d'un hyperlien :", ["<a>", "<link>", "<href>", "<url>"], "<a href=\"…\">. link sert à lier un fichier (CSS) dans le head.")
q(G, "L'attribut qui donne la cible d'un lien :", ["href", "src", "target", "alt"], "href = URL cible ; src = source d'une image.")
q(G, "target=\"_blank\" :", ["ouvre le lien dans un nouvel onglet", "rend le lien invisible", "ouvre le lien dans la même page", "désactive le lien"], "La bonne valeur est _blank avec le souligné.")
q(G, "L'attribut src d'une image indique :", ["le chemin du fichier image", "le texte de remplacement", "l'info-bulle", "la taille"], "alt = texte de remplacement, title = info-bulle.")
q(G, "L'attribut alt d'une image :", ["texte affiché si l'image ne charge pas", "info-bulle au survol", "chemin de l'image", "largeur"], "Utile aussi pour l'accessibilité.")
q(G, "Pourquoi deux <p> successifs sont-ils espacés sans <br> ?", ["p est un bloc avec des marges par défaut", "le navigateur ajoute un br caché", "c'est un bug", "à cause du CSS de Firefox seulement"], "Élément de type bloc, marges haut/bas.")
q(G, "<div> est :", ["un conteneur invisible de type bloc", "un séparateur horizontal", "un titre", "un formulaire"], "Sert à regrouper pour le CSS.")
q(G, "<span> est :", ["un conteneur invisible en ligne", "un conteneur bloc", "un saut de ligne", "un titre"], "Ne passe pas à la ligne.")
q(G, "<h1> est :", ["un titre de niveau 1", "un en-tête de tableau", "une ligne horizontale", "le head"], "h1 à h6.")
q(G, "Un id doit être :", ["unique dans la page", "réutilisé plusieurs fois", "identique à la classe", "en majuscules"], "class est réutilisable, id est unique.")
q(G, "Où placer la balise <link> du CSS ?", ["dans le <head>", "à la fin du <body>", "dans un <p>", "après </html>"], "Le CSS se charge dans l'en-tête.")
q(G, "Firefox ouvrant meteo.html en local (TP1) :", ["n'est pas en client/serveur", "utilise Apache", "exécute du PHP", "passe par le port 80"], "Il lit le fichier sur le disque.")
q(G, "<progress value=60 max=\"100\"> affiche :", ["une barre de progression à 60 %", "un compteur 60", "un champ de saisie", "une image"], "Utilisé pour la qualité de l'air.")
q(G, "Élément de type en ligne :", ["<a>", "<p>", "<div>", "<ul>"], "a, span, img, b, i sont en ligne.")

G = "Chemins"
q(G, "Un chemin absolu sous Linux commence par :", ["/", "./", "../", "~"], "La racine.")
q(G, "./script désigne :", ["script dans le dossier courant", "script à la racine", "script dans le dossier parent", "script dans le home de root"], ". = dossier courant.")
q(G, ".. désigne :", ["le dossier parent", "le dossier courant", "la racine", "le home"], "Remonter d'un niveau.")
q(G, "Dans /home/jean, ./script correspond à :", ["/home/jean/script", "/script", "/home/script", "/jean/script"], "Exemple du cours.")
q(G, "La racine « / » d'un site web est :", ["le dossier du site sur le serveur", "la racine / de Linux", "le disque C:", "le dossier /etc"], "Ex. /home/moi/www ou /var/www/html.")
q(G, "Le séparateur de dossiers sous Windows :", ["\\", "/", ":", "|"], "Antislash ; sous Linux et sur le Web : slash.")
q(G, "Dossier du site sous Apache :", ["/var/www/html/", "/etc/apache/", "/home/www/", "/usr/bin/"], "Vu au TP7.")

G = "CSS"
q(G, "CSS définit :", ["la forme", "le fond", "la base de données", "le serveur"], "Cascading Style Sheets.")
q(G, "Sélecteur d'une classe « truc » :", [".truc", "#truc", "truc", "*truc"], "Point pour une classe.")
q(G, "Sélecteur d'un id « date » :", ["#date", ".date", "date", "$date"], "Dièse pour un id.")
q(G, "h1 { } cible :", ["toutes les balises h1", "la classe h1", "l'id h1", "rien"], "Sélecteur de balise.")
q(G, "Séparateur entre propriété et valeur :", [":", "=", ";", ","], "Et ; en fin de ligne.")
q(G, "Ce qui termine une déclaration CSS :", [";", ":", ".", ","], "background-color: blue;")
q(G, "position: absolute :", ["sort l'élément du flux", "garde l'élément dans le flux", "le fixe à l'écran pendant le défilement", "n'a aucun effet"], "Placé par rapport à l'ancêtre positionné.")
q(G, "position: fixed :", ["reste fixe dans la fenêtre même en défilant", "décale par rapport à la position normale", "valeur par défaut", "cache l'élément"], "Ex. : une barre de menu toujours visible.")
q(G, "Valeur par défaut de position :", ["static", "relative", "absolute", "fixed"], "top/left n'ont alors aucun effet.")
q(G, "position: relative :", ["décale l'élément par rapport à sa position normale", "sort l'élément du flux", "le colle en haut", "le centre"], "Il garde sa place dans le flux.")
q(G, "1vw vaut :", ["1 % de la largeur de la zone d'affichage", "1 pixel", "1 % du parent", "la taille de police"], "vh = hauteur.")
q(G, "L'unité % est relative :", ["au parent", "à l'écran", "à la police", "au pixel"], "Le parent d'un li est le ul.")
q(G, "Unité absolue :", ["px", "%", "vw", "em"], "Le pixel ne s'adapte pas.")
q(G, "rem est relatif à :", ["la police de l'élément racine", "la police du parent", "la largeur de l'écran", "la hauteur de l'écran"], "em = parent.")
q(G, "#FF0000 est :", ["rouge", "vert", "bleu", "noir"], "RR = FF, VV = 00, BB = 00.")
q(G, "#000000 est :", ["noir", "blanc", "rouge", "gris"], "Aucune lumière.")
q(G, "#FFFFFF est :", ["blanc", "noir", "jaune", "bleu"], "Toutes les composantes au maximum.")
q(G, "rgba(0,255,0,0.5) :", ["vert à moitié transparent", "vert foncé", "rouge transparent", "noir"], "a = alpha (opacité 0 à 1).")
q(G, "Une couleur hexa code sur :", ["3 octets", "1 octet", "2 octets", "4 bits"], "Une paire par composante R, V, B.")
q(G, "Propriété de la couleur du texte :", ["color", "font-color", "text-color", "background-color"], "background-color = fond.")
q(G, "Centrer un texte :", ["text-align: center;", "align: center;", "center: text;", "position: center;"], "left, center, right.")
q(G, ":hover s'applique :", ["quand la souris est sur l'élément", "au clic", "au chargement", "quand on tape au clavier"], "h1:hover { … }.")
q(G, "Où mettre transition pour un effet à l'aller ET au retour ?", ["dans la règle normale (sans :hover)", "seulement dans :hover", "dans le HTML", "dans @keyframes"], "Sinon l'image revient d'un coup.")
q(G, "Zoomer une image ×1,5 :", ["transform: scale(1.5);", "zoom: 150px;", "size: 1.5;", "transform: rotate(1.5);"], "scale est standard et fiable.")
q(G, "Lier une animation à @keyframes toto :", ["animation-name: toto;", "keyframes: toto;", "animation: @toto;", "transition: toto;"], "Plus animation-duration.")
q(G, "Lier le CSS au HTML :", ["<link rel=\"stylesheet\" href=\"meteo.css\">", "<style src=\"meteo.css\">", "<css href=\"meteo.css\">", "<script src=\"meteo.css\">"], "Dans le head.")
q(G, "rel=\"stylesheet\" signifie :", ["le fichier lié est une feuille de style", "le fichier est un script", "le lien est externe", "la page est relative"], "« C'est la forme ».")
q(G, "Entre id, classe et balise, la règle la plus prioritaire :", ["l'id", "la classe", "la balise", "la dernière dans tous les cas"], "Spécificité : id > classe > balise.")

G = "JavaScript"
q(G, "JS est :", ["un langage de programmation interprété par le navigateur", "un langage compilé côté serveur", "un langage de description", "une feuille de style"], "Côté client, il dynamise la page.")
q(G, "Déclarer une variable de bloc moderne :", ["let a = 5;", "variable a = 5;", "$a = 5;", "int a = 5;"], "var existe aussi ; $ c'est PHP.")
q(G, "Convertir un nombre a en chaîne en JS :", ["a.toString()", "str(a)", "string(a)", "a.str()"], "str() c'est Python.")
q(G, "\"chelles\" + 1 + \".jpg\" donne :", ["\"chelles1.jpg\"", "une erreur", "\"chelles.jpg1\"", "NaN"], "+ concatène dès qu'il y a une chaîne.")
q(G, "1 + 2 + \"a\" donne :", ["\"3a\"", "\"12a\"", "erreur", "\"a3\""], "Gauche à droite : 1+2=3 puis concaténation.")
q(G, "Premier indice d'un tableau :", ["0", "1", "-1", "selon le tableau"], "T[0].")
q(G, "Nombre d'éléments d'un tableau T :", ["T.length", "T.size()", "count(T)", "len(T)"], "count() c'est PHP, len() Python.")
q(G, "for (let i = 0; i < 5; i++) fait :", ["5 tours (i de 0 à 4)", "6 tours", "4 tours", "une boucle infinie"], "À 5, la condition est fausse.")
q(G, "setTimeout(f, 1000) :", ["appelle f une fois après 1 s", "appelle f toutes les secondes", "appelle f 1000 fois", "attend que l'utilisateur clique"], "setInterval = périodique.")
q(G, "Rafraîchir l'heure toutes les 30 s :", ["setInterval(afficherDate, 30000);", "setTimeout(afficherDate, 30);", "setInterval(afficherDate(), 30);", "repeat(afficherDate, 30);"], "En millisecondes, nom sans parenthèses.")
q(G, "Pourquoi setTimeout(afficherDate, 100) et pas setTimeout(afficherDate(), 100) ?", ["avec () la fonction s'exécute tout de suite", "c'est pareil", "les () sont interdites en JS", "pour aller plus vite"], "On passe la fonction, pas son résultat.")
q(G, "() => alert('Bonjour') est :", ["une fonction fléchée anonyme", "une comparaison", "une erreur de syntaxe", "un tableau"], "Fonction sans nom.")
q(G, "new Date() crée :", ["un objet date (maintenant)", "une chaîne de date", "un nombre de secondes", "une erreur"], "Objet avec données et méthodes.")
q(G, "getDay() renvoie le dimanche :", ["0", "1", "7", "\"dimanche\""], "0 = dimanche … 6 = samedi.")
q(G, "getMonth() renvoie pour janvier :", ["0", "1", "\"janvier\"", "12"], "Les mois vont de 0 à 11.")
q(G, "Le jour du mois (1 à 31) :", ["getDate()", "getDay()", "getMonth()", "getDays()"], "getDay = jour de la semaine.")
q(G, "L'année sur 4 chiffres :", ["getFullYear()", "getYear()", "getAnnee()", "getDate()"], "getYear est obsolète.")
q(G, "Égalité stricte (valeur et type) :", ["===", "==", "=", "!="], "1 === \"1\" est false.")
q(G, "En JS, le code s'exécute :", ["séquentiellement, sauf les fonctions asynchrones", "en parallèle toujours", "à l'envers", "seulement au clic"], "setTimeout, XMLHttpRequest sont asynchrones.")
q(G, "5 % 5 vaut :", ["0", "1", "5", "25"], "Reste de la division : utile pour boucler un indice.")
q(G, "Une variable déclarée dans une fonction :", ["n'existe qu'à l'intérieur", "est globale", "est un cookie", "est envoyée au serveur"], "Variable locale.")
q(G, "Où inclure le script JS ?", ["<script src=\"…\"></script>, souvent en fin de body", "<link rel=\"script\">", "<js src=\"…\">", "dans le CSS"], "Les balises existent alors déjà.")

G = "DOM & événements"
q(G, "document.getElementById(\"x\") renvoie :", ["l'élément dont l'id vaut x", "tous les éléments de classe x", "le texte x", "un tableau vide"], "null si rien trouvé.")
q(G, "Récupérer les éléments d'une classe :", ["getElementsByClassName", "getElementsByName", "getElementById", "getClass"], "getElementsByName cherche l'attribut name.")
q(G, "getElementsByName cherche :", ["l'attribut name", "l'attribut class", "l'attribut id", "le nom de la balise"], "Le sujet du TP3 se trompe à ce sujet.")
q(G, "innerHTML permet :", ["de lire ou modifier le contenu HTML d'une balise", "de changer le CSS", "de charger une page", "de créer une variable"], "b.innerHTML = myDate;")
q(G, "Changer l'image d'une balise img :", ["el.src = \"…\";", "el.href = \"…\";", "el.innerHTML = \"…\";", "el.img = \"…\";"], "On change l'attribut src.")
q(G, "Modifier la valeur d'un <progress> :", ["el.value = 87;", "el.innerHTML = 87;", "el.src = 87;", "el.max = 87;"], "Utilisé au TP5 pour p4.")
q(G, "Lancer une fonction au clic :", ["onclick=\"f()\"", "onhover=\"f()\"", "click=\"f()\"", "href=\"f()\""], "Événement onclick.")
q(G, "Événement déclenché à la fin du chargement :", ["onload", "onclick", "onsubmit", "onmouseover"], "<body onload=\"mesurer()\">.")
q(G, "onmouseover se déclenche :", ["quand la souris entre sur l'élément", "au clic", "au chargement", "à l'envoi du formulaire"], "onmouseout = quand elle sort.")
q(G, "onsubmit=\"return valider()\" : si valider() renvoie false :", ["le formulaire n'est pas envoyé", "le formulaire est envoyé quand même", "la page se ferme", "une erreur PHP apparaît"], "Le return est indispensable.")
q(G, "DOM signifie :", ["Document Object Model", "Data Output Module", "Dynamic Object Map", "Document Order Mode"], "La page sous forme d'objets.")
q(G, "Lire le texte tapé dans un input :", [".value", ".innerHTML", ".text", ".src"], "document.getElementById(\"login\").value.")

G = "Regex"
q(G, "^ en dehors des crochets signifie :", ["commence par", "finit par", "n'importe quel caractère", "négation"], "Dans [ ], c'est une négation.")
q(G, "$ signifie :", ["finit par", "commence par", "un dollar", "une variable"], "\\$ pour un vrai dollar.")
q(G, ". signifie :", ["n'importe quel caractère", "un point", "fin de phrase", "un chiffre"], "\\. pour un vrai point.")
q(G, "+ signifie :", ["au moins 1 fois", "0 ou plusieurs fois", "0 ou 1 fois", "exactement 1 fois"], "{1,}.")
q(G, "* signifie :", ["0 ou plusieurs fois", "au moins 1 fois", "au plus 1 fois", "n'importe quel caractère"], "{0,}.")
q(G, "? signifie :", ["0 ou 1 fois", "au moins 1 fois", "0 ou plusieurs fois", "un point d'interrogation"], "{0,1}.")
q(G, "{4} signifie :", ["exactement 4 fois", "au moins 4 fois", "au plus 4 fois", "le 4e caractère"], "{min,max} pour un intervalle.")
q(G, "[aeiouy] désigne :", ["une voyelle", "la suite aeiouy", "tout sauf une voyelle", "6 caractères"], "Un seul caractère parmi la liste.")
q(G, "[^0-9] désigne :", ["un caractère qui n'est pas un chiffre", "une ligne qui commence par un chiffre", "un chiffre", "0 à 9 fois"], "^ dans les crochets = négation.")
q(G, "\\d équivaut à :", ["[0-9]", "[a-z]", "[a-zA-Z0-9_]", "un blanc"], "d comme digit.")
q(G, "\\w équivaut à :", ["[a-zA-Z0-9_]", "[a-zA-Z]", "[0-9]", "un blanc"], "Lettres, chiffres, souligné.")
q(G, "\\s désigne :", ["un blanc (espace, tabulation)", "un s", "une chaîne", "un saut de page"], "\\S = tout sauf un blanc.")
q(G, "\\b désigne :", ["une frontière de mot", "un b", "un blanc", "un retour arrière"], "Boundary : transition mot / non-mot.")
q(G, "Pourquoi [A-z] est faux pour « une lettre » ?", ["il inclut [ \\ ] ^ _ ` situés entre Z et a", "il exclut les majuscules", "il est trop court", "il ne fonctionne qu'en PHP"], "Utiliser [A-Za-z].")
q(G, "Uniquement des chiffres (saisie entière) :", ["^[0-9]+$", "[0-9]+", "^[0-9]", "[0-9]*"], "Sans ancres, « abc1 » serait accepté.")
q(G, "Uniquement des minuscules :", ["^[a-z]+$", "^[A-Z]+$", "[a-z]", "^\\w+$"], "Ancré au début et à la fin.")
q(G, "/[0-9]+/.test(\"abc1def\") renvoie :", ["true", "false", "1", "une erreur"], "Il trouve un chiffre quelque part : il faut ancrer.")
q(G, "Date jj/mm/aaaa simple :", ["[0-9]{2}/[0-9]{2}/[0-9]{4}", "[0-9]/[0-9]/[0-9]", "\\d+/\\d+", "[0-9]{4}/[0-9]{2}/[0-9]{2}"], "Ou ([0-9]{2}/){2}[0-9]{4}.")
q(G, "(?=.*[A-Z]) signifie :", ["il existe une majuscule plus loin", "commence par une majuscule", "aucune majuscule", "une majuscule exactement"], "Lookahead, ne consomme rien.")
q(G, "| dans une regex :", ["OU (alternance)", "un tube Linux", "ET", "fin de ligne"], "chat|chien.")
q(G, "\\ dans une regex :", ["échappe le caractère suivant", "désigne un dossier", "commente la ligne", "désigne un blanc"], "\\? = vrai point d'interrogation.")
q(G, "En JS, test() renvoie :", ["true ou false", "la position", "le tableau des correspondances", "la chaîne remplacée"], "mask.test(ch).")
q(G, "En JS, search() renvoie :", ["la position de la 1re occurrence", "true/false", "un tableau", "une chaîne"], "-1 si rien.")
q(G, "Le drapeau g d'une regex JS :", ["recherche toutes les occurrences", "ignore la casse", "multiligne", "grep"], "i = insensible à la casse.")
q(G, "En PHP, le motif ~^a~ utilise ~ comme :", ["délimiteur", "négation", "home", "quantificateur"], "Délimiteurs courants : ~ # % @ /.")
q(G, "Fonction PHP qui teste un motif :", ["preg_match()", "regex()", "match()", "test()"], "Aussi preg_replace, preg_split…")
q(G, "grep -E active :", ["les regex étendues", "l'export", "le mode erreur", "l'encodage"], "+ ? | {} () sans antislash.")
q(G, "\\b[A-Za-z]{4}\\b trouve :", ["un mot de 4 lettres", "4 mots", "4 blancs", "un mot qui commence par b"], "Délimité par des frontières de mot.")

G = "HTTP & AJAX"
q(G, "HTTP sert à :", ["dialoguer entre client et serveur web", "mettre en forme", "stocker des fichiers", "chiffrer le disque"], "HyperText Transfer Protocol.")
q(G, "Port par défaut de HTTP :", ["80", "443", "22", "8888"], "443 = HTTPS.")
q(G, "Port par défaut de HTTPS :", ["443", "80", "21", "3306"], "Chiffré.")
q(G, "Code HTTP de succès :", ["200", "404", "500", "301"], "status === 200.")
q(G, "Code HTTP « page non trouvée » :", ["404", "200", "403", "500"], "403 = interdit, 500 = erreur serveur.")
q(G, "AJAX permet :", ["de récupérer des données sans recharger toute la page", "de compiler le JS", "de créer une base de données", "de styler la page"], "Asynchronous JavaScript And XML.")
q(G, "« Asynchrone » signifie :", ["la page continue de fonctionner, la réponse est traitée quand elle arrive", "la page se bloque jusqu'à la réponse", "la requête n'est jamais envoyée", "la requête est envoyée deux fois"], "Une fonction est rappelée plus tard.")
q(G, "xhr.readyState === 4 signifie :", ["la requête est terminée", "la requête est envoyée", "erreur 4", "4 octets reçus"], "0 à 4 ; 4 = terminé.")
q(G, "xhr.responseText contient :", ["la réponse du serveur sous forme de chaîne", "le code HTTP", "l'URL", "les cookies"], "Ex. \"25 60 1013 87\".")
q(G, "xhr.open(\"GET\", url, true) : true signifie :", ["mode asynchrone", "mode sécurisé", "réponse obligatoire", "envoi immédiat"], "false = synchrone (bloquant).")
q(G, "Ce qui envoie réellement la requête XMLHttpRequest :", ["xhr.send()", "xhr.open()", "xhr.onreadystatechange", "new XMLHttpRequest()"], "open prépare, send envoie.")
q(G, "\"25 60 1013 87\".split(\" \") donne :", ["[\"25\",\"60\",\"1013\",\"87\"]", "\"25601013 87\"", "4", "[25 60 1013 87]"], "Un tableau de chaînes.")
q(G, "L'autre outil JS pour les requêtes HTTP :", ["fetch()", "get()", "ajax()", "request()"], "Moderne, à base de promesses.")
q(G, "La requête HTTP passe sur le réseau :", ["encapsulée dans TCP/IP et Ethernet", "sans aucun autre protocole", "seulement par Wi-Fi", "dans un cookie"], "On « greffe » HTTP par-dessus.")
q(G, "Dans le mini-projet, le serveur web commande la barrière via :", ["un bus I2C", "un câble HDMI", "le Bluetooth du navigateur", "un cookie"], "Schéma du cours.")

G = "PHP"
q(G, "PHP est interprété par :", ["le serveur", "le navigateur", "le routeur", "le CSS"], "Le navigateur reçoit du HTML.")
q(G, "Une variable PHP commence par :", ["$", "@", "#", "var"], "$a, $nom.")
q(G, "Concaténation en PHP :", [".", "+", "&", ","], "\"Bonjour \" . $nom.")
q(G, "Balise d'ouverture du PHP :", ["<?php", "<php>", "<?", "<script php>"], "Fermée par ?>.")
q(G, "Lancer le mini-serveur PHP :", ["php -S localhost:8888", "php start 8888", "apache -S 8888", "php --server"], "-S = serveur intégré.")
q(G, "localhost correspond à l'IP :", ["127.0.0.1", "192.168.1.1", "0.0.0.0", "8.8.8.8"], "La machine elle-même.")
q(G, "Fichier servi par défaut :", ["index.php", "main.php", "home.html", "meteo.php"], "La page d'accueil.")
q(G, "Ports réservés au système :", ["0 à 1023", "1024 à 49151", "49152 à 65535", "8000 à 9000"], "Il faut être root.")
q(G, "Installer le PHP en ligne de commande :", ["sudo apt install php-cli", "sudo apt install php-web", "pip install php", "apt get php"], "CLI = command line.")
q(G, "file(\"meteo.txt\") renvoie :", ["un tableau, une ligne par case", "le nombre de lignes", "le nom du fichier", "true/false"], "Avec le \\n en fin de ligne.")
q(G, "rand(1, 2) renvoie :", ["1 ou 2 au hasard", "un réel entre 1 et 2", "toujours 1", "3"], "Bornes incluses.")
q(G, "explode(\" \", \"Jean 123\") donne :", ["[\"Jean\", \"123\"]", "\"Jean123\"", "2", "\"Jean\""], "Équivalent de split en JS.")
q(G, "printf(\"%s %s\", $a, $b) :", ["affiche une chaîne formatée", "lit un fichier", "compare deux chaînes", "redirige"], "%s chaîne, %d entier.")
q(G, "count($t) :", ["le nombre d'éléments du tableau", "la somme", "la longueur d'une chaîne", "le premier élément"], "rand(0, count($t)-1) = indice aléatoire.")
q(G, "trim() :", ["supprime espaces et sauts de ligne aux extrémités", "coupe la chaîne en deux", "met en majuscules", "compte les caractères"], "Sinon \"123\\n\" ≠ \"123\".")
q(G, "strcmp(\"a\", \"a\") renvoie :", ["0", "1", "true", "-1"], "0 = chaînes identiques.")
q(G, "header('location: meteo.php') :", ["redirige le navigateur", "affiche un titre", "inclut un fichier", "crée une session"], "Avant tout affichage.")
q(G, "require(\"tete.php\") :", ["insère le contenu de tete.php", "redirige vers tete.php", "télécharge tete.php", "supprime tete.php"], "Erreur fatale si absent.")
q(G, "fopen(\"logins.txt\", \"a\") ouvre en :", ["ajout (écriture à la fin)", "lecture", "écrasement", "suppression"], "\"w\" écrase, \"r\" lit.")
q(G, "'Bonjour $name' affiche :", ["Bonjour $name", "Bonjour Jean", "une erreur", "Bonjour"], "Simple quote = non interprétée.")
q(G, "\"Bonjour $name\" (avec $name = Jean) affiche :", ["Bonjour Jean", "Bonjour $name", "une erreur", "Bonjour"], "Double quote = interprétée.")
q(G, "'Bonjour M'sieur' provoque :", ["une erreur (il manque une ')", "Bonjour M'sieur", "Bonjour Msieur", "rien"], "Il faut \\' ou des doubles quotes.")
q(G, "foreach ($data as $d) :", ["parcourt chaque élément du tableau", "compte les éléments", "trie le tableau", "crée un tableau"], "$d prend chaque valeur.")
q(G, "Installer Apache avec PHP :", ["sudo apt install libapache2-mod-php", "sudo apt install apache-php", "php -S apache", "sudo apache install"], "TP7.")
q(G, "Part de marché d'Apache donnée en TP :", ["environ 80 %", "environ 10 %", "100 %", "environ 50 %"], "Chiffre du sujet.")

G = "Formulaires"
q(G, "Attribut qui indique le fichier qui traite le formulaire :", ["action", "method", "href", "target"], "action=\"login.php\".")
q(G, "Méthode qui met les données dans l'URL :", ["GET", "POST", "PUT", "SEND"], "Visibles en clair.")
q(G, "Méthode qui met les données dans le corps de la requête :", ["POST", "GET", "HEAD", "URL"], "Pour les formulaires de connexion.")
q(G, "POST rend-il les données chiffrées ?", ["non, il faut HTTPS", "oui toujours", "oui avec Apache", "oui si le champ est password"], "Elles ne sont juste pas dans l'URL.")
q(G, "La clé de $_POST correspond à l'attribut :", ["name", "id", "class", "value"], "name=\"pwd\" → $_POST[\"pwd\"].")
q(G, "required sur un input :", ["rend le champ obligatoire", "chiffre le champ", "masque le texte", "désactive le champ"], "Contrôle du navigateur.")
q(G, "type=\"password\" :", ["masque les caractères tapés", "chiffre le mot de passe", "vérifie la force", "envoie en POST"], "Affichage seulement.")
q(G, "Bouton d'envoi d'un formulaire :", ["<input type=\"submit\">", "<input type=\"send\">", "<button type=\"link\">", "<submit>"], "Valeur affichée : value.")
q(G, "Désactiver un bouton en JS :", ["bouton.disabled = true;", "bouton.off = true;", "bouton.enabled = 0;", "bouton.hidden = false;"], "TP4.")
q(G, "Dans ?user=TYSON&prenom=Mike, & sert à :", ["séparer les variables", "commencer les variables", "affecter une valeur", "commenter"], "? début, = affectation.")
q(G, "$_GET est :", ["un tableau associatif super-global", "une fonction", "un cookie", "une constante"], "Accessible partout.")
q(G, "Un tableau associatif :", ["utilise des clés (noms) au lieu de numéros", "ne contient que des nombres", "est trié automatiquement", "est stocké côté client"], "Comme un dictionnaire Python.")
q(G, "Le contrôle de saisie en JS :", ["n'apporte aucune sécurité, il doit être refait en PHP", "suffit à sécuriser", "est impossible à contourner", "remplace le serveur"], "Il évite de surcharger le serveur.")

G = "Sécurité & sessions"
q(G, "?user=<script>alert(1)</script> affiché tel quel :", ["exécute le script : faille XSS", "affiche le texte", "provoque une erreur 404", "est bloqué par PHP"], "Cross-Site Scripting.")
q(G, "Protéger l'affichage d'une donnée utilisateur :", ["htmlspecialchars()", "trim()", "explode()", "strcmp()"], "Transforme < > \" & en entités.")
q(G, "Le danger de alert(document.cookie) injecté :", ["voler le cookie de session", "effacer le disque", "planter Apache", "rien du tout"], "Puis se connecter au compte de la victime.")
q(G, "Les données de $_SESSION sont stockées :", ["côté serveur", "côté client", "dans l'URL", "dans le CSS"], "Le client n'a que l'identifiant.")
q(G, "Un cookie est stocké :", ["côté client, par le navigateur", "côté serveur", "dans la base MySQL", "dans le PHP"], "Modifiable par l'utilisateur.")
q(G, "session_start() doit être appelé :", ["avant tout envoi au navigateur", "après le HTML", "à la fin de la page", "seulement dans logout.php"], "Comme header().")
q(G, "session_destroy() :", ["détruit la session", "crée la session", "affiche l'id", "renomme la session"], "Déconnexion.")
q(G, "Sur quelle page ne faut-il PAS mettre require(\"redir.php\") ?", ["index.php", "meteo.php", "mesures.php", "aucune, toutes"], "Sinon personne ne peut se connecter.")
q(G, "Sans session, après déconnexion, taper meteo.php :", ["affiche la page : anormal", "affiche une erreur 404", "redirige vers index.php", "plante le serveur"], "Problème du TP7.")
q(G, "Stocker des mots de passe correctement :", ["password_hash() puis password_verify()", "en clair dans un .txt", "dans un cookie", "en base64"], "Les .txt du TP sont en clair.")
q(G, "L'identifiant de session est en général transmis par :", ["un cookie (PHPSESSID)", "le CSS", "l'attribut alt", "le port 22"], "Le navigateur le renvoie à chaque requête.")
q(G, "Pourquoi $_SESSION[\"id\"] = \"\" dans logout.php ?", ["pour être sûr que redir.php refuse ensuite l'accès", "pour créer un nouveau compte", "pour changer le mot de passe", "c'est inutile"], "session_destroy ne vide pas $_SESSION du script en cours.")

E = []
def ex(c, t, qq, a): E.append({"c": c, "t": t, "q": qq, "a": a})
ex("Codage", "Conversions binaire / décimal / hexa", "Convertir : 1) <code>10110</code> en décimal ; 2) 77 en binaire ; 3) 200 en hexadécimal ; 4) <code>3F</code> en décimal ; 5) <code>1101 0110</code> en hexa.",
 "1) 16 + 4 + 2 = <b>22</b>. 2) 64 + 8 + 4 + 1 = <code>1001101</code>. 3) 200 = 12×16 + 8 → <code>C8</code>. 4) 3×16 + 15 = <b>63</b>. 5) <code>1101</code> = D, <code>0110</code> = 6 → <code>D6</code>.")
ex("Codage", "Couleurs CSS", "Donner le code hexa et rgb() de : 1) jaune (rouge + vert au max) ; 2) gris moyen (128 partout) ; 3) que vaut <code>#4682B4</code> en rgb ?",
 "1) <code>#FFFF00</code> = <code>rgb(255,255,0)</code>. 2) 128 = 0x80 → <code>#808080</code> = <code>rgb(128,128,128)</code>. 3) 46 = 70, 82 = 130, B4 = 180 → <code>rgb(70,130,180)</code>, bleu acier.")
ex("HTML", "Corriger le code", "Trouver les erreurs :<pre class='cmd'>&lt;html&gt;\n&lt;head&gt;&lt;title&gt;Météo&lt;title&gt;&lt;/head&gt;\n&lt;body&gt;\n&lt;h1&gt;Relevés&lt;h1&gt;\n&lt;ul&gt;&lt;li&gt;Température&lt;/ul&gt;&lt;/li&gt;\n&lt;img src=static/images/fond.jpg&gt;&lt;/img&gt;\n&lt;a href=\"https://chelles.fr\" target=\"blank\"&gt;Chelles\n&lt;/body&gt;</pre>",
 "Manque <code>&lt;!doctype html&gt;</code> et <code>&lt;meta charset=\"UTF-8\"&gt;</code> ; <code>&lt;title&gt;</code> non fermé (<code>&lt;/title&gt;</code>) ; <code>&lt;h1&gt;</code> non fermé (<code>&lt;/h1&gt;</code>) ; imbrication inversée : <code>&lt;/li&gt;&lt;/ul&gt;</code> ; <code>src</code> sans guillemets (toléré mais à éviter) et <code>&lt;/img&gt;</code> n'existe pas (balise unique) ; pas d'<code>alt</code> ; <code>target=\"_blank\"</code> ; lien non fermé <code>&lt;/a&gt;</code> ; manque <code>&lt;/html&gt;</code>.")
ex("HTML", "Écrire une page", "Écrire une page HTML5 complète titrée « Lycée » (onglet) qui contient : un titre h1 « Bienvenue », une liste numérotée de 3 matières, une image <code>logo.png</code> du dossier <code>static/images</code> cliquable vers <code>https://www.chelles.fr</code> dans un nouvel onglet, et un paragraphe dans un div de classe « pied ».",
 "<pre class='cmd'>&lt;!doctype html&gt;\n&lt;html lang=\"fr\"&gt;\n  &lt;head&gt;\n    &lt;title&gt;Lycée&lt;/title&gt;\n    &lt;meta charset=\"UTF-8\"&gt;\n  &lt;/head&gt;\n  &lt;body&gt;\n    &lt;h1&gt;Bienvenue&lt;/h1&gt;\n    &lt;ol&gt;\n      &lt;li&gt;Web&lt;/li&gt;&lt;li&gt;Réseaux&lt;/li&gt;&lt;li&gt;Maths&lt;/li&gt;\n    &lt;/ol&gt;\n    &lt;a href=\"https://www.chelles.fr\" target=\"_blank\"&gt;\n      &lt;img src=\"static/images/logo.png\" alt=\"logo\"&gt;\n    &lt;/a&gt;\n    &lt;div class=\"pied\"&gt;&lt;p&gt;BTS CIEL 1&lt;/p&gt;&lt;/div&gt;\n  &lt;/body&gt;\n&lt;/html&gt;</pre>")
ex("Chemins", "Chemins relatifs dans un site", "Arborescence : <pre class='cmd'>www/\n├── index.html\n├── pages/contact.html\n└── static/\n    ├── css/style.css\n    └── images/logo.png</pre>1) Depuis index.html, chemin relatif du CSS ? 2) Depuis pages/contact.html, chemin relatif du logo ? 3) Chemin depuis la racine du site du logo ? 4) Si www est <code>/home/jean/www</code>, chemin absolu Linux du CSS ?",
 "1) <code>static/css/style.css</code> (ou <code>./static/css/style.css</code>). 2) <code>../static/images/logo.png</code> (on remonte d'un dossier). 3) <code>/static/images/logo.png</code>. 4) <code>/home/jean/www/static/css/style.css</code>.")
ex("CSS", "Sélecteurs", "Pour le HTML <code>&lt;p class=\"info\" id=\"date\"&gt;</code>, écrire : 1) une règle qui met en rouge tous les paragraphes ; 2) une règle pour la classe info en gras ; 3) une règle pour l'id date en taille 2em ; 4) laquelle gagne si deux règles donnent des couleurs différentes à l'id et à la classe ?",
 "1) <code>p { color: red; }</code> 2) <code>.info { font-weight: bold; }</code> 3) <code>#date { font-size: 2em; }</code> 4) La règle de l'<b>id</b>, plus spécifique (id &gt; classe &gt; balise).")
ex("CSS", "Positionner et animer", "Placer l'image de classe <code>image3</code> à 10 % du haut et 70 % de la largeur de la fenêtre, large de 20 % de la fenêtre, avec une rotation de 10° au survol qui s'anime en 0,3 s à l'aller et au retour.",
 "<pre class='cmd'>.image3 {\n    position: absolute;\n    top: 10vh;\n    left: 70vw;\n    width: 20vw;\n    transition: transform 0.3s;\n}\n.image3:hover {\n    transform: rotate(10deg);\n}</pre>")
ex("CSS", "Bouton au survol", "Écrire le CSS d'un titre h1 blanc sur fond bleu acier, centré, qui s'inverse au survol en 1 seconde.",
 "<pre class='cmd'>h1 {\n    color: white;\n    background-color: #4682B4;\n    text-align: center;\n    transition: color 1s, background-color 1s;\n}\nh1:hover {\n    color: #4682B4;\n    background-color: white;\n}</pre>")
ex("JavaScript", "Afficher l'heure", "Écrire une fonction JS qui affiche « 14:05:09 » (heures, minutes, secondes sur 2 chiffres) dans la balise d'id <code>horloge</code>, mise à jour chaque seconde.",
 "<pre class='cmd'>function deux(n) { return (n &lt; 10 ? \"0\" : \"\") + n; }\nfunction horloge() {\n    var d = new Date();\n    document.getElementById(\"horloge\").innerHTML =\n        deux(d.getHours()) + \":\" + deux(d.getMinutes()) + \":\" + deux(d.getSeconds());\n}\nhorloge();\nsetInterval(horloge, 1000);</pre>")
ex("JavaScript", "Trouver la sortie", "Que valent : 1) <code>\"3\" + 4</code> ; 2) <code>3 + 4 + \"5\"</code> ; 3) <code>\"5\" == 5</code> ; 4) <code>\"5\" === 5</code> ; 5) <code>7 % 3</code> ; 6) <code>[\"a\",\"b\",\"c\"].length</code> ; 7) <code>new Date(2025, 8, 2).getDay()</code> sachant que le 2 septembre 2025 est un mardi.",
 "1) \"34\" 2) \"75\" 3) true 4) false (types différents) 5) 1 6) 3 7) 2 (mardi ; et le mois 8 = septembre car janvier = 0).")
ex("JavaScript", "Diaporama", "Les images s'appellent <code>photo1.jpg</code> à <code>photo4.jpg</code> dans <code>static/images</code>. Écrire le JS qui remplit un tableau avec leurs chemins par une boucle, puis change toutes les 3 s l'image d'id <code>diapo</code>.",
 "<pre class='cmd'>var tab = [];\nfor (let i = 0; i &lt; 4; i++) {\n    tab[i] = \"static/images/photo\" + (i + 1).toString() + \".jpg\";\n}\nvar n = 0;\nfunction suivante() {\n    n = (n + 1) % tab.length;\n    document.getElementById(\"diapo\").src = tab[n];\n}\nsetInterval(suivante, 3000);</pre>")
ex("JavaScript", "Compteur de clics", "Un bouton « +1 » et un label d'id <code>nb</code>. Écrire le HTML et le JS pour afficher le nombre de clics. Pourquoi la variable doit-elle être déclarée hors de la fonction ?",
 "<pre class='cmd'>&lt;input type=\"button\" value=\"+1\" onclick=\"ajouter()\"&gt;\n&lt;label id=\"nb\"&gt;0&lt;/label&gt;\n\nvar compteur = 0;\nfunction ajouter() {\n    compteur++;\n    document.getElementById(\"nb\").innerHTML = compteur;\n}</pre>Déclarée dans la fonction, elle serait recréée à 0 à chaque appel (variable locale).")
ex("Regex", "Écrire des regex", "Écrire une regex qui valide une saisie entière : 1) code postal français (5 chiffres) ; 2) numéro de téléphone 10 chiffres commençant par 0 ; 3) login de 4 à 8 caractères \\w ; 4) plaque AA-123-AA ; 5) heure hh:mm (00:00 à 23:59).",
 "1) <code>^[0-9]{5}$</code> 2) <code>^0[0-9]{9}$</code> 3) <code>^\\w{4,8}$</code> 4) <code>^[A-Z]{2}-[0-9]{3}-[A-Z]{2}$</code> 5) <code>^([01][0-9]|2[0-3]):[0-5][0-9]$</code>")
ex("Regex", "Que trouve cette regex ?", "Dire ce que reconnaît : 1) <code>^m.+s$</code> 2) <code>^m[ai]is$|^m[ot]{2}s$</code> 3) <code>[aeiou]{2,3}n</code> 4) <code>\\s[a-z]{4}\\.</code> 5) <code>@\\w+\\.(\\w{3})\\s</code>",
 "1) une ligne qui commence par m et finit par s avec au moins un caractère entre (mots, mois, mais, mais aussi « mousses »). 2) mais, miis ou mots, motts, mtos… le second membre est trop large : <code>[ot]{2}</code> accepte oo, ot, to, tt. 3) 2 ou 3 voyelles suivies de n (« ain » de chaine). 4) un mot de 4 minuscules précédé d'un blanc et suivi d'un point : un mot de 4 lettres en fin de phrase. 5) une extension de 3 lettres d'une adresse mail (.com, .org) suivie d'un blanc.")
ex("Regex", "Le piège des ancres", "On veut vérifier qu'un champ ne contient que des chiffres avec <code>/[0-9]+/</code>. Donner une saisie fausse qui est acceptée, et corriger. Même question pour <code>/[a-zA-Z0-9_]/</code>.",
 "<code>/[0-9]+/</code> accepte « ab12cd » car elle trouve des chiffres <b>quelque part</b>. Correction : <code>/^[0-9]+$/</code>. <code>/[a-zA-Z0-9_]/</code> accepte « &lt;script&gt;a » (un seul caractère autorisé suffit). Correction : <code>/^[a-zA-Z0-9_]+$/</code>.")
ex("Regex", "Mot de passe", "Écrire la regex d'un mot de passe : 10 caractères minimum, au moins 1 majuscule, 1 chiffre, 1 caractère parmi <code>! ? # *</code>, aucun espace. Puis le JS qui grise le bouton d'id <code>ok</code> tant que le champ <code>mdp</code> ne correspond pas.",
 "<code>/^(?=.*[A-Z])(?=.*[0-9])(?=.*[!?#*])\\S{10,}$/</code><pre class='cmd'>document.getElementById(\"mdp\").oninput = function () {\n    var re = /^(?=.*[A-Z])(?=.*[0-9])(?=.*[!?#*])\\S{10,}$/;\n    document.getElementById(\"ok\").disabled = !re.test(this.value);\n};</pre>")
ex("HTTP & AJAX", "Récupérer des données", "Le serveur renvoie sur <code>stock.php</code> une chaîne « 12;45;3 » (3 quantités séparées par des points-virgules). Écrire en JS, avec XMLHttpRequest, la fonction qui l'appelle et écrit les valeurs dans les balises d'id <code>q1</code>, <code>q2</code>, <code>q3</code>. Puis la même chose avec fetch().",
 "<pre class='cmd'>function charger() {\n    var xhr = new XMLHttpRequest();\n    xhr.open(\"GET\", \"stock.php\", true);\n    xhr.onreadystatechange = function () {\n        if (xhr.readyState === 4 &amp;&amp; xhr.status === 200) {\n            var t = xhr.responseText.split(\";\");\n            for (let i = 0; i &lt; 3; i++)\n                document.getElementById(\"q\" + (i + 1)).innerHTML = t[i];\n        }\n    };\n    xhr.send();\n}\n\nfunction charger2() {\n    fetch(\"stock.php\").then(r =&gt; r.text()).then(txt =&gt; {\n        txt.split(\";\").forEach((v, i) =&gt;\n            document.getElementById(\"q\" + (i + 1)).innerHTML = v);\n    }).catch(e =&gt; alert(\"Serveur injoignable\"));\n}</pre>")
ex("PHP", "Trouver l'affichage", "Avec <code>$n = \"Jean\"; $a = 3;</code>, qu'affichent : 1) <code>echo 'Salut $n';</code> 2) <code>echo \"Salut $n\";</code> 3) <code>echo \"Total : \" . $a + 2;</code> (attention) 4) <code>echo \"Prix : 20\\$\";</code> 5) <code>echo strcmp(\"abc\", \"abc\");</code>",
 "1) Salut $n 2) Salut Jean 3) En PHP 8, + est prioritaire sur . : <code>$a + 2</code> = 5, donc « Total : 5 » (en PHP 7, résultat différent) ; il faut des parenthèses : <code>\"Total : \" . ($a + 2)</code>. 4) Prix : 20$ 5) 0")
ex("PHP", "Lire un fichier", "<code>notes.txt</code> contient des lignes « nom note » (ex. « Paul 14 »). Écrire un script PHP qui affiche chaque nom avec sa note dans une liste HTML, puis la moyenne.",
 "<pre class='cmd'>&lt;?php\n$lignes = file(\"notes.txt\");\n$total = 0;\necho \"&lt;ul&gt;\";\nforeach ($lignes as $l) {\n    $t = explode(\" \", trim($l));\n    echo \"&lt;li&gt;\" . htmlspecialchars($t[0]) . \" : \" . $t[1] . \"&lt;/li&gt;\";\n    $total = $total + $t[1];\n}\necho \"&lt;/ul&gt;\";\nprintf(\"Moyenne : %.2f\", $total / count($lignes));\n?&gt;</pre>")
ex("PHP", "Formulaire GET → POST", "Un formulaire envoie <code>login</code> et <code>pwd</code> à <code>verif.php</code>. 1) Écrire le formulaire en POST avec champs obligatoires. 2) Dans verif.php, afficher « Bonjour » + login de façon sûre si le mot de passe vaut « 1234 », sinon rediriger vers index.php. 3) Quelle URL verrait-on avec GET ?",
 "1) <pre class='cmd'>&lt;form method=\"POST\" action=\"verif.php\"&gt;\n  &lt;input type=\"text\" name=\"login\" required&gt;\n  &lt;input type=\"password\" name=\"pwd\" required&gt;\n  &lt;input type=\"submit\" value=\"OK\"&gt;\n&lt;/form&gt;</pre>2) <pre class='cmd'>&lt;?php\nif ($_POST[\"pwd\"] == \"1234\") {\n    echo \"Bonjour \" . htmlspecialchars($_POST[\"login\"]);\n} else {\n    header('location: index.php');\n    exit;\n}\n?&gt;</pre>3) <code>verif.php?login=Jean&amp;pwd=1234</code> : le mot de passe est visible.")
ex("Sécurité & sessions", "Protéger une page", "Écrire le début d'une page <code>admin.php</code> qui n'est accessible que si <code>$_SESSION[\"login\"]</code> vaut « admin », sinon redirection vers <code>index.php</code>. Écrire aussi le logout.",
 "<pre class='cmd'>&lt;?php\nsession_start();\nif (!isset($_SESSION[\"login\"]) || $_SESSION[\"login\"] != \"admin\") {\n    header('location: index.php');\n    exit;\n}\n?&gt;\n…\n\n// logout.php\n&lt;?php\nsession_start();\n$_SESSION = [];\nsession_destroy();\nheader('location: index.php');\n?&gt;</pre><code>isset()</code> vérifie que la clé existe ; <code>exit</code> empêche d'envoyer la suite de la page.")
ex("Sécurité & sessions", "Repérer les failles", "Lister les problèmes de sécurité de ce code :<pre class='cmd'>&lt;?php\necho \"&lt;h1&gt;Bonjour \" . $_GET[\"nom\"] . \"&lt;/h1&gt;\";\n$f = fopen(\"comptes.txt\", \"a\");\nfwrite($f, $_GET[\"login\"] . \" \" . $_GET[\"pwd\"] . \"\\n\");\n?&gt;</pre>",
 "1) <b>XSS</b> : <code>$_GET[\"nom\"]</code> affiché sans <code>htmlspecialchars</code>. 2) Création de compte en <b>GET</b> : le mot de passe apparaît dans l'URL et l'historique (utiliser POST). 3) Mot de passe stocké <b>en clair</b> (utiliser <code>password_hash</code>). 4) Aucune vérification : login déjà existant, longueur, caractères (un espace ou un saut de ligne casserait le fichier). 5) Pas de HTTPS : tout passe en clair sur le réseau.")

P = []
def p(qq, a): P.append({"q": qq, "a": a})
p("Internet et le Web, c'est pareil ?", "<b>Non.</b> Internet = le réseau de réseaux (infrastructure). Le Web = un <b>service</b> qui l'utilise, comme le mail ou SSH.")
p("LAN = ? WAN = ?", "LAN = réseau local, relié par un <b>switch</b>. WAN = réseau étendu qui relie des LAN par des <b>routeurs</b>.")
p("HTML est-il un langage de programmation ?", "Non, c'est un <b>langage de description</b> (de balisage). JS et PHP sont des langages de programmation.")
p("Fond / forme : qui fait quoi ?", "HTML = le <b>fond</b>. CSS = la <b>forme</b>.")
p("Où s'affiche le contenu de <title> ?", "Dans l'<b>onglet</b> du navigateur, pas dans la page.")
p("<link> ou <a> ?", "<code>&lt;a href&gt;</code> = hyperlien cliquable dans la page. <code>&lt;link&gt;</code> = lien vers un fichier (CSS) dans le head, invisible.")
p("src ou href ?", "<code>src</code> = source d'une image ou d'un script. <code>href</code> = cible d'un lien <code>&lt;a&gt;</code> ou fichier d'un <code>&lt;link&gt;</code>.")
p("target=\"blank\" ou \"_blank\" ?", "<code>_blank</code> avec le souligné = nouvel onglet à chaque fois. Le sujet écrit « blank » : c'est un onglet nommé blank, réutilisé.")
p("Point ou dièse en CSS ?", "<code>.nom</code> = classe, <code>#nom</code> = id. Oublier le point est l'erreur classique.")
p("class ou id ?", "<code>class</code> réutilisable sur plusieurs balises ; <code>id</code> unique dans la page (pour getElementById).")
p("Pourquoi top ne fait rien sur mon élément ?", "Parce qu'il est en <code>position: static</code> (valeur par défaut). Il faut relative, absolute ou fixed.")
p("% ou vw ?", "<code>%</code> = du <b>parent</b>. <code>vw</code> = de la <b>largeur de la fenêtre</b>.")
p("Où mettre la transition ?", "Dans la règle <b>normale</b>, pas seulement dans <code>:hover</code>, sinon le retour est brutal.")
p("getDay() renvoie le jour du mois ?", "<b>Non</b> : jour de la <b>semaine</b> (0 = dimanche). Le jour du mois c'est <code>getDate()</code>.")
p("getMonth() renvoie 9 en septembre ?", "<b>Non : 8.</b> Les mois vont de 0 (janvier) à 11.")
p("setTimeout ou setInterval ?", "setTimeout = <b>une fois</b> après un délai. setInterval = <b>en boucle</b>. Délai en <b>millisecondes</b>.")
p("setTimeout(f(), 100) ?", "Faux : ça exécute f tout de suite. On passe le nom : <code>setTimeout(f, 100)</code>.")
p("getElementsByName pour une classe ?", "Non : elle cherche l'attribut <code>name</code>. Pour une classe : <code>getElementsByClassName</code> (et c'est une liste, prendre <code>[0]</code>).")
p("Le JS protège-t-il un formulaire ?", "Non, il est modifiable par le client. Il évite seulement de surcharger le serveur. On revérifie en PHP.")
p("^ veut toujours dire « commence par » ?", "Hors crochets oui. <b>Dans</b> des crochets <code>[^…]</code>, c'est une <b>négation</b>.")
p("[A-z] = toutes les lettres ?", "Non : il inclut <code>[ \\ ] ^ _ `</code> (entre Z et a en ASCII). Écrire <code>[A-Za-z]</code>.")
p("Pourquoi /[0-9]+/ ne vérifie pas « que des chiffres » ?", "Sans <code>^</code> et <code>$</code>, il suffit d'un chiffre quelque part. Écrire <code>/^[0-9]+$/</code>.")
p("Le . dans une regex ?", "N'importe quel caractère. Pour un vrai point : <code>\\.</code>.")
p("+, * ou ? ?", "<code>+</code> au moins 1, <code>*</code> 0 ou plus, <code>?</code> 0 ou 1.")
p("PHP s'exécute où ?", "Sur le <b>serveur</b>. Le navigateur ne reçoit que du HTML ; il ne voit jamais le code PHP.")
p("Concaténer en PHP et en JS ?", "PHP : le <b>point</b> <code>.</code>. JS : le <b>plus</b> <code>+</code>.")
p("' ou \" en PHP ?", "<code>'…'</code> brut (variables non remplacées). <code>\"…\"</code> interprété (variables et \\n remplacés).")
p("localhost, c'est quelle IP ?", "<b>127.0.0.1</b>, la machine elle-même.")
p("Quel fichier est servi par défaut ?", "<code>index.php</code> (ou index.html).")
p("Le / du site = le / de Linux ?", "Non. Le / du site est le dossier du site (ex. <code>/var/www/html</code> sous Apache).")
p("GET ou POST pour un mot de passe ?", "<b>POST</b> (pas dans l'URL). Mais sans HTTPS, ça reste en clair sur le réseau.")
p("D'où vient la clé de $_POST ?", "De l'attribut <code>name</code> du champ, pas de l'id.")
p("strcmp renvoie true si égal ?", "Non : <b>0</b> si les chaînes sont identiques.")
p("Pourquoi trim() dans login.php ?", "<code>file()</code> garde le <code>\\n</code> en fin de ligne : sans trim, « 123\\n » ≠ « 123 ».")
p("header() après un echo ?", "Interdit : les en-têtes doivent partir <b>avant</b> tout contenu (« headers already sent »). Pareil pour session_start().")
p("Session ou cookie ?", "Session = stockée <b>côté serveur</b> ($_SESSION). Cookie = stocké <b>côté client</b> (modifiable par l'utilisateur).")
p("XSS, c'est quoi ?", "Injection de HTML/JS dans une page via une donnée utilisateur affichée brute. Parade : <code>htmlspecialchars()</code>.")
p("readyState 4 et status 200 ?", "4 = requête terminée ; 200 = réponse OK. Les deux sont nécessaires avant de lire responseText.")
p("AJAX recharge la page ?", "Non : il récupère des données <b>sans recharger</b> la page, de façon <b>asynchrone</b>.")
p("Port de HTTP / HTTPS / mini-serveur du TP ?", "80 / 443 / 8888 (choisi librement dans 1024-49151).")

D = [
 {"p": "Exercice 1 — Questions de cours (5 pts)", "q": [
  ["Différence entre Internet et le Web ? Que relient un switch et un routeur ?", "1", "Internet = réseau de réseaux ; le Web = service qui l'utilise (HTTP). Switch : machines d'un LAN. Routeur : relie des réseaux (LAN) → WAN."],
  ["Citer les langages côté client et côté serveur, avec le rôle de chacun.", "1", "Client : HTML (fond), CSS (forme), JS (programmation, dynamisme). Serveur : PHP (traitement, génération de pages), SQL (base de données)."],
  ["Convertir 10110 en décimal et 45 en hexadécimal.", "1", "22 ; 45 = 2×16 + 13 → 2D."],
  ["Différence entre GET et POST ? Lequel pour un formulaire de connexion ?", "1", "GET : données dans l'URL, visibles. POST : dans le corps de la requête. Connexion : POST (+ HTTPS)."],
  ["Qu'est-ce qu'une session ? Où sont stockées ses données ? Et un cookie ?", "1", "Mémorisation d'infos utilisateur entre les pages, côté serveur ($_SESSION). Cookie : petit fichier stocké côté client par le navigateur."],
 ]},
 {"p": "Exercice 2 — HTML / CSS (5 pts)", "q": [
  ["Écrire le head d'une page en français, titre « Météo », encodage UTF-8, CSS static/css/meteo.css.", "1,5", "<code>&lt;head&gt;&lt;title&gt;Météo&lt;/title&gt;&lt;meta charset=\"UTF-8\"&gt;&lt;link rel=\"stylesheet\" href=\"static/css/meteo.css\"&gt;&lt;/head&gt;</code> (avec <code>&lt;!doctype html&gt;</code> et <code>&lt;html lang=\"fr\"&gt;</code> avant)."],
  ["Écrire une image france.jpg cliquable vers https://meteofrance.com dans un nouvel onglet.", "1", "<code>&lt;a href=\"https://meteofrance.com\" target=\"_blank\"&gt;&lt;img src=\"static/images/france.jpg\" alt=\"Météo France\"&gt;&lt;/a&gt;</code>"],
  ["Pourquoi deux paragraphes p sont-ils séparés sans br ? Rôle de div ?", "1", "p est un élément bloc avec des marges par défaut. div = conteneur invisible pour regrouper et positionner en CSS."],
  ["CSS : la classe image2 en position absolue à 30 % de la hauteur de la fenêtre, avec un zoom ×1,3 animé au survol.", "1,5", "<code>.image2 { position: absolute; top: 30vh; transition: transform 0.5s; } .image2:hover { transform: scale(1.3); }</code>"],
 ]},
 {"p": "Exercice 3 — JavaScript et regex (5 pts)", "q": [
  ["Que renvoient getDay() et getMonth() le mardi 2 septembre ?", "1", "getDay() = 2 (0 = dimanche) ; getMonth() = 8 (0 = janvier)."],
  ["Écrire afficherDate() qui écrit « mardi 2 septembre 2025 » dans la balise d'id date, appelée toutes les 30 s.", "2", "<code>var J=[\"dimanche\",…,\"samedi\"], M=[\"janvier\",…,\"décembre\"]; function afficherDate(){ var d=new Date(); document.getElementById(\"date\").innerHTML = J[d.getDay()]+\" \"+d.getDate()+\" \"+M[d.getMonth()]+\" \"+d.getFullYear(); } setInterval(afficherDate, 30000);</code>"],
  ["Regex : uniquement des chiffres ; une date JJ/MM/AAAA.", "1", "<code>^[0-9]+$</code> ; <code>^[0-9]{2}/[0-9]{2}/[0-9]{4}$</code>"],
  ["Pourquoi /[a-zA-Z0-9_]/ ne vérifie pas un login correctement ? Corriger.", "1", "Pas d'ancres : un seul caractère autorisé suffit. <code>/^[a-zA-Z0-9_]+$/</code>."],
 ]},
 {"p": "Exercice 4 — PHP et sécurité (5 pts)", "q": [
  ["Commande pour lancer le mini-serveur PHP sur le port 8888 ? Que représente localhost ?", "1", "<code>php -S localhost:8888</code> ; la machine elle-même, 127.0.0.1."],
  ["Rôle de file(), explode(), trim(), strcmp(), header() dans login.php.", "1,5", "Lit le fichier en tableau de lignes ; découpe « login mdp » ; enlève le \\n ; compare (0 = égal) ; redirige."],
  ["Que se passe-t-il avec ?user=<script>alert(1)</script> si on fait echo $_GET[\"user\"] ? Parade ?", "1", "Le script s'exécute : faille XSS. Parade : <code>htmlspecialchars($_GET[\"user\"])</code>."],
  ["Expliquer redir.php et dire sur quelles pages l'inclure.", "1,5", "Reprend la session, compare session_id() à $_SESSION[\"id\"] ; si différent, vide l'id et redirige vers index.php. À inclure sur meteo.php et mesures.php, pas sur index.php, login.php ni les pages de création de compte."],
 ]},
]

M = [
 ["HTML — structure", [["<!doctype html>", "déclare un document HTML5", ""], ["<html lang=\"fr\">", "début du document, langue", ""], ["<head>", "en-tête : titre, encodage, CSS (non affiché)", ""], ["<title>", "titre de l'onglet", "<title>Météo</title>"], ["<meta charset=\"UTF-8\">", "encodage des caractères", ""], ["<link rel=\"stylesheet\" href>", "lie le fichier CSS", "<link rel=\"stylesheet\" href=\"static/css/meteo.css\">"], ["<script src>", "charge un fichier JS", "<script src=\"static/js/meteo.js\"></script>"], ["<body>", "contenu affiché", ""]]],
 ["HTML — contenu", [["<h1>…<h6>", "titres", "<h1>RELEVES</h1>"], ["<p>", "paragraphe (bloc)", ""], ["<br>", "saut de ligne (unique)", ""], ["<ul> / <ol> / <li>", "liste à puces / numérotée / élément", "<ul><li>Temp</li></ul>"], ["<img src alt title>", "image (unique)", "<img src=\"static/images/logo.gif\" alt=\"logo\">"], ["<a href target>", "hyperlien ; _blank = nouvel onglet", "<a href=\"https://chelles.fr\" target=\"_blank\">"], ["<div> / <span>", "conteneur bloc / en ligne", ""], ["<progress value max>", "barre de progression", "<progress value=\"60\" max=\"100\">"], ["class / id", "groupe réutilisable / identifiant unique", "class=\"image1\" id=\"date\""]]],
 ["HTML — formulaires", [["<form method action>", "formulaire : GET/POST, fichier de traitement", "<form method=\"POST\" action=\"login.php\">"], ["onsubmit=\"return f()\"", "bloque l'envoi si f() renvoie false", ""], ["<input type=text|password|submit|button>", "champ / bouton", ""], ["name", "clé de $_POST / $_GET", "name=\"login\""], ["required / disabled", "obligatoire / désactivé", ""], ["<label>", "texte d'un champ", ""]]],
 ["CSS", [["balise { }", "toutes les balises", "h1 { color: white; }"], [".classe { }", "une classe", ".image1 { width: 10vw; }"], ["#id { }", "un id", "#date { font-size: 2em; }"], [":hover", "au survol de la souris", "h1:hover { color: blue; }"], ["position", "static, relative, absolute, fixed, sticky", "position: absolute;"], ["top/left/right/bottom", "décalages", "top: 5%;"], ["color / background-color", "texte / fond", "background-color: #4682B4;"], ["text-align", "left, center, right", ""], ["width / height / font-size", "dimensions, police", ""], ["unités", "px, %, vw, vh, vmin, vmax, em, rem", ""], ["couleurs", "nom, #RRVVBB, rgb(), rgba()", "rgba(0,255,0,0.5)"], ["transition", "propriété + durée", "transition: transform 0.5s;"], ["transform", "scale(), rotate(), translate()", "transform: scale(1.5);"], ["@keyframes + animation-name", "animation", "animation-duration: 2s;"]]],
 ["JavaScript", [["var / let / const", "variables", "let i = 0;"], ["+", "addition ou concaténation", "\"img\" + 1 + \".jpg\""], ["x.toString()", "nombre → chaîne", ""], ["[ ] / T.length", "tableau / taille", "var T = [\"lun\",\"mar\"];"], ["for / if / ===", "boucle, condition, égalité stricte", "for (let i=0;i<5;i++)"], ["function f(a) { }", "fonction", ""], ["setTimeout(f, ms)", "une fois après ms", "setTimeout(afficherDate, 100);"], ["setInterval(f, ms)", "toutes les ms", "setInterval(changer, 2000);"], ["new Date()", "date ; getDay 0=dim, getMonth 0=janv, getDate, getFullYear, getHours, getMinutes", ""], ["document.getElementById", "élément par id", ""], ["getElementsByClassName", "éléments par classe (liste)", ""], [".innerHTML / .src / .value / .disabled", "contenu / image / valeur / désactivé", ""], ["onclick, onload, onmouseover, onsubmit, oninput", "événements", "onclick=\"mesurer()\""], ["split(sep)", "chaîne → tableau", "\"25 60\".split(\" \")"], ["XMLHttpRequest", "open, onreadystatechange, readyState 4, status 200, responseText, send", ""], ["fetch(url)", "requête moderne : .then(r=>r.text())", ""]]],
 ["Regex", [["^ / $", "commence par / finit par", "^[0-9]+$"], [".", "n'importe quel caractère", ""], ["[abc] / [^abc]", "un parmi / aucun de", ""], ["[a-z] [A-Z] [0-9]", "intervalles", ""], ["\\d \\w \\s \\b", "chiffre, [a-zA-Z0-9_], blanc, frontière de mot", ""], ["* + ?", "0+, 1+, 0 ou 1", ""], ["{n} {min,max}", "nombre de répétitions", "[0-9]{4}"], ["|  ( )  \\", "ou, groupe, échappement", ""], ["(?=…)", "lookahead (contient)", "(?=.*[A-Z])"], ["JS", "test, match, search, replace, split ; /…/g /…/i", "/^\\w+$/.test(v)"], ["PHP", "preg_match, preg_replace… avec délimiteurs ~ # % @", "preg_match('~^\\w+$~', $s)"], ["grep -E", "filtrer des lignes par regex étendue", "grep -E '^[0-9]+$' f.txt"]]],
 ["PHP", [["<?php … ?>", "bloc PHP", ""], ["$var", "variable", "$nom = \"Jean\";"], [". ", "concaténation", "\"Bonjour \" . $nom"], ["' ' / \" \"", "brute / interprétée", ""], ["echo / printf", "afficher / afficher formaté", "printf(\"%s %s\", $a, $b);"], ["file()", "fichier → tableau de lignes", ""], ["explode / trim", "découper / nettoyer", ""], ["strcmp", "comparer (0 = égal)", ""], ["rand(a,b) / count()", "aléatoire / taille", ""], ["fopen/fwrite/fclose", "fichiers ; modes r, w, a", ""], ["header('location: …')", "redirection (avant tout affichage)", ""], ["require(\"f.php\")", "inclure un fichier", ""], ["$_GET / $_POST", "données URL / formulaire", "$_POST[\"login\"]"], ["session_start / $_SESSION / session_destroy", "sessions côté serveur", ""], ["htmlspecialchars()", "anti-XSS", ""], ["php -S localhost:8888", "mini-serveur", ""]]],
]
