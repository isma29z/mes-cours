# -*- coding: utf-8 -*-
# TP5 Bash (Leroy) : tp5a bases, tp5b variables, tp5c décisions, tp5d boucles
# Chaque item : (question, réponse HTML, run) ; run = (setup bash caché, commande affichée, cwd) ou None
import json, os, subprocess, shutil, re
H = '/tmp/bh'   # faux répertoire personnel
SCRIPTS = {
'script1.sh': '#!/usr/bin/bash\n\nMonNom=toto\nMaPhrase="Mon nom est ${MonNom}"\necho ${MaPhrase}\n',
'script2.sh': '#!/usr/bin/bash\n\n#MonNom doit être défini en console avant\necho "Je m\'appelle ${MonNom}"\nMaVariable="OK"\necho "Le répertoire courant d\'exécution de script2 est : $(pwd)"\n',
'mabibli.sh': '#!/usr/bin/bash\n\nMonNom=toto\n\nfunction1()\n{\n    echo "Vous utilisez function1"\n}\n',
's1.sh': '#!/usr/bin/bash\na=10\nb=20\n\nf1() {\n    local b=30\n    c=30\n    echo "Pendant l\'exécution de la fonction f1 :"\n    echo "a=$a"\n    echo "b=$b"\n    echo "c=$c"\n    a=40\n}\n\necho "Avant exécution de la fonction f1 :"\necho "a=$a"\necho "b=$b"\necho "c=$c"\n\nf1\n\necho "Après exécution de la fonction f1 :"\necho "a=$a"\necho "b=$b"\necho "c=$c"\n',
'calcule': '#!/usr/bin/bash\n# usage : calcule "10 + 6"\necho $(( $1 ))\n',
}
T = []
def tp(i, t, d, items): T.append({"id": i, "t": t, "d": d, "items": items})
def R(cmd, setup='', cwd='~'): return (setup, cmd, cwd)

