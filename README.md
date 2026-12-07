# testafile-core

NOTE : IL RESTE DES TESTS A FAIRE PENDANT LA SEMAINE POUR VOIR SI CA FONCTIONNE BIEN, NORMALEMENT OUI MAIS JE TE DIRAIS QUAND CA SERA SUR A 100%.

Amuse-toi bien, tout est expliqué clairement.
Lis bien tout et n'oublie pas de tout faire depuis un autre compte que le tiens.
Si quelque chose marche pas alors que les tests sont finis, dis-le moi.


====================================================================
 COMMENT TÉLÉCHARGER UN DÉPÔT GITHUB ET EXÉCUTER UN FICHIER - POWERSHELL
====================================================================

1. OBJECTIF
Les deux commandes ci-dessous téléchargent un dépôt GitHub entier
dans un dossier de votre choix sur votre PC, puis exécutent l'un de
ses fichiers. Choisissez la commande selon votre configuration :

- CAS 1 : Git est installé sur votre PC.
- CAS 2 : Git n'est PAS installé (fonctionne sous Windows 10/11,
  sans logiciel supplémentaire).

2. AVANT DE COMMENCER
- Ouvrez PowerShell : appuyez sur Démarrer, tapez « PowerShell »,
  puis Entrée.
- Pour vérifier si Git est installé, tapez : git --version
  * Un numéro de version (ex. « git version 2.45.0 ») = installé,
    utilisez le CAS 1.
  * « 'git' is not recognized » = non installé, utilisez le CAS 2
    (ou installez Git depuis https://git-scm.com).
- Chaque commande utilise des paramètres fictifs à remplacer :

  OWNER/REPO        le dépôt GitHub, ex. microsoft/PowerShell

  D:\Tools\MyRepo   le dossier où les fichiers du dépôt seront
                    enregistrés (créé automatiquement ; peut être
                    n'importe quel chemin sur votre PC)

  run.ps1           le fichier à exécuter, indiqué par rapport à la
                    racine du dépôt, ex. « run.ps1 »,
                    « scripts\run.ps1 », « tools\main.exe »

  main              la branche par défaut du dépôt : « main » ou
                    « master » (vérifiez le nom de la branche sur la
                    page GitHub du dépôt)

3. CAS 1 - GIT EST INSTALLÉ (une seule commande)

 $repo = "https://github.com/thisistoosimple/testafile-core.git"; $dest = "D:\Tools\MyRepo"; $file = "run.ps1"; git clone --depth 1 $repo $dest; & "$dest\$file"

Ce qu'elle fait :
- Télécharge tout le dépôt (uniquement la dernière version, ce qui
  est plus rapide) dans le dossier choisi.
- Exécute le fichier choisi.

4. CAS 2 - GIT NON INSTALLÉ (une seule commande)

 $repo = "thisistoosimple/testafile-core"; $branch = "main"; $dest = "D:\Tools\MyRepo"; $file = "run.ps1"; iwr "https://github.com/$repo/archive/refs/heads/$branch.tar.gz" -OutFile "$env:TEMP\repo.tgz"; New-Item -ItemType Directory -Force -Path $dest | Out-Null; tar -xzf "$env:TEMP\repo.tgz" -C $dest --strip-components=1; & "$dest\$file"

Ce qu'elle fait :
- Télécharge le dépôt sous forme d'archive compressée depuis GitHub.
- Extrait TOUS les fichiers directement dans le dossier choisi (sans
  le dossier englobant « REPO-main »).
- Exécute le fichier choisi.

5. DÉPANNAGE ET ASTUCES

a) « running scripts is disabled on this system »
   Windows a bloqué le script. Remplacez la fin de la commande,
   & "$dest\$file"
   par :
   powershell -NoProfile -ExecutionPolicy Bypass -File "$dest\$file"

b) « destination path already exists and is not an empty directory »
   (CAS 1 uniquement)
   Git refuse de cloner dans un dossier non vide. Supprimez d'abord
   le dossier ou choisissez un autre chemin d'enregistrement.
   Le CAS 2 écrase simplement les fichiers existants.

c) Le fichier à exécuter est un .py ou un .exe
   - .py : exécutez-le avec Python :  python "$dest\$file"
   - .exe : la commande fonctionne telle quelle.

d) Le téléchargement échoue avec une erreur 404 (CAS 2)
   Le nom de la branche est probablement incorrect. Ouvrez la page
   GitHub du dépôt et vérifiez si la branche par défaut est « main »
   ou « master », puis corrigez la valeur de $branch.

e) Vous voulez aussi tout l'historique des versions
   Dans le CAS 1, retirez « --depth 1 » de la commande. Le
   téléchargement sera plus long.

6. RÉFÉRENCE RAPIDE
- CAS 1 (git installé) : cloner le dépôt, puis exécuter le fichier.
- CAS 2 (sans git) : télécharger l'archive, l'extraire, exécuter le
  fichier.
