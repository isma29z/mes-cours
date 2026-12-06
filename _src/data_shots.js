var TP_SHOTS={
w1:[["w1_meteo","Page du TP1 : le fond seul, sans CSS. Titre, liste, images et date s'empilent les uns sous les autres."]],
w2:[["w2_meteo","Avec le CSS lié et les éléments positionnés (position: absolute, top, left en vw/vh) : titre bleu acier, liste et images placées."]],
w3:[["w3_meteo","Page du TP3 : date écrite par le JS (afficherDate), bouton « Changer de gif » et compteur de clics."]],
w4:[["w4_meteo","Page du TP4 : base sur laquelle on ajoute le champ de saisie et le bouton déverrouillé par une regex."]],
w5:[["w5_index","index.php servi par php -S localhost:8888 : le bouton « Relancer les mesures » appelle mesurer() (AJAX)."],["w5_mesures","mesures.php appelé directement : il renvoie juste 4 valeurs séparées par des espaces (la responseText)."],["w5_get","Avec ?user=Dupont&prenom=Jean : $_GET affiche le nom dans le titre."],["w5_xss","Faille XSS : ?user=<a href=\"http://www.google.fr\">Jean</a> transforme le nom en lien."]],
w6:[["w6_login","index.php : la page de connexion (formulaire POST vers login.php)."],["w6_creer","creer_compte.php : le formulaire de création de compte (vers creation_compte.php)."],["w6_meteo","meteo.php : la page météo après connexion, avec l'en-tête (tete.php) et le pied de page (pied.php)."]],
w7:[["w7_login","index.php du TP7 : connexion avec Jean / 123 (fichier logins.txt)."],["w7_meteo","meteo.php après connexion : « Bonjour ! » et le bouton DECONNEXION. Avec redir.php, cette page n'est plus accessible sans session."]]};
var TP_QSHOT={"w5:7":"w5_mesures","w5:18":"w5_get","w5:20":"w5_xss"};