# ------------------------------------------------------------------ TP5a
tp("tp5a", "TP5a — Bash : les bases (lancer un script, environnement)", "Rédiger et lancer un script de 3 façons, impact sur l'environnement, bibliothèque.", [
("Préparation : créer ~/tp, écrire script1.sh et le rendre exécutable.",
 "<pre class='cmd'>#!/usr/bin/bash\n\nMonNom=toto\nMaPhrase=\"Mon nom est ${MonNom}\"\necho ${MaPhrase}</pre>La 1re ligne <code>#!/usr/bin/bash</code> est le <b>shebang</b> : elle indique au système d'exécuter le script avec Bash (<code>/bin/bash</code> marche aussi, c'est un lien). L'extension <code>.sh</code> est seulement un rappel. <code>chmod +x tp/script1.sh</code> le rend exécutable (nécessaire seulement pour la forme 2).", R("chmod +x tp/script1.sh; ls -l tp/script1.sh")),
("Q1. Forme 1 : bash tp/script1.sh fonctionne ?",
 "<b>Oui.</b> On lance un nouveau Bash en lui donnant le fichier à lire : le script n'a même pas besoin d'être exécutable.", R("bash tp/script1.sh")),
("Modif. 1 : un espace avant le = (MonNom =toto).",
 "<b>Échec</b> : Bash lit <code>MonNom</code> comme le nom d'une <b>commande</b> à lancer avec l'argument <code>=toto</code> → « commande introuvable ». La phrase s'affiche sans le nom.", R("bash tp/script1.sh", "sed -i 's/^MonNom=toto/MonNom =toto/' tp/script1.sh")),
("Modif. 2 : un espace après le = (MonNom= toto).",
 "<b>Échec</b> : <code>MonNom=</code> (vide) est vu comme une affectation temporaire, puis <code>toto</code> comme une commande → « toto : commande introuvable ».", R("bash tp/script1.sh", "sed -i 's/^MonNom=toto/MonNom= toto/' tp/script1.sh")),
("Modif. 3 : enlever le $ en ligne 5 (echo {MaPhrase}).",
 "Affiche le texte <b>littéral</b> <code>{MaPhrase}</code> : sans <code>$</code>, il n'y a pas de substitution, c'est juste du texte.", R("bash tp/script1.sh", "sed -i 's/echo \\${MaPhrase}/echo {MaPhrase}/' tp/script1.sh")),
("Modif. 4 : enlever les accolades (echo $MaPhrase).",
 "<b>Fonctionne</b> : <code>$MaPhrase</code> = <code>${MaPhrase}</code>. Les accolades servent à délimiter le nom (<code>${nom}s</code>) et aux fonctions avancées : forme préférable.", R("bash tp/script1.sh", "sed -i 's/echo \\${MaPhrase}/echo $MaPhrase/' tp/script1.sh")),
("Modif. 5 : enlever les doubles apostrophes de la ligne 4.",
 "<b>Échec</b> : sans guillemets, l'espace coupe la ligne : <code>MaPhrase=Mon</code> devient une affectation temporaire et <code>nom</code> est pris pour une commande → « nom : commande introuvable », et MaPhrase reste vide.", R("bash tp/script1.sh", "sed -i 's/^MaPhrase=.*/MaPhrase=Mon nom est ${MonNom}/' tp/script1.sh")),
("Modif. 6 : simples apostrophes ' '.",
 "Affiche <code>Mon nom est ${MonNom}</code> : entre <b>simples quotes</b>, rien n'est interprété, pas de substitution.", R("bash tp/script1.sh", "sed -i \"s/^MaPhrase=.*/MaPhrase='Mon nom est \\${MonNom}'/\" tp/script1.sh")),
("Modif. 7 : apostrophes inversées ` ` (touche 7).",
 "Les <b>backquotes</b> exécutent leur contenu comme une commande (= <code>$( )</code>) : Bash essaie de lancer la commande <code>Mon</code> → « Mon : commande introuvable », MaPhrase est vide.", R("bash tp/script1.sh", "sed -i 's/^MaPhrase=.*/MaPhrase=`Mon nom est ${MonNom}`/' tp/script1.sh")),
("Q2. Conclure : déclaration, récupération, substitution.",
 "1) <b>Déclaration</b> : <code>nom=valeur</code>, <b>sans aucun espace</b> autour du <code>=</code> ; si la valeur contient des espaces, l'entourer de guillemets. 2) <b>Récupération</b> : <code>$nom</code> ou mieux <code>${nom}</code>. 3) <b>Substitution dans une phrase</b> : seulement entre <b>doubles</b> guillemets <code>\"…${nom}…\"</code> ; les simples quotes bloquent tout ; les backquotes / <code>$( )</code> exécutent une commande."),
("Q3. bash -x tp/script1.sh : conclusion, intérêt ?",
 "<code>-x</code> affiche chaque ligne <b>après substitution</b>, précédée de <code>+</code>, avant de l'exécuter : c'est un mode <b>débogage</b> qui montre les valeurs réelles des variables.", R("bash -x tp/script1.sh")),
("Q4. Forme 2 : tp/script1.sh et ./script1.sh fonctionnent ?",
 "<b>Oui dans les deux cas</b>, car le script est exécutable et a un shebang. On donne un chemin (relatif depuis ~ ou <code>./</code> depuis tp).", R("tp/script1.sh; cd TP; ./script1.sh")),
("Modif. Q4 : enlever ./ → script1.sh",
 "<b>Échec</b> « commande introuvable » : sans chemin, Bash cherche la commande dans les dossiers du <code>PATH</code>, et le dossier courant n'y est pas (sécurité).", R("script1.sh", cwd='~/tp')),
("Modif. Q4 : enlever le . → /script1.sh",
 "<b>Échec</b> : <code>/script1.sh</code> est un chemin absolu à la <b>racine</b> du système, où le fichier n'existe pas.", R("/script1.sh", cwd='~/tp')),
("Modif. Q4 : enlever la / → .script1.sh",
 "<b>Échec</b> : Bash cherche une commande nommée <code>.script1.sh</code> (un fichier caché) dans le PATH : introuvable.", R(".script1.sh", cwd='~/tp')),
("Modif. Q4 : chmod -x script1.sh puis ./script1.sh",
 "<b>Échec</b> « Permission non accordée » : la forme 2 exige le droit d'exécution x. (La forme 1 <code>bash script1.sh</code> marcherait toujours.) Remettre <code>chmod +x</code>.", R("chmod -x script1.sh; ./script1.sh; chmod +x script1.sh", cwd='~/tp')),
("Q5. Forme 3 : . tp/script1.sh fonctionne ? Et source ?",
 "<b>Oui.</b> Le point (suivi d'un espace) est une commande, identique à <code>source</code> : le shell <b>courant</b> lit et exécute le fichier, sans lancer de nouveau Bash.", R(". tp/script1.sh; source tp/script1.sh")),
("Q6. Valeur de la variable PATH (avec env).",
 "<code>env</code> liste les variables d'environnement. PATH contient la liste des dossiers où chercher les commandes, séparés par <code>:</code>, par exemple <code>/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games</code> (la valeur exacte dépend de la machine).", R("env | grep '^PATH'", "export PATH=/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games")),
("Q7. Récupérer le contenu d'une seule variable, par exemple HOME.",
 "Comme dans le script : <code>echo ${HOME}</code>. (Aussi : <code>printenv HOME</code> ou <code>env | grep ^HOME</code>.)", R("echo ${HOME}", "export HOME=/home/user")),
("Q8. MonNom=toto puis env | grep MonNom : elle fait partie de l'environnement ?",
 "<b>Non</b> : rien ne s'affiche. Une variable créée en console est une variable <b>locale au shell</b>, pas une variable d'environnement.", R("MonNom=toto; env | grep MonNom; echo \"(rien trouvé)\"")),
("Q9. echo ${MonNom} : conclure.",
 "Affiche <code>toto</code> : la variable existe bien dans le shell, mais pas dans l'environnement. Ce ne sont <b>pas le même espace mémoire</b> : l'environnement est transmis aux programmes lancés (processus fils), les variables du shell non, sauf si on fait <code>export MonNom</code>.", R("MonNom=toto; echo ${MonNom}")),
("Q10. Forme 1 (bash tp/script2.sh) : A) MonNom vue ? B) MaVariable transmise ? C) répertoire changé pendant ? D) après ?",
 "A) <b>Non</b> : « Je m'appelle » sans nom, car <code>bash</code> lance un <b>nouveau processus</b> qui ne reçoit que l'environnement (MonNom n'est pas exportée). B) <b>Non</b> : MaVariable meurt avec le processus fils. C) <b>Non</b> : le script s'exécute dans le répertoire courant (~), pas dans TP. D) <b>Non</b>.", R("MonNom=toto\necho \"Le répertoire courant avant exécution de script2 est : $(pwd)\"\nbash tp/script2.sh\necho \"MaVariable=${MaVariable}\"\necho \"Le répertoire courant après exécution de script2 est : $(pwd)\"")),
("Q11. Forme 2 (tp/script2.sh) : mêmes questions.",
 "Mêmes réponses qu'en forme 1 : A) <b>Non</b>, B) <b>Non</b>, C) <b>Non</b>, D) <b>Non</b>. Le shebang lance lui aussi un <b>nouveau</b> Bash (processus fils).", R("MonNom=toto\necho \"Le répertoire courant avant exécution de script2 est : $(pwd)\"\ntp/script2.sh\necho \"MaVariable=${MaVariable}\"\necho \"Le répertoire courant après exécution de script2 est : $(pwd)\"")),
("Q12. Forme 3 (. tp/script2.sh) : mêmes questions.",
 "A) <b>Oui</b> : « Je m'appelle toto ». B) <b>Oui</b> : <code>MaVariable=OK</code> existe après. C) <b>Non</b>. D) <b>Non</b>. Avec <code>source</code>, le script est exécuté <b>dans le shell courant</b>, comme si on avait tapé ses lignes : il voit et modifie ses variables (comme <code>#include</code> en C). Si le script faisait un <code>cd</code>, le répertoire de la console changerait aussi.", R("MonNom=toto\necho \"Le répertoire courant avant exécution de script2 est : $(pwd)\"\n. tp/script2.sh\necho \"MaVariable=${MaVariable}\"\necho \"Le répertoire courant après exécution de script2 est :\"\npwd")),
("Q13. script3.sh qui utilise mabibli.sh (variable MonNom et function1).",
 "<pre class='cmd'>#!/usr/bin/bash\n\nPATH=~/tp:$PATH\n\n. mabibli.sh        # forme 3 : source\n\necho ${MonNom}\nfunction1</pre>Avec la forme 1 (<code>bash mabibli.sh</code>), MonNom est vide et function1 « introuvable ».", R("bash tp/script3.sh", "printf '#!/usr/bin/bash\\n\\nPATH=~/tp:$PATH\\n\\n. mabibli.sh\\n\\necho ${MonNom}\\nfunction1\\n' > tp/script3.sh; chmod +x tp/script3.sh")),
("Q14. Quelle(s) forme(s) fonctionne(nt) ? Justifier.",
 "<b>Seule la forme 3</b> (<code>. mabibli.sh</code> ou <code>source mabibli.sh</code>). Les formes 1 et 2 exécutent la bibliothèque dans un <b>processus fils</b> : la variable et la fonction y sont créées puis disparaissent à la fin, script3 ne les voit pas (comme Q10/Q11). La forme 3 insère le code dans le script courant (comme Q12).", R("bash tp/script3.sh", "printf '#!/usr/bin/bash\\n\\nPATH=~/tp:$PATH\\n\\nbash mabibli.sh   # forme 1\\n\\necho ${MonNom}\\nfunction1\\n' > tp/script3.sh")),
("Q15. Conclure.",
 "Pour utiliser une <b>bibliothèque</b> (variables, fonctions), il faut la charger avec <code>source</code> (<code>.</code>) : c'est la seule forme qui partage l'espace mémoire du script appelant."),
("Q16. Commenter la ligne 3 (PATH=~/tp:$PATH) et relancer : que se passe-t-il ?",
 "Si on lance script3.sh depuis ~ : <b>échec</b> « mabibli.sh : Aucun fichier ou dossier de ce nom ». <code>source</code> cherche un nom sans <code>/</code> dans le <b>PATH</b> puis dans le répertoire courant (~), et ~/tp n'y est plus. Ça ne marche que si on lance le script depuis tp. D'où l'intérêt d'ajouter ~/tp au PATH (ou d'écrire le chemin complet <code>. ~/tp/mabibli.sh</code>).", R("bash tp/script3.sh", "printf '#!/usr/bin/bash\\n\\n#PATH=~/tp:$PATH\\n\\n. mabibli.sh\\n\\necho ${MonNom}\\nfunction1\\n' > tp/script3.sh")),
])