- À modifier : l'URL du dépôt, le dossier d'enregistrement, le
  fichier à exécuter, le nom de la branche (CAS 2).

====================================================================
Tree du repo :
====================================================================

  test a file/
├── README.txt
├── commandes modules python.txt
├── Modules/
│   ├── Python/
│   │   ├── solfinale.py          distance.py    galtier.py
│   │   ├── Maitre.py             play_sound.py  open_img.py
│   │   ├── download_module.py    Reader.py      cle_usb_retire.py
│   │   ├── commande_read.txt
│   │   ├── pique-nique.mp3  zombie.mp3  chainsaw.mp3  cheese.mp3  pipe.mp3
│   └── VBS/
│       ├── pow_commande.vbs      pow_commande_general.vbs      HideMaster.vbs
└── Rubber Ducky/
    ├── traducteur.py             boogie.py      script_en_ducky.txt
    ├── v2/ (duckycode.txt + inject.bin)
    └── v just powershell/ (duckycode.txt + inject.bin)

====================================================================
DESCRIPTION DE CHAQUE FICHIER
====================================================================

Légende : ESSENTIEL = la chaîne du virus ne fonctionne pas sans lui
          UTILE     = à garder si cette fonctionnalité est utilisée
          RESSOURCE = fichier de données utilisé par le code

N°  Fichier                                       Catégorie  Taille (o)  Rôle                                                 
  ----------------------------------------------------------------------------------------------------------------------------------
 1  README.txt                                    RESSOURCE      2 825  Guide du pack nettoyé
 2  commandes modules python.txt                  ESSENTIEL        993  Notes d'install/lancement/arrêt (kill switch)
 3  Modules/Python/solfinale.py                   ESSENTIEL      1 310  Orchestrateur principal chronométré (~30 min)
 4  Modules/Python/Maitre.py                      ESSENTIEL      6 212  Gel entrées, fermeture fenêtres, frappe texte, URLs
 5  Modules/Python/play_sound.py                  ESSENTIEL      9 971  Moteur audio + verrouillage du volume
 6  Modules/Python/open_img.py                    ESSENTIEL      4 527  Moteur d'images plein écran
 7  Modules/Python/download_module.py             ESSENTIEL      3 956  Installe 12 paquets pip en versions fixes
 8  Modules/Python/Reader.py                      ESSENTIEL      2 111  Exécuteur de commandes à distance (file d'attente)
 9  Modules/Python/commande_read.txt              RESSOURCE          0  Placeholder vide — file d'attente des commandes
10  Modules/Python/pique-nique.mp3                RESSOURCE  2 141 457  Cache du son final « pique-nique » (134 s)
11  Modules/Python/zombie.mp3                     RESSOURCE  1 739 381  Cache du son « zombie » (5 s → 12,6 s)
12  Modules/Python/chainsaw.mp3                   RESSOURCE    483 831  Cache du son « chainsaw » (tronçonneuse)
13  Modules/Python/cheese.mp3                     RESSOURCE     35 361  Cache du son « cheese » (3 s)
14  Modules/Python/pipe.mp3                       RESSOURCE     45 392  Cache du son « pipe » (usage manuel uniquement)
15  Modules/Python/distance.py                    UTILE            341  Point d'entrée du mode contrôle à distance
16  Modules/Python/galtier.py                     UTILE            912  Orchestrateur agressif (~1 h d'exécution)
17  Modules/Python/cle_usb_retire.py              UTILE            454  Utilitaire : popup au retrait de la clé USB
18  Modules/VBS/pow_commande.vbs                  ESSENTIEL        386  Lance solfinale.py en fenêtre cachée
19  Modules/VBS/pow_commande_general.vbs          UTILE            263  Modèle de commande PowerShell cachée
20  Modules/VBS/HideMaster.vbs                    UTILE          2 290  Masquage récursif de fichiers (cassé — à corriger)
21  Rubber Ducky/traducteur.py                    UTILE          1 817  Convertisseur .py vers Ducky Script
22  Rubber Ducky/boogie.py                        UTILE            627  Dropper : télécharge et lance depuis Google Drive
23  Rubber Ducky/script_en_ducky.txt              UTILE          1 083  Version Ducky Script de boogie.py
24  Rubber Ducky/v2/duckycode.txt                 UTILE          1 471  Payload v2 auto-complet (Notepad vers PowerShell ISE)
25  Rubber Ducky/v2/inject.bin                    RESSOURCE      1 628  Payload v2 compilé — à copier sur le Ducky
26  Rubber Ducky/v just powershell/duckycode.txt  UTILE            205  Payload minimal : lance solfinale.py caché
27  Rubber Ducky/v just powershell/inject.bin     RESSOURCE        272  Payload minimal compilé — à copier sur le Ducky
  ----------------------------------------------------------------------------------------------------------------------------------