# ------------------------------------------------------------------ TP5b
tp("tp5b", "TP5b — Bash : les variables (portée, paramètres, read, heredoc)", "Portée des variables, paramètres d'un script, read, un script qui écrit un script, sauvegarde dans un fichier.", [
("Q1. Compléter s1.sh (a=10, b=20) et les affichages.",
 "<pre class='cmd'>#!/usr/bin/bash\na=10\nb=20\n\nf1() {\n    local b=30\n    c=30\n    echo \"Pendant l'exécution de la fonction f1 :\"\n    echo \"a=$a\"\n    echo \"b=$b\"\n    echo \"c=$c\"\n    a=40\n}\n\necho \"Avant exécution de la fonction f1 :\"\necho \"a=$a\"; echo \"b=$b\"; echo \"c=$c\"\nf1\necho \"Après exécution de la fonction f1 :\"\necho \"a=$a\"; echo \"b=$b\"; echo \"c=$c\"</pre><i>Le sujet écrit <code>#/usr/bin/bash</code> sans le <code>!</code> : ce n'est alors qu'un commentaire, le shebang correct est <code>#!/usr/bin/bash</code>.</i>", R("chmod +x tp/s1.sh; tp/s1.sh")),
("A) f1() est-elle exécutée quand Bash lit sa définition ?",
 "<b>Non.</b> Bash enregistre seulement la fonction ; elle n'est exécutée qu'à son <b>appel</b> (la ligne <code>f1</code>). Preuve : « Pendant l'exécution » n'apparaît qu'après « Avant exécution »."),
("B) Lister les variables globales.",
 "<b>a</b>, <b>b</b> (celle à 20) et <b>c</b> (créée dans f1 sans <code>local</code>)."),
("C) Portée d'une variable globale ?",
 "Tout le script, à partir du moment où elle est créée (y compris dans les fonctions)."),
("D) Une variable globale est-elle vue dans une fonction ?",
 "<b>Oui</b> : dans f1, <code>a=10</code> s'affiche."),
("E) Une variable globale peut-elle être modifiée dans une fonction ?",
 "<b>Oui</b> : <code>a=40</code> dans f1 → après l'appel, <code>a=40</code>."),
("F) Y a-t-il une variable locale ?",
 "<b>Oui</b> : <code>b</code> déclarée avec <code>local b=30</code> dans f1."),
("G) Portée d'une variable locale ?",
 "Seulement la fonction où elle est déclarée : dans f1, <code>b=30</code> ; elle <b>masque</b> la globale b du même nom."),
("H) Que devient une variable locale après sa portée ?",
 "Elle est <b>détruite</b> à la sortie de la fonction : après f1, <code>b</code> vaut de nouveau 20 (la globale, jamais modifiée)."),
("I) c définie dans f1 est-elle globale ou locale ?",
 "<b>Globale</b> : déclarée sans <code>local</code>. Après f1, <code>c=30</code> s'affiche."),
("J) Quand commence-t-elle à exister, jusqu'à quand ?",
 "Elle existe à partir de l'<b>exécution</b> de la ligne <code>c=30</code> pendant l'appel de f1 (avant f1, <code>c=</code> est vide), et jusqu'à la <b>fin du script</b>."),
("Q2. Script « calcule » : calcule \"10 + 6\" affiche 16.",
 "<pre class='cmd'>#!/usr/bin/bash\n# usage : calcule \"10 + 6\"\necho $(( $1 ))</pre><code>$1</code> = le 1er argument du script (ici toute la chaîne \"10 + 6\" grâce aux guillemets) ; <code>$(( ))</code> = calcul arithmétique entier. Les guillemets sont nécessaires pour <code>*</code>, sinon le shell le remplacerait par la liste des fichiers. La division est entière (17/5 = 3).", R("chmod +x tp/calcule; tp/calcule \"10 + 6\"; tp/calcule \"7 * 3\"; tp/calcule \"17 / 5\"")),
("Q2 A) Fonctionne avec des nombres négatifs ?",
 "<b>Oui</b> : <code>$(( ))</code> gère le signe <code>-</code>.", R("tp/calcule \"-4 * 5\"; tp/calcule \"10 - -6\"")),
("Q3. s2.sh : read seul.",
 "<code>read</code> sans variable <b>met le script en pause</b> jusqu'à ce qu'on appuie sur Entrée (Ctrl+C arrête le script). Le texte tapé va dans la variable par défaut <code>REPLY</code>.", R("printf '\\n' | bash tp/s2.sh", "printf '#!/usr/bin/bash\\necho \"Tapez Enter pour continuer ou CTRL+C pour sortir\"\\nread\\necho \"Vous avez choisi de continuer\"\\n' > tp/s2.sh")),
("Q3. s3.sh : read ans.",
 "<code>read ans</code> range ce que l'utilisateur tape dans la variable <code>ans</code>, utilisée ensuite avec <code>${ans}</code>.", R("echo 42 | bash tp/s3.sh", "printf '#!/usr/bin/bash\\necho \"Entrez un nombre : \"\\nread ans\\necho \"Vous avez choisi le nombre ${ans}\"\\n' > tp/s3.sh")),
("Q4. Remplacer echo par echo -n : différence ?",
 "<code>-n</code> supprime le <b>retour à la ligne</b> final : on tape la réponse sur la <b>même ligne</b> que la question."),
("s4.sh : plusieurs nombres dans une seule variable.",
 "Avec une seule variable, <code>read a</code> met <b>toute la ligne</b> dans <code>a</code>.", R("echo 1 2 3 | bash tp/s4.sh; echo", "printf '#!/usr/bin/bash\\necho -n \"Entrez plus d\\x27un nombre séparés par des espaces : \"\\nread a\\necho \"Vous avez choisi les nombres ${a}\"\\n' > tp/s4.sh")),
("Q5. s5.sh : read -p … a b. Qu'apporte -p ?",
 "<code>-p \"texte\"</code> affiche l'<b>invite</b> directement (plus besoin d'echo). Avec 2 variables : le 1er mot va dans <code>a</code>, <b>tout le reste</b> dans <code>b</code> (avec 3 nombres, b = « 2 3 »).", R("echo 1 2 | bash tp/s5.sh; echo 1 2 3 | bash tp/s5.sh", "printf '#!/usr/bin/bash\\nread -p \"Entrez plus d\\x27un nombre séparés par des espaces : \" a b\\necho \"a=${a}\"\\necho \"b=${b}\"\\n' > tp/s5.sh")),
("Q6. read -s : qu'apporte -s ?",
 "<code>-s</code> (silent) : la saisie <b>ne s'affiche pas</b> à l'écran, pour les mots de passe."),
("Q7. Conclure sur read.",
 "<code>read [options] var1 var2…</code> lit une ligne au clavier et la découpe en mots : un mot par variable, le reste dans la dernière (dans <code>REPLY</code> s'il n'y a pas de variable). Options : <code>-p</code> invite, <code>-s</code> saisie cachée (aussi <code>-n</code> nombre de caractères, <code>-t</code> délai)."),
("Q8. Tester s6.sh puis le supprimer.",
 "<pre class='cmd'>#!/usr/bin/bash\nread -p \"Votre prénom : \" name\necho \"Bonjour ${name}\"</pre>Il demande le prénom puis affiche « Bonjour … ». Suppression : <code>rm s6.sh</code>.", R("echo Jean | bash s6.sh; echo; rm s6.sh", "printf '#!/usr/bin/bash\\nread -p \"Votre prénom : \" name\\necho \"Bonjour ${name}\"\\n' > tp/s6.sh", cwd='~/tp')),
("Q9. s7.sh recrée s6.sh avec cat << EOF : qu'est-ce qui ne marche pas ?",
 "Dans un heredoc <code>&lt;&lt; EOF</code> non protégé, Bash <b>substitue les variables</b> au moment où s7 s'exécute : <code>${name}</code> est vide et disparaît. Le s6.sh recréé contient <code>echo \"Bonjour \"</code> : il n'affiche plus le prénom.", R("bash s7.sh; cat s6.sh; echo Jean | bash s6.sh; echo", "printf '#!/usr/bin/bash\\ncat << EOF > s6.sh\\n#!/usr/bin/bash\\nread -p \"Votre prénom : \" name\\necho \"Bonjour ${name}\"\\nEOF\\n' > tp/s7.sh", cwd='~/tp')),
("Q10. Corriger s7.sh.",
 "Il faut empêcher la substitution : soit protéger le <b>délimiteur</b> <code>&lt;&lt; 'EOF'</code> (tout le texte devient littéral), soit échapper le dollar : <code>\\${name}</code>.<pre class='cmd'>#!/usr/bin/bash\ncat &lt;&lt; 'EOF' &gt; s6.sh\n#!/usr/bin/bash\nread -p \"Votre prénom : \" name\necho \"Bonjour ${name}\"\nEOF</pre>", R("bash s7.sh; cat s6.sh; echo Jean | bash s6.sh; echo", "printf '#!/usr/bin/bash\\ncat << \\x27EOF\\x27 > s6.sh\\n#!/usr/bin/bash\\nread -p \"Votre prénom : \" name\\necho \"Bonjour ${name}\"\\nEOF\\n' > tp/s7.sh", cwd='~/tp')),
("Q11. Script qui demande un paramètre et sa valeur et les stocke dans data (paramètre=valeur).",
 "<pre class='cmd'>#!/usr/bin/bash\nread -p \"Nom du paramètre : \" param\nread -p \"Valeur : \" value\necho \"${param}=${value}\" &gt;&gt; data\n# Vérification\ncat data</pre><code>&gt;&gt;</code> ajoute la ligne à la fin du fichier (avec <code>&gt;</code>, on écraserait les précédentes).", R("printf 'ip\\n192.168.1.10\\n' | bash save.sh >/dev/null; printf 'dns\\n8.8.8.8\\n' | bash save.sh", "printf '#!/usr/bin/bash\\nread -p \"Nom du paramètre : \" param\\nread -p \"Valeur : \" value\\necho \"${param}=${value}\" >> data\\ncat data\\n' > tp/save.sh; rm -f tp/data", cwd='~/tp')),
("Q11 A) Peut-on entrer plusieurs fois le même paramètre ?",
 "<b>Oui</b>, et c'est un défaut : le script ajoute la ligne sans vérifier, on obtient des doublons (corrigé au TP5c).", R("printf 'ip\\n10.0.0.1\\n' | bash save.sh", cwd='~/tp')),
])

# ------------------------------------------------------------------ TP5c
tp("tp5c", "TP5c — Bash : les décisions ([[ ]], (( )), if, case)", "Tests sans if avec && et ||, statut $?, vérifier la saisie, if/elif/else et case.", [
("Q1. Compléter save-data.sh pour n'écrire le paramètre que s'il n'existe pas déjà.",
 "<pre class='cmd'>#!/usr/bin/bash\nread -p \"Entrez le nom d'un paramètre puis sa valeur séparés par un espace : \" param value\n# Est-ce qu'une ligne du fichier data commence avec ${param} ?\n[[ $(grep \"^${param}\" data) ]] &amp;&amp; OK=0 || OK=1\n# Si non, on inscrit la ligne ${param}=${value}\n(( OK == 1 )) &amp;&amp; echo \"${param}=${value}\" &gt;&gt; data\n# Vérification\ncat data</pre><code>grep \"^${param}\"</code> cherche une ligne qui <b>commence</b> par le paramètre ; <code>[[ texte ]]</code> est vrai si le texte n'est pas vide ; <code>A &amp;&amp; B</code> exécute B si A réussit, <code>A || B</code> si A échoue. On écrit seulement si OK vaut 1 (paramètre absent). <i>Mieux : <code>\"^${param}=\"</code> pour que « ip » ne bloque pas « ipv6 ».</i>", R("printf 'ip=192.168.1.10\\n' > data; echo 'ip 10.0.0.1' | bash save-data.sh; echo; echo 'dns 8.8.8.8' | bash save-data.sh", "printf '#!/usr/bin/bash\\nread -p \"Entrez le nom d\\x27un paramètre puis sa valeur séparés par un espace : \" param value\\n[[ $(grep \"^${param}\" data) ]] && OK=0 || OK=1\\n(( OK == 1 )) && echo \"${param}=${value}\" >> data\\ncat data\\n' > tp/save-data.sh", cwd='~/tp')),
("Q2. Enlever le $() : [[ grep \"^${param}\" data ]].",
 "<b>Erreur de syntaxe</b> : dans <code>[[ ]]</code>, Bash attend une expression de test, pas une commande ; « grep … data » y est vu comme plusieurs mots → « opérateur binaire conditionnel attendu ». <code>$(commande)</code> = <b>substitution de commande</b> : exécute la commande et remplace par ce qu'elle <b>affiche</b>.", R("echo 'ip 1' | bash save-data2.sh", "sed 's/\\[\\[ \\$(grep \"^${param}\" data) \\]\\]/[[ grep \"^${param}\" data ]]/' tp/save-data.sh > tp/save-data2.sh", cwd='~/tp')),
("Q3. Réécrire avec grep hors test et le statut $?.",
 "<pre class='cmd'>#!/usr/bin/bash\nread -p \"Entrez le nom d'un paramètre puis sa valeur séparés par un espace : \" param value\ngrep \"^${param}=\" data &amp;&gt; /dev/null\nif (( $? != 0 )); then\n    echo \"${param}=${value}\" &gt;&gt; data\nfi\ncat data</pre><code>$?</code> = statut de la dernière commande : grep renvoie <b>0 s'il a trouvé</b>, 1 sinon. <code>&amp;&gt; /dev/null</code> jette l'affichage (sortie et erreurs).", R("printf 'ip=192.168.1.10\\n' > data; echo 'ip 10.0.0.1' | bash save-data3.sh; echo; echo 'gw 192.168.1.1' | bash save-data3.sh", "printf '#!/usr/bin/bash\\nread -p \"Entrez le nom d\\x27un paramètre puis sa valeur séparés par un espace : \" param value\\ngrep \"^${param}=\" data &> /dev/null\\nif (( $? != 0 )); then\\n    echo \"${param}=${value}\" >> data\\nfi\\ncat data\\n' > tp/save-data3.sh", cwd='~/tp')),
("Q4. read … ans puis echo ${#ans} : conclure.",
 "<code>${#ans}</code> donne le <b>nombre de caractères</b> de la variable (espaces compris), pas le nombre de mots : 0 si rien n'est tapé.", R("echo 'ab cd' | (read ans; echo ${#ans}); echo '' | (read ans; echo ${#ans})")),
("Q5. read … a b puis echo ${#b} : conclure.",
 "<code>b</code> reçoit tout ce qui suit le 1er mot : <code>${#b}</code> est son nombre de caractères ; il vaut 0 si on a tapé un seul mot. Ça ne compte toujours pas les mots.", R("echo 'x y z' | (read a b; echo \"b=$b  ${#b}\"); echo 'x' | (read a b; echo \"b=$b  ${#b}\")")),
("Q6. echo $b | wc -w : conclure.",
 "<code>wc -w</code> compte les <b>mots</b> : on sait combien de mots ont été tapés en plus du premier. 0 → un seul paramètre saisi ; 1 → deux ; etc.", R("echo 'x y z' | (read a b; echo $b | wc -w); echo 'x y' | (read a b; echo $b | wc -w); echo 'x' | (read a b; echo $b | wc -w)")),
("Q7. save-data.sh qui vérifie le nombre de paramètres et quitte avec le statut 1 si incorrect.",
 "<pre class='cmd'>#!/usr/bin/bash\nread -p \"Entrez le nom d'un paramètre puis sa valeur séparés par un espace : \" param value\nif [[ -z \"${param}\" || $(echo ${value} | wc -w) -ne 1 ]]; then\n    echo \"Erreur : il faut exactement 2 éléments (paramètre valeur)\"\n    exit 1\nfi\ngrep \"^${param}=\" data &amp;&gt; /dev/null || echo \"${param}=${value}\" &gt;&gt; data\ncat data</pre><code>-z</code> : chaîne vide ; <code>-ne</code> : différent (nombres) ; <code>exit 1</code> : quitte avec le statut 1 (erreur).", R("echo 'ip' | bash save-data4.sh; echo \"statut=$?\"; echo 'a b c' | bash save-data4.sh; echo \"statut=$?\"; echo 'mask 255.255.255.0' | bash save-data4.sh; echo \"statut=$?\"", "printf 'ip=192.168.1.10\\n' > tp/data; printf '#!/usr/bin/bash\\nread -p \"Entrez le nom d\\x27un paramètre puis sa valeur séparés par un espace : \" param value\\nif [[ -z \"${param}\" || $(echo ${value} | wc -w) -ne 1 ]]; then\\n    echo \"Erreur : il faut exactement 2 éléments (paramètre valeur)\"\\n    exit 1\\nfi\\ngrep \"^${param}=\" data &> /dev/null || echo \"${param}=${value}\" >> data\\ncat data\\n' > tp/save-data4.sh", cwd='~/tp')),
("Q8. Compléter valid-choice.sh (case).",
 "<pre class='cmd'>#!/usr/bin/bash\nOK=1; ERROR=1\nread -p \"Voulez-vous continuer [Y/n] : \" ans\ncase ${ans} in\n    ''|Y|y)\n        echo \"Vous voulez continuer\"\n        OK=0;ERROR=0;;\n    N|n)\n        echo \"Vous ne voulez pas continuer\"\n        ERROR=0;;\n    *)    #Tous les autres choix\n        echo \"Erreur : Choix invalide !\";;\nesac\necho \"OK=${OK}\"\necho \"ERROR=${ERROR}\"</pre><code>|</code> = « ou » entre plusieurs valeurs ; <code>''</code> = Entrée seule (choix par défaut Y, en majuscule) ; <code>*</code> = tout le reste ; chaque cas se termine par <code>;;</code>.", R("echo '' | bash valid-choice.sh; echo; echo n | bash valid-choice.sh; echo; echo z | bash valid-choice.sh", "printf '#!/usr/bin/bash\\nOK=1; ERROR=1\\nread -p \"Voulez-vous continuer [Y/n] : \" ans\\ncase ${ans} in\\n    \\x27\\x27|Y|y)\\n        echo \"Vous voulez continuer\"\\n        OK=0;ERROR=0;;\\n    N|n)\\n        echo \"Vous ne voulez pas continuer\"\\n        ERROR=0;;\\n    *)\\n        echo \"Erreur : Choix invalide !\";;\\nesac\\necho \"OK=${OK}\"\\necho \"ERROR=${ERROR}\"\\n' > tp/valid-choice.sh", cwd='~/tp')),
("Q9. Réécrire avec if / elif / else. Quel code est le plus simple ?",
 "<pre class='cmd'>#!/usr/bin/bash\nOK=1; ERROR=1\nread -p \"Voulez-vous continuer [Y/n] : \" ans\nif [[ -z \"${ans}\" || \"${ans}\" == \"Y\" || \"${ans}\" == \"y\" ]]; then\n    echo \"Vous voulez continuer\"\n    OK=0; ERROR=0\nelif [[ \"${ans}\" == \"N\" || \"${ans}\" == \"n\" ]]; then\n    echo \"Vous ne voulez pas continuer\"\n    ERROR=0\nelse\n    echo \"Erreur : Choix invalide !\"\nfi\necho \"OK=${OK}\"; echo \"ERROR=${ERROR}\"</pre>Le <b>case</b> est plus simple et plus lisible quand on compare <b>une même variable</b> à plusieurs valeurs ; if est nécessaire pour des tests plus variés (nombres, fichiers, plusieurs variables).", R("echo y | bash valid-if.sh; echo; echo N | bash valid-if.sh", "printf '#!/usr/bin/bash\\nOK=1; ERROR=1\\nread -p \"Voulez-vous continuer [Y/n] : \" ans\\nif [[ -z \"${ans}\" || \"${ans}\" == \"Y\" || \"${ans}\" == \"y\" ]]; then\\n    echo \"Vous voulez continuer\"\\n    OK=0; ERROR=0\\nelif [[ \"${ans}\" == \"N\" || \"${ans}\" == \"n\" ]]; then\\n    echo \"Vous ne voulez pas continuer\"\\n    ERROR=0\\nelse\\n    echo \"Erreur : Choix invalide !\"\\nfi\\necho \"OK=${OK}\"; echo \"ERROR=${ERROR}\"\\n' > tp/valid-if.sh", cwd='~/tp')),
])

# ------------------------------------------------------------------ TP5d
W = "printf '#!/bin/bash\\n%s' > tp/%s"
tp("tp5d", "TP5d — Bash : les boucles (while, until, for)", "while, until, for sur listes, tableaux, plages, fichiers, style C, continue/break, tableaux associatifs, sortie de commandes.", [
("Q1. valid-choice.sh qui repose la question tant que le choix n'est pas dans [Y, y, N, n] (while).",
 "<pre class='cmd'>#!/usr/bin/bash\nread -p \"Voulez-vous continuer [Y/n] : \" ans\nwhile [[ \"${ans}\" != [YyNn] ]]; do\n    echo \"Erreur : Choix invalide !\"\n    read -p \"Voulez-vous continuer [Y/n] : \" ans\ndone\necho \"Vous avez choisi : ${ans}\"</pre><code>while</code> répète tant que la condition est <b>vraie</b>. <code>[YyNn]</code> est un motif : un seul caractère parmi Y, y, N, n. <i>Le sujet impose ici un choix parmi Y, y, N, n : Entrée seule est refusée.</i>", R("printf 'z\\nabc\\ny\\n' | bash vc-while.sh", "printf '#!/usr/bin/bash\\nread -p \"Voulez-vous continuer [Y/n] : \" ans\\nwhile [[ \"${ans}\" != [YyNn] ]]; do\\n    echo \"Erreur : Choix invalide !\"\\n    read -p \"Voulez-vous continuer [Y/n] : \" ans\\ndone\\necho \"Vous avez choisi : ${ans}\"\\n' > tp/vc-while.sh", cwd='~/tp')),
("Q2. Même script avec until.",
 "<pre class='cmd'>#!/usr/bin/bash\nread -p \"Voulez-vous continuer [Y/n] : \" ans\nuntil [[ \"${ans}\" == [YyNn] ]]; do\n    echo \"Erreur : Choix invalide !\"\n    read -p \"Voulez-vous continuer [Y/n] : \" ans\ndone\necho \"Vous avez choisi : ${ans}\"</pre><code>until</code> répète <b>jusqu'à ce que</b> la condition devienne vraie : c'est l'inverse de while, on inverse donc le test (<code>==</code> au lieu de <code>!=</code>).", R("printf 'x\\nN\\n' | bash vc-until.sh", "printf '#!/usr/bin/bash\\nread -p \"Voulez-vous continuer [Y/n] : \" ans\\nuntil [[ \"${ans}\" == [YyNn] ]]; do\\n    echo \"Erreur : Choix invalide !\"\\n    read -p \"Voulez-vous continuer [Y/n] : \" ans\\ndone\\necho \"Vous avez choisi : ${ans}\"\\n' > tp/vc-until.sh", cwd='~/tp')),
("Q3. for i in 3 5 7 9 11 44 en console.",
 "La variable <code>i</code> (l'<b>itérateur</b>) prend tour à tour chaque valeur de la liste ; la boucle s'arrête à la fin de la liste.", R("for i in 3 5 7 9 11 44; do\n    echo $i\ndone")),
("Q4. L'ordre des nombres a-t-il de l'importance ?",
 "La boucle parcourt la liste <b>dans l'ordre où on l'écrit</b>, sans trier : l'ordre n'a pas d'importance pour son fonctionnement, seulement pour l'ordre d'affichage.", R("for i in 44 3 11 7; do echo $i; done")),
("Q5. word-list.sh : liste de mots.",
 "Chaque <b>mot</b> (séparé par des espaces) est traité tour à tour, comme les nombres.", R("bash word-list.sh", W % ("for word in This is a sequence of words; do\\n  echo $word\\ndone\\n", "word-list.sh"), cwd='~/tp')),
("Q6. word-array.sh : A) Comment passe \"Arch Linux\" ?",
 "Sans guillemets autour de <code>${distributions[@]}</code>, \"Arch Linux\" est <b>coupé en deux</b> : « Arch » puis « Linux » sur deux lignes (découpage sur les espaces).", R("bash word-array.sh", W % ("distributions=(\"Ubuntu\" \"Fedora\" \"Manjaro\" \"Arch Linux\" \"EndeavourOS\" \"Garuda\")\\nfor distro in ${distributions[@]}; do\\n  echo $distro\\ndone\\n", "word-array.sh"), cwd='~/tp')),
("Q6 B) Avec des guillemets : \"${distributions[@]}\".",
 "Chaque élément reste <b>entier</b> : « Arch Linux » sur une seule ligne. C'est la bonne façon de parcourir un tableau.", R("bash word-array-b.sh", W % ("distributions=(\"Ubuntu\" \"Fedora\" \"Manjaro\" \"Arch Linux\" \"EndeavourOS\" \"Garuda\")\\nfor distro in \"${distributions[@]}\"; do\\n  echo $distro\\ndone\\n", "word-array-b.sh"), cwd='~/tp')),
("Q6 C) \"${distributions[*]}\" au lieu de @.",
 "Avec <code>*</code> entre guillemets, tout le tableau devient <b>un seul élément</b> : une seule ligne avec toutes les distributions. <code>\"${t[@]}\"</code> = un argument par élément ; <code>\"${t[*]}\"</code> = un seul argument.", R("bash word-array-c.sh", W % ("distributions=(\"Ubuntu\" \"Fedora\" \"Manjaro\" \"Arch Linux\" \"EndeavourOS\" \"Garuda\")\\nfor distro in \"${distributions[*]}\"; do\\n  echo $distro\\ndone\\n", "word-array-c.sh"), cwd='~/tp')),
("Q6 D) Séparer les éléments avec des virgules ?",
 "<b>Non</b> : dans <code>( )</code>, le séparateur est l'espace. Sans espaces, <code>(\"Ubuntu\",\"Fedora\")</code> donne <b>un seul</b> élément « Ubuntu,Fedora » ; avec des espaces, les virgules restent collées aux mots (« Ubuntu, »).", R("bash word-array-d.sh", W % ("distributions=(\"Ubuntu\",\"Fedora\",\"Arch Linux\")\\nfor distro in \"${distributions[@]}\"; do echo \"[$distro]\"; done\\ndistributions=(\"Ubuntu\" , \"Fedora\")\\nfor distro in \"${distributions[@]}\"; do echo \"[$distro]\"; done\\n", "word-array-d.sh"), cwd='~/tp')),
("Q6 E) for distro in {\"Ubuntu\",\"Fedora\",…,\"Arch Linux\",…}",
 "Fonctionne : les accolades font une <b>expansion</b> en liste de mots, et les guillemets gardent « Arch Linux » entier. Il ne faut <b>aucun espace</b> entre les éléments.", R("for distro in {\"Ubuntu\",\"Fedora\",\"Manjaro\",\"Arch Linux\",\"EndeavourOS\",\"Garuda\"}; do echo $distro; done")),
("Q7. number-range.sh : for i in {1..10}.",
 "<code>{1..10}</code> génère la plage de 1 à 10 (sans espace dans les accolades).", R("bash number-range.sh", W % ("for i in {1..10}; do\\n  echo \"i=$i\"\\ndone\\n", "number-range.sh"), cwd='~/tp')),
("Q8. number-range2.sh : {0..32..4}.",
 "Le 3e nombre est le <b>pas</b> : 0, 4, 8 … 32.", R("bash number-range2.sh", W % ("for i in {0..32..4}; do\\n  echo \"i=$i\"\\ndone\\n", "number-range2.sh"), cwd='~/tp')),
("Q9. filenames.sh : for file in *.sh.",
 "Le joker <code>*.sh</code> est remplacé par la liste des fichiers .sh du répertoire courant (triés par ordre alphabétique).", R("bash filenames.sh | head -8", W % ("for file in *.sh; do\\n  echo \"$file\"\\ndone\\n", "filenames.sh"), cwd='~/tp')),
("Q10. Avec *.test (aucun fichier) : conclure.",
 "On obtient <b>une ligne</b> : <code>*.test</code> lui-même. Si aucun fichier ne correspond, Bash laisse le motif <b>tel quel</b> comme une chaîne. Le corps de la boucle ne doit donc traiter que les éléments différents du joker.", R("bash filenames2.sh", W % ("for file in *.test; do\\n  echo \"$file\"\\ndone\\n", "filenames2.sh"), cwd='~/tp')),
("Q10 A) Supprimer le résultat parasite.",
 "<pre class='cmd'>for file in *.test; do\n  [[ \"${file}\" != \"*.test\" ]] &amp;&amp; echo \"$file\"\ndone</pre>(Autre solution : <code>shopt -s nullglob</code>, qui remplace un motif sans correspondance par rien.)", R("bash filenames3.sh; echo \"(aucune ligne)\"", W % ("for file in *.test; do\\n  [[ \"${file}\" != \"*.test\" ]] && echo \"$file\"\\ndone\\n", "filenames3.sh"), cwd='~/tp')),
("Q11. for file in tp/*.sh depuis le répertoire personnel : conclure.",
 "Les noms obtenus contiennent le <b>chemin</b> (<code>tp/script1.sh</code>…). Il faut en tenir compte : utiliser <code>\"$file\"</code> tel quel pour y accéder, ou <code>basename \"$file\"</code> pour n'avoir que le nom ; et le test parasite doit comparer avec <code>\"tp/*.sh\"</code>.", R("bash filenames4.sh | head -5", "printf '#!/bin/bash\\nfor file in tp/*.sh; do\\n  echo \"$file\"\\ndone\\n' > filenames4.sh")),
("Q12. c-like.sh : for (( i=1; i<=10; i++ )).",
 "Boucle à 3 termes comme en C : valeur de départ, condition pour continuer, incrémentation. S'arrête quand i vaut 11.", R("bash c-like.sh", W % ("for (( i=1; i<=10; i++ )); do\\n  echo \"i=$i\"\\ndone\\n", "c-like.sh"), cwd='~/tp')),
("Q13. c-like2.sh : de 15 à rebours par pas de 3.",
 "<code>i-=3</code> décrémente de 3 : 15, 12, 9, 6, 3 ; à 0 la condition <code>i&gt;0</code> est fausse.", R("bash c-like2.sh", W % ("for (( i=15; i>0; i-=3 )); do\\n  echo \"i=$i\"\\ndone\\n", "c-like2.sh"), cwd='~/tp')),
("Q14. infini.sh : for (( ; ; )).",
 "Sans aucun terme, la condition est toujours vraie : <b>boucle infinie</b>, un message par seconde (<code>sleep 1</code>) jusqu'à <b>Ctrl+C</b>.", R("timeout 3 bash infini.sh", W % ("for (( ; ; )); do\\n  echo \"Utilisez Ctrl+C pour arrêter...\"\\n  sleep 1\\ndone\\n", "infini.sh"), cwd='~/tp')),
("Q15. word-array2.sh : continue.",
 "<code>continue</code> saute la fin du tour en cours et passe à l'élément suivant : « Arch » n'est pas affiché, les autres oui.", R("bash word-array2.sh", W % ("distributions=(\"Ubuntu Fedora Manjaro Arch EndeavourOS Garuda\")\\nfor distro in ${distributions[@]}; do\\n  if [[ \"$distro\" == \"Arch\" ]] ; then\\n    continue\\n  fi\\n  echo $distro\\ndone\\n", "word-array2.sh"), cwd='~/tp')),
("Q16. word-array3.sh : break. Conclure.",
 "<code>break</code> <b>sort complètement</b> de la boucle : on n'affiche que ce qui précède « Arch ». <code>continue</code> = passer au tour suivant ; <code>break</code> = arrêter la boucle (<code>break 2</code> pour sortir de 2 boucles imbriquées). <i>Remarque : ce tableau ne contient en fait qu'un seul élément (une chaîne) ; c'est l'absence de guillemets autour de <code>${distributions[@]}</code> qui le découpe en mots.</i>", R("bash word-array3.sh", W % ("distributions=(\"Ubuntu Fedora Manjaro Arch EndeavourOS Garuda\")\\nfor distro in ${distributions[@]}; do\\n  if [[ \"$distro\" == \"Arch\" ]] ; then\\n    break\\n  fi\\n  echo $distro\\ndone\\n", "word-array3.sh"), cwd='~/tp')),
("Q17. associative.sh : résultat et justification.",
 "Affiche <b>robin</b> et <b>human</b> (ordre non garanti) : <code>${!animals[@]}</code> (avec <code>!</code>) parcourt les <b>clés</b> du tableau associatif ; pour chaque clé, on teste si sa valeur <code>${animals[$legs]}</code> vaut « Two-legged ». Un tableau associatif se déclare avec <code>declare -A</code>.", R("bash associative.sh", W % ("declare -A animals=( [dog]=Four-legged [cat]=Four-legged [robin]=Two-legged [human]=Two-legged )\\nfor legs in ${!animals[@]}; do\\n  if [ ${animals[$legs]} == \"Two-legged\" ]; then\\n    echo ${legs}\\n  fi\\ndone\\n", "associative.sh"), cwd='~/tp')),
("Q18. commande.sh : for i in $(ls *.sh | sort).",
 "<code>$( )</code> remplace la commande par sa sortie : la liste triée des scripts. Pour chacun, <code>wc</code> affiche lignes, mots, octets et nom.", R("bash commande.sh | head -6", W % ("for i in $(ls *.sh | sort); do\\n  echo $(wc $i)\\ndone\\n", "commande.sh"), cwd='~/tp')),
("Conclusion : quelle boucle choisir ?",
 "<b>for</b> : parcourir une liste connue (mots, nombres, plage, fichiers, tableau, sortie de commande) ou compter (style C). <b>while</b> : répéter tant qu'une condition est vraie (redemander une saisie, lire un fichier ligne par ligne avec <code>while read ligne</code>). <b>until</b> : répéter jusqu'à ce qu'une condition devienne vraie."),
])

# ------------------------------------------------------------------ exécution réelle
def fresh():
    shutil.rmtree(H, ignore_errors=True); os.makedirs(H + '/tp')
    for n, c in SCRIPTS.items():
        open(H + '/tp/' + n, 'w').write(c); os.chmod(H + '/tp/' + n, 0o775)
OUT = {}; ITEMS = []
for t in T:
    fresh()
    newitems = []
    for k, it in enumerate(t['items']):
        q, a = it[0], it[1]; run = it[2] if len(it) > 2 else None
        newitems.append([q, a, ''])
        if not run: continue
        setup, cmd, cwd = run
        if t['id'] == 'tp5a' and k >= 2 and k <= 8: fresh()   # chaque modification part du script d'origine
        d = H + ('/tp' if cwd == '~/tp' else '')
        env = {'HOME': '/home/user', 'PATH': '/usr/local/bin:/usr/bin:/bin', 'LANG': 'C.UTF-8', 'TERM': 'dumb'}
        full = 'cd %s\n%s\ncd %s\n' % (H, setup.replace('~/tp', H + '/tp'), d) + 'umask 002\nexec 2>&1\n' + cmd.replace('~/tp', H + '/tp').replace('tp/', 'tp/') + '\n'
        full = full.replace('PATH=~/tp', 'PATH=' + H + '/tp')
        r = subprocess.run(['bash', '-c', full], capture_output=True, text=True, env=env, timeout=10)
        o = (r.stdout + r.stderr).replace(H, '/home/user').replace('bash: ligne', 'bash: ligne')
        o = re.sub(r'bash: line \d+: ', 'bash: ', o)
        o = re.sub(r'(/home/user/tp/|tp/)?([\w.-]+\.sh): line (\d+): ', r'\1\2: ligne \3: ', o)
        for a_, b_ in [('command not found','commande introuvable'),('Permission denied','Permission non accordée'),('No such file or directory','Aucun fichier ou dossier de ce nom'),('conditional binary operator expected','opérateur binaire conditionnel attendu'),('syntax error near','erreur de syntaxe près de'),('syntax error in conditional expression','erreur de syntaxe dans une expression conditionnelle'),('unexpected token','symbole inattendu'),('Terminated','Complété'),('cannot remove','impossible de supprimer')]: o = o.replace(a_, b_)
        MO={'Jan':'janv.','Feb':'févr.','Mar':'mars','Apr':'avril','May':'mai','Jun':'juin','Jul':'juil.','Aug':'août','Sep':'sept.','Oct':'oct.','Nov':'nov.','Dec':'déc.'}
        o = re.sub(r'^([-dlrwxst]{10}\S*\s+\d+\s+)root root(\s+\d+) (\w{3}) +(\d+) ', lambda m: '%suser user%s %2s %s  ' % (m.group(1), m.group(2), m.group(4), MO.get(m.group(3), m.group(3))), o, flags=re.M)
        L = o.rstrip('\n').split('\n')
        if len(L) > 22: L = L[:22] + ['…']
        path = '~/tp' if cwd == '~/tp' else '~'
        OUT[t['id'] + ':' + str(k)] = {"p": "user@debian13-lycee:" + path + "$", "c": cmd, "o": '\n'.join(L)}
        if t['id'] == 'tp5a' and k >= 2 and k <= 8: fresh()
    t['items'] = newitems
json.dump({"T": T, "OUT": OUT}, open('/tmp/tp5.json', 'w'), ensure_ascii=False)
print(len(T), sum(len(t['items']) for t in T), len(OUT))
