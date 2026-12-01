# BASE DE CONNAISSANCES BADMINTON : technique, tactique, physique, mental, analyse de match

> Version 1.0 : 30/11/2026
> Destinée à être lue par les skills `badminton-coach` et `badminton-analyste` (recherche par Grep puis lecture ciblée par Read).
> Langue : français. Discipline principale : **simple** (double et mixte traités en section dédiée).

---

## 0. MODE D'EMPLOI (pour Claude et pour le joueur)

### 0.1 Comment utiliser ce fichier
- Ne pas lire le fichier en entier. Chercher d'abord un mot-clé avec Grep (ex. `DEGAGEMENT`, `FAUTE-DIRECTE`, `RAMEUR`, `FRUSTRATION`), puis lire la section autour du résultat.
- Chaque fiche a un **identifiant stable** entre crochets, de la forme `[CATEGORIE-SUJET]`, et une ligne **Mots-clés**. Rechercher l'identifiant exact pour retrouver une fiche, ou un mot-clé pour ratisser large.
- Préfixes d'identifiants :
  - `REGLE-` règles et fondamentaux
  - `ZONE-` découpage du terrain
  - `TECH-` technique (prise, appuis, frappes, services)
  - `TACT-` tactique
  - `PHYS-` préparation physique et santé
  - `MENT-` préparation mentale
  - `ANAL-` méthode d'analyse de match
  - `EXO-` exercices et situations de jeu
  - `PROFIL-` profil du joueur suivi
  - `NIV-` repères de niveau
  - `GLOS-` glossaire

### 0.2 Règles de fiabilité
- Les contenus techniques, tactiques, physiques et mentaux sont des **connaissances générales de référence** (pratique de l'entraînement, littérature d'entraînement), pas des citations de sources précises.
- Les passages marqués **[À VÉRIFIER]** dépendent d'un règlement ou d'un contexte qui peut évoluer : vérifier auprès de la FFBaD (ffbad.org) ou de la BWF (bwfbadminton.com).
- Les valeurs chiffrées (pourcentages, durées, seuils) sont des **repères indicatifs**, jamais des normes.
- Pour toute douleur ou problème de santé : orienter vers un avis professionnel (médecin du sport, kinésithérapeute), ne pas diagnostiquer.
- Séparer toujours dans une réponse : ce qui vient de cette base, ce qui vient d'Internet, ce qui est déduction personnelle.

### 0.3 Conventions de notation utilisées dans toute la base
- **Point de vue** : toujours celui du joueur qui frappe, face au filet. « Gauche / droite » = gauche / droite du joueur frappant, face au filet. Pour un droitier, la droite est le côté coup droit, la gauche le côté revers (sur le terrain, le revers couvre aussi le haut du corps côté gauche).
- **Lignes de profondeur** : A = avant (zone filet), M = milieu, F = fond.
- **Colonnes** : G = gauche, C = centre, D = droite.
- Une zone se note par la combinaison : `FG`, `FC`, `FD`, `MG`, `MC`, `MD`, `AG`, `AC`, `AD` (voir `[ZONE-GRILLE-9]`).
- **Droitier supposé** par défaut dans les descriptions de gestuelle. Inverser pour un gaucher.
- **Niveaux d'état de l'échange** : ATTAQUE, NEUTRE, DEFENSE (voir `[TACT-ETATS-ECHANGE]`).
- **Types de résultat d'un point** : voir `[ANAL-TAXONOMIE-POINTS]`.

---

## 1. FONDAMENTAUX

### [REGLE-TERRAIN] Le terrain
**Mots-clés :** terrain, dimensions, filet, ligne de service, couloirs, simple, double
- Longueur : 13,40 m. Largeur : 5,18 m en simple, 6,10 m en double.
- En **simple** : on joue sur toute la longueur (jusqu'à la ligne de fond), mais dans la largeur réduite (lignes latérales intérieures).
- En **double** : on joue sur la largeur totale, mais le service long est limité par la ligne de service long du double (0,76 m en avant de la ligne de fond).
- Ligne de service court : 1,98 m du filet. Hauteur du filet : 1,55 m aux poteaux, 1,524 m au centre.
- Diagonale du terrain : environ 14,72 m. Les trajectoires en croisé sont plus longues que celles en long de ligne. Cela donne plus de temps à l'adversaire mais plus de marge de sécurité pour toi.

### [REGLE-SCORE] Comptage des points et format de match
**Mots-clés :** score, 21 points, 15 points, 3x15, manche, set, intervalle, service, rally point
- Marquage au **rally point** : chaque échange rapporte un point, que l'on ait servi ou non.
- Système **3×21** (en vigueur jusqu'à début 2027) : manche à 21 points, 2 points d'écart nécessaires, plafonnée à 30 (à 29-29, le point suivant gagne). Match au meilleur des 3 manches. Intervalle à 11 points (60 s) et entre les manches (120 s).
- Système **3×15** : la BWF a confirmé en avril 2026 que le 3×15 devient le système standard à partir du 4 janvier 2027, le 3×21 restant une option alternative. Manche à 15 points, 2 points d'écart à partir de 14 partout, plafond à 21 (à 20-20, le point suivant gagne). **[À VÉRIFIER]** : date et modalités d'application en France (FFBaD, compétitions régionales et départementales, interclubs), durées d'intervalles et changements de côté dans le 3×15.
- Conséquence pour l'analyse : en 3×15, une série de 3 à 4 points d'écart pèse plus lourd, la phase de début de manche est plus décisive, et les erreurs directes coûtent proportionnellement plus cher. Adapter les repères de « début, milieu, fin de manche » (voir `[TACT-GESTION-SCORE]`).
- Le gagnant d'une manche sert en premier à la suivante.
- Le serveur sert depuis la **zone de droite quand son score est pair**, depuis la **zone de gauche quand son score est impair** (simple et double).

### [REGLE-SERVICE] Règles du service
**Mots-clés :** service, faute de service, hauteur 1,15 m, volant, raquette, pieds
- Au moment de la frappe, **le volant entier doit être sous 1,15 m** du sol (règle de hauteur fixe).
- La tête de raquette doit être orientée vers le bas, le volant doit être frappé sur la base (liège), le mouvement de la raquette doit être continu vers l'avant.
- Les deux pieds doivent rester en contact avec le sol, immobiles, jusqu'à la frappe. Le serveur ne doit pas marcher sur les lignes.
- Le service doit aller dans la zone **diagonale** adverse. En simple, la zone de service est longue et étroite : de la ligne de service court à la ligne de fond (simple), côté intérieur des lignes latérales du simple.
- Retarder indûment le service est une faute.

### [REGLE-FAUTES] Principales fautes en cours d'échange
**Mots-clés :** faute, filet, double touche, volant hors, touche de ligne, let
- Le volant tombe hors des lignes, passe sous ou à travers le filet, touche le plafond ou un obstacle.
- Toucher le filet avec la raquette ou le corps, passer la raquette de l'autre côté du filet (sauf dans l'élan naturel après avoir frappé de son côté).
- Frapper le volant deux fois de suite (le même joueur), ou « porter » le volant sur la raquette (geste non franc).
- Gêner l'adversaire ou retarder volontairement l'échange.
- Un volant qui touche la ligne est **bon**.
- **Let** : l'échange est rejoué (exemples : faute de service simultanée, volant coincé dans le filet, interruption indépendante des joueurs).

### [REGLE-FORMAT-COMPETITION] Formats de compétition (France)
**Mots-clés :** tournoi, interclubs, tableau, poule, simple homme, simple dame, double, mixte
- Disciplines : SH, SD (simples), DH, DD (doubles), DX (mixte).
- Compétitions : tournois en poules et tableaux, championnats par équipes (interclubs), compétitions jeunes et vétérans.
- Classement fédéral : voir `[NIV-CLASSEMENTS-FFBAD]`.

---

## 2. DÉCOUPAGE DU TERRAIN ET GLOSSAIRE DE TERMES

### [ZONE-GRILLE-9] Grille de 9 zones (notation utilisée dans les analyses)
**Mots-clés :** zone, grille, FG, FC, FD, MG, MC, MD, AG, AC, AD, fond, milieu, avant, placement
```
          filet adverse
  AG     AC     AD      <- zone avant (filet)
  MG     MC     MD      <- zone milieu
  FG     FC     FD      <- zone fond
          ligne de fond
```
- Les lettres désignent la zone **du terrain adverse visée** (ou du terrain propre quand on décrit un retour). Toujours préciser « côté adverse » ou « côté propre » dans une analyse.
- En simple, le terrain utile fait 5,18 m de large : une colonne mesure environ 1,7 m.
- Vocabulaire de trajectoires : **long de ligne** (le long de la ligne latérale, même côté), **croisé** (en diagonale), **au centre / sur le corps**.

### [ZONE-FONCTIONS] Fonction tactique de chaque zone
**Mots-clés :** fond de court, filet, milieu, corps, revers, angle
- **FG / FD (coins du fond)** : zones d'étirement maximal. Un volant profond dans un coin met l'adversaire en recul, souvent en retard, et sort du jeu d'attaque rapide.
- **AG / AD (coins du filet)** : zones d'étirement maximal vers l'avant. Un tombé précis oblige à se fendre, réduit la qualité du lift, ouvre le fond.
- **MC / corps** : zone de « confusion » pour l'adversaire (qui doit choisir coup droit ou revers). Utile pour un smash, une poussette, un drive.
- **FC / AC (centre)** : placement de sécurité. À privilégier quand tu es sous pression ou en recherche de consistance : marge latérale maximale.
- **Revers adverse** : côté généralement moins fort. Viser le revers du fond en dégagement ou en lift pousse à un coup défensif.

### [GLOS-FRANCAIS-ANGLAIS] Glossaire principal
**Mots-clés :** glossaire, vocabulaire, traduction, terminologie
| Français | Anglais | Définition courte |
|---|---|---|
| Dégagement (défensif / attaque) | Clear (defensive / attacking) | Frappe aérienne vers le fond adverse |
| Amorti | Drop shot | Frappe aérienne qui tombe devant le filet adverse |
| Smash | Smash | Frappe puissante descendante |
| Smash coupé | Slice smash / cut smash | Smash dont le tamis coupe le volant pour ralentir |
| Demi-smash | Half smash | Smash à 70-80 %, plus de contrôle |
| Smash piqué | Stick smash | Smash court, poignet, sans grand armé |
| Tombé de filet | Net shot / tumble | Volant joué en douceur sous la bande |
| Tombé croisé | Cross net | Tombé joué en diagonale |
| Brush / spin | Spinning net / brush | Tombé avec rotation du volant |
| Poussette | Push | Frappe plate courte vers le milieu ou le fond adverse |
| Kill / rush | Net kill / rush | Frappe descendante rapide au filet |
| Lift | Lift / lob | Frappe montante défensive vers le fond |
| Drive | Drive | Frappe à plat, trajectoire tendue, à hauteur d'épaule ou plus bas |
| Blocage | Block | Retour court d'un smash (sans accompagnement) |
| Contre | Counter / return of smash | Retour offensif d'une attaque adverse |
| Contre-amorti | Counter drop | Amorti joué en réponse à un amorti ou une attaque |
| Service court / long / flick | Short / high / flick serve | Services (voir TECH-SERVICES) |
| Contournement | Round-the-head | Coup droit joué du côté revers au-dessus de la tête |
| Reprise d'appuis | Recovery / return step | Retour vers le centre après la frappe |
| Pas chassé | Side step / chassé | Appuis latéraux sans croisement |
| Fente | Lunge | Grand pas d'engagement avec flexion |
| Saut d'appel | Split step / jump | Petit saut d'attente avant la réaction |
| Faute directe (FD) | Unforced error | Erreur sans pression de l'adversaire |
| Faute provoquée (FP) | Forced error | Erreur causée par la qualité du coup adverse |
| Coup gagnant | Winner | Point gagné sans que l'adversaire touche |
| Initiative | Initiative | Capacité à dicter l'échange |
| Tempo | Tempo | Rythme de l'échange (temps entre les frappes) |
| Profil aérien | (non standard) | Joueur à l'aise en jeu haut / attaque aérienne |
| Profil rameur | (non standard) | Joueur à l'aise en jeu bas, contre, drive, jeu de vitesse |

> Remarque : « aérien » et « rameur » sont des profils moteurs de travail. Définition de travail utilisée ici : l'**aérien** préfère frapper haut (dégagement, smash, amorti) et construit à partir du fond ; le **rameur** préfère frapper bas et à plat (drive, contre, blocage, défense active), joue la vitesse et les trajectoires tendues. **[À VÉRIFIER]** avec la source de classification du joueur (formation fédérale ou coach) et ajuster si besoin.

---

## 3. TECHNIQUE

### 3.1 Fondamentaux techniques

#### [TECH-PRISE-RAQUETTE] Prises de raquette
**Mots-clés :** prise, grip, universelle, coup droit, revers, doigts, poignet, changement de prise
- **Prise universelle (« poignée de main »)** : base de toutes les frappes. Raquette tenue comme on serre la main de quelqu'un, tranche du tamis perpendiculaire au sol. Pouce et index forment un V sur la face large du manche.
- **Prise coup droit** : proche de l'universelle, la paume reste souple, les doigts (surtout majeur, annulaire, auriculaire) serrent à l'accélération.
- **Prise revers** : rotation de la raquette vers l'avant (quart de tour), le **pouce se pose à plat** sur la face large du manche et pousse. Utilisée en revers de fond, revers de filet, défense revers.
- **Prise de filet (« en pince »)** : doigts plus haut sur le manche, très souple, pour de la précision et de la vitesse de poignet.
- **Prise de smash (« en marteau »)** : légèrement tournée pour favoriser la pronation et la puissance.
- **Principe de relâchement** : serrer **uniquement au moment de l'impact**. Une prise crispée en permanence ralentit l'accélération, bloque la pronation, fatigue l'avant-bras, augmente le risque de tendinopathie.
- Erreurs fréquentes : prise « poêle à frire » (paume à plat, peu de rotation), prise trop serrée, changement de prise trop tardif (le plus courant en défense).
- Indicateurs d'analyse : volants de revers joués en « poussée » sans prise revers ; défense bloquée parce que la prise n'a pas pu changer à temps.

#### [TECH-POSITION-ATTENTE] Position d'attente et saut d'appel (split step)
**Mots-clés :** position d'attente, split step, saut d'appel, centre, équilibre, réactivité
- **Position d'attente** : pieds un peu plus larges que les épaules, genoux fléchis, poids sur l'avant des pieds, buste légèrement penché, raquette devant et à hauteur de poitrine, tête haute, regard sur le volant et l'adversaire.
- **Split step** : petit saut (quelques centimètres) **chronométré pour atterrir au moment où l'adversaire frappe**. L'atterrissage charge les muscles et permet de partir plus vite dans la bonne direction.
- Erreurs : split step trop tôt (on est déjà en l'air quand le volant part), trop tard, trop haut (perte de temps), ou absence (appuis lents).
- Placement par défaut en simple : légèrement en avant du centre du terrain (la « base »), un peu plus proche de la ligne de service court que de la ligne de fond.

#### [TECH-BASE-CENTRE] Le centre du terrain (« base »)
**Mots-clés :** base, centre, retour, position de départ
- Le point de retour dépend de la **position de l'adversaire** et du **type de frappe**. Après un coup du fond, on revient plus vers l'avant du centre ; après un tombé, plus vers l'arrière.
- Éviter de revenir toujours exactement au même point (prévisible) : adapter légèrement vers le côté où l'adversaire va probablement jouer.
- Ce n'est pas un point fixe mais une **zone** : environ un rayon de 1 m autour de l'intersection de la ligne médiane et de la ligne de service court prolongée.

### 3.2 Déplacements et appuis

#### [TECH-APPUIS-PRINCIPES] Principes des déplacements
**Mots-clés :** déplacements, appuis, footwork, vitesse, équilibre, économie de pas
- **Arriver tôt, frapper en équilibre, repartir immédiatement.** L'objectif n'est pas de courir le plus vite mais d'arriver avec du temps pour frapper de façon relâchée.
- Un déplacement se décompose en : (1) split step, (2) première impulsion (direction), (3) pas de course (chassés, croisés), (4) pas d'ajustement, (5) appui de frappe, (6) reprise d'appuis.
- Privilégier les **chassés** pour les petites distances latérales (équilibre, regard sur le jeu), les **pas croisés** pour les distances plus grandes.
- Après la frappe, **le retour commence avant que la raquette ait fini son geste** (impulsion du pied d'appui).
- Erreurs fréquentes : démarrer en retard, pas d'ajustement final (on frappe en tirant le bras), fente non stabilisée, se redresser trop haut en fin de fente, regarder le volant seulement (sans lire l'adversaire).

#### [TECH-APPUIS-FOND] Déplacements vers le fond du terrain
**Mots-clés :** déplacement arrière, fond de court, pas chassé arrière, pas croisé, ciseaux, saut arrière, pied d'appui
- **Vers l'arrière coup droit** : quart de tour (épaule droite en arrière), pas chassés ou croisés jusqu'à se placer **derrière le volant**, la hanche et l'épaule gauche orientées vers le filet à l'armé.
- **Armé et appui** : pour un droitier, pied gauche devant, pied droit derrière à l'armé ; transfert du poids de l'arrière vers l'avant à la frappe.
- **Saut (jump)** : utilisé pour le smash, le dégagement attaque ou l'amorti en saut. Le saut ajoute de la hauteur de frappe et de la vitesse. Réception sur le pied opposé (réception en ciseaux : les pieds s'échangent en l'air pour amortir et repartir vite).
- **Reprise d'appuis après un coup du fond** : retour par 2 à 3 appuis. Deux familles :
  - **Reprise en ciseaux (sautillé)** : échange des pieds en l'air à la frappe, réception avec appui du pied gauche qui relance immédiatement. Rapide, dynamique, réservée aux joueurs à l'aise.
  - **Reprise d'appuis décalée** : le pied d'appel et le pied de réception sont décalés dans le temps, avec un pas de réception avant le pas de relance (le joueur « glisse » sur l'appui avant de repartir). Plus de contrôle et d'équilibre, moindre risque de perte d'équilibre, plus lent si mal maîtrisé.
- Critères de réussite de la reprise décalée : réception stable (pas de recul du buste), pas de relance orienté vers le centre, premier appui de retour **dans la direction du centre**, regard revenu sur l'adversaire avant le deuxième appui.
- Erreurs : réception à plat (pas de relance), buste qui part en arrière, pas de recul (qui éloigne du centre), retour par des petits pas sans impulsion.
- Indicateurs d'analyse : temps de retour au centre après un amorti ou un smash ; nombre d'appuis ; volant adverse qui retombe dans la zone laissée libre.

#### [TECH-APPUIS-FILET] Déplacements vers l'avant du terrain
**Mots-clés :** fente, filet, déplacement avant, avant du terrain, lunge, retour de fente
- Trajet : 2 à 3 pas (chassé puis pas croisé si nécessaire), le dernier pas est une **fente** : pied du côté de la raquette en avant, genou au-dessus du pied (ne dépasse pas l'orteil), buste droit, bras armé tendu devant.
- La fente se fait **en arrière de la bande** pour pouvoir frapper le volant haut, devant soi.
- **Retour de fente** : pousse du pied avant, 2 pas de retour vers le centre. Une fente non stabilisée ralentit le retour de 1 à 2 pas.
- Erreurs : fente trop courte (frappe en dessous du filet), buste penché en avant, talon qui touche le sol en premier avec rotation du genou, pas de retour actif.

#### [TECH-APPUIS-LATERAL] Déplacements latéraux et défense
**Mots-clés :** défense, latéral, fente latérale, pas chassé, smash adverse, centre de gravité bas
- **Défense** : appuis larges, centre de gravité bas, raquette devant, avant-bras horizontal. Attendre le smash en position basse permet de partir des deux côtés.
- **Fente latérale** : pas croisé court, appui large, genou au-dessus du pied, relance par poussée du pied extérieur. Utilisée pour défendre un smash large.
- **Défense sur le corps** : un pas de recul de côté du bras armé et un repli du coude pour jouer en revers ou en coup droit selon le volant.

### 3.3 Frappes aériennes (fond de court)

> Format de chaque fiche : **Objectif**, **Gestuelle**, **Déplacement et appuis**, **Trajectoire et zones visées**, **Réponses probables**, **Erreurs fréquentes**, **Correctifs**, **Indicateurs d'analyse**.

#### [TECH-ARME] L'armé et le geste de frappe aérien (base commune)
**Mots-clés :** armé, geste, coude haut, pronation, rotation, chaîne cinétique, fouetter, relâchement
- **Chaîne cinétique** : appuis (sol) → hanches → tronc → épaule → coude → avant-bras (pronation) → poignet → doigts → raquette. L'énergie se transmet du bas vers le haut ; chaque segment accélère **après** le précédent.
- **Armé** : épaule orientée vers le filet, coude haut (au niveau ou au-dessus de l'épaule), raquette derrière la tête (position « grattage du dos »), bras gauche levé vers le volant pour l'équilibre.
- **Accélération** : rotation du tronc, extension du coude vers le haut et l'avant, **pronation de l'avant-bras** (rotation interne), flexion du poignet, serrage des doigts à l'impact.
- **Point d'impact** : bras presque tendu, **haut et légèrement devant l'épaule**, jamais derrière la tête.
- **Relâchement** : la raquette « fouette » plus qu'elle ne « pousse ». Les muscles de l'avant-bras restent détendus jusqu'au moment de l'accélération finale. Le serrage trop précoce fait perdre de la vitesse de tête de raquette.
- **Accompagnement** : le bras finit son geste vers le côté opposé (bas du corps), sans freiner.
- **Armé plus rapide** : commencer l'armé **pendant** le déplacement (dès la décision de jouer en haut), pas à l'arrivée. L'armé se fait en 2 temps : (1) montée du coude et rotation du buste, (2) « descente » de la raquette derrière la tête (loading), puis accélération.
- **Armé plus fort** : plus d'amplitude de rotation du tronc, meilleur transfert du poids du pied arrière vers l'avant, extension complète du bras à l'impact.
- Erreurs : coude bas (frappe « de côté »), crispation de la main dès l'armé, absence de rotation du buste (tout au bras), impact trop bas ou trop tardif.
- Indicateurs d'analyse : volants frappés derrière la tête, bras qui se plient, dégagement mou (mauvaise accélération), fatigue d'avant-bras.

#### [TECH-FRAPPE-DEGAGEMENT-DEF] Dégagement défensif
**Mots-clés :** dégagement, clear, défensif, haut, profond, fond de court, temps, replacement
- **Objectif** : gagner du temps pour se replacer, repousser l'adversaire au fond, sortir d'une situation difficile.
- **Gestuelle** : armé complet, impact haut et légèrement devant, trajectoire **haute et profonde** (le volant doit retomber presque verticalement près de la ligne de fond).
- **Appuis** : arriver tôt derrière le volant, pied gauche devant à la frappe, poids transféré vers l'avant, reprise d'appuis vers le centre.
- **Zones visées** : FG ou FD adverse, ou FC en cas de pression (marge latérale).
- **Réponses probables** : dégagement en retour, amorti (si le volant est court), smash (si le volant est trop court ou trop haut).
- **Erreurs** : volant trop court (sans hauteur), qui permet une attaque ; dégagement qui sort (trop long, forcé) ; coup mou (pas d'armé) ; position sous le volant.
- **Correctifs** : viser la **profondeur utile** (un à deux mètres avant la ligne de fond) plutôt que la ligne ; armé complet même sous pression ; frapper plus haut ; fléchir légèrement les jambes à la réception.
- **Indicateurs d'analyse** : % de dégagements défensifs qui retombent courts ; dégagements sortis en fond ; nombre de dégagements qui précèdent une attaque adverse.

#### [TECH-FRAPPE-DEGAGEMENT-ATT] Dégagement attaque (ou dégagement tendu)
**Mots-clés :** dégagement attaque, dégagement tendu, trajectoire plate, rapide, mettre en retard
- **Objectif** : passer au-dessus de l'adversaire en une trajectoire **tendue et rapide**, le mettre en retard, l'empêcher d'attaquer.
- **Gestuelle** : même armé que le dégagement défensif, impact un peu plus **avancé**, angle de raquette plus fermé, accélération plus violente.
- **Appuis** : même placement, retour plus vif car l'adversaire dispose de moins de temps.
- **Zones visées** : FG ou FD adverse, souvent du côté du revers.
- **Réponses probables** : dégagement faible de l'adversaire, lift défensif, contournement s'il est à l'aise.
- **Erreurs** : trajectoire trop basse (adversaire intercepte et attaque), trajectoire trop haute (perd son intérêt), mauvaise profondeur (sort).
- **Correctifs** : la hauteur doit être « juste au-dessus de la raquette levée » de l'adversaire ; choisir le moment (adversaire déséquilibré ou orienté vers le filet).
- **Indicateurs d'analyse** : % de dégagements attaque interceptés ; fautes de sortie ; efficacité (retour faible obtenu).

#### [TECH-FRAPPE-SMASH] Smash (plein, 75-80 %)
**Mots-clés :** smash, attaque, puissance, plongeant, finir, saut, contre, rameur
- **Objectif** : frapper vers le bas pour gagner le point directement ou **forcer un retour faible** (lift, blocage).
- **Gestuelle** : armé complet, impact **haut, devant, bras tendu**, tronc en rotation, pronation puissante, flexion du poignet à la fin. Le tamis est fermé vers le bas.
- **Variantes de puissance** : smash 100 % (volant très favorable seulement), **75-80 %** (placement et consistance), demi-smash (placement, pour un volant moins haut).
- **Appuis** : en appui (pied gauche devant) ou en saut (jump smash). Après la frappe : **avancer d'un ou deux pas** pour couvrir le contre.
- **Zones visées** : le corps adverse, le revers, les angles (long de ligne, croisé), la ligne médiane. En simple, le smash en long de ligne est plus court (et plus risqué que le croisé).
- **Réponses probables** : lift défensif, blocage, contre à plat (profils rameur), contre croisé.
- **Erreurs** : smash dans le filet (volant trop bas ou geste en retard), smash dehors (trajectoire trop plate ou pas de rotation), smash puissant sans placement, smash en retard sur volant derrière, pas de couverture du contre.
- **Correctifs** : décider à l'avance du placement ; frapper **plus haut** ; relâcher pour accélérer ; varier puissance et zone pour empêcher l'adversaire de se caler.
- **Contre un profil rameur** : voir `[TACT-CONTRE-RAMEUR]`.
- **Indicateurs d'analyse** : % de smashs contrés ; nombre de smashs avant le point ; smashs « dans le filet » et « dehors » ; situations de smash précipité (volant en dessous de l'épaule).

#### [TECH-FRAPPE-SMASH-COUPE] Smash coupé (slice) et smash piqué
**Mots-clés :** smash coupé, slice, ralentir, piqué, stick, tromper, plongeant
- **Objectif** : un smash plus lent mais plus plongeant, qui tombe plus vite devant l'adversaire et qui gêne le contre.
- **Gestuelle** : même armé que le smash, impact **légèrement décalé** (la raquette « coupe » le volant sur le côté), vitesse réduite.
- **Smash piqué (stick)** : armé réduit, action du poignet, trajectoire tendue et courte, utile en réponse à un lift court ou un volant haut devant.
- **Réponses probables** : lift, blocage, moindre capacité de contre à plat.
- **Erreurs** : coupé trop court (dans le filet), pas assez d'accélération du poignet, armé trop différent du smash (lisible).

#### [TECH-FRAPPE-AMORTI] Amorti (droit, croisé, slicé)
**Mots-clés :** amorti, drop, doigts, poignet, tomber, filet, faute directe, marge
- **Objectif** : faire tomber le volant devant le filet adverse après un armé identique au dégagement, pour tirer l'adversaire vers l'avant et ouvrir le fond.
- **Gestuelle** : **même armé que le dégagement** (indispensable pour ne pas être lisible), impact haut, **freinage à l'impact** : le poignet et les doigts ralentissent, le volant « tombe » en prenant peu de vitesse.
- **Types** :
  - **Amorti lent** (plus haut, très court) : demande plus de contrôle de l'impact, volant moins attaquable.
  - **Amorti rapide** (plus tendu) : traverse plus vite, plus facile à contrer si lisible.
  - **Amorti croisé** : diagonale, plus long, offre plus de marge sur le filet.
  - **Amorti slicé** : tamis « coupe » le volant, trajectoire plus plongeante.
- **Appuis** : retour au centre immédiat (anticiper le tombé de filet ou le lift).
- **Zones visées** : AG ou AD adverse, de préférence **30 à 50 cm en arrière de la bande** et à 30 à 50 cm de la ligne latérale (marge d'erreur).
- **Réponses probables** : tombé, contre-amorti, lift. Un amorti trop haut est attaqué (kill).
- **Erreurs** : dans le filet (volant frappé trop bas, impact trop tôt ou trop tard, décélération excessive), amorti trop haut (kill), geste différent du dégagement (lisible).
- **Correctifs** : monter l'impact ; viser la marge ; armer identique ; amorti croisé pour sécuriser ; toujours viser le **milieu de la zone avant**.
- **Indicateurs d'analyse** : amortis « dans le filet » ; amortis attaqués ; ratio amortis qui gagnent le point ou le volant faible.

#### [TECH-FRAPPE-CONTRE-AMORTI] Contre-amorti (réponse à une attaque)
**Mots-clés :** contre-amorti, contre, counter drop, anticipation, retard, lift, tomber, filet
- **Objectif** : répondre à un amorti ou à une attaque adverse par un amorti, pour inverser le rapport de force en faisant avancer l'adversaire.
- **Gestuelle** : poignet et doigts, pas de bras. Armé court, volant frappé haut et devant. Contre-amorti de revers : prise revers, pouce à plat.
- **Condition** : volant **devant et au-dessus** de la ligne d'épaule ; anticipation de l'amorti adverse.
- **Erreurs** : jouer en retard (le volant est déjà bas, le contre-amorti finit dans le filet) ; vouloir une précision maximale ; manque d'anticipation.
- **Correctifs** : monter dès que l'adversaire arme son amorti ; **si en retard, jouer un lift ou un tombé croisé plus haut** (le contre-amorti est un coup de situation favorable) ; marge de 30 cm.
- **Indicateurs d'analyse** : contre-amortis en faute directe ; volants joués sous la ceinture ; taux de réussite selon la prise d'avance (volant devant ou en retard).

#### [TECH-FRAPPE-REVERS-FOND] Revers de fond de court
**Mots-clés :** revers, fond, dos au filet, défensif, backhand clear, backhand drop, prise revers
- **Objectif** : jouer un volant du côté revers sans contourner. Défensif en général (haut et profond).
- **Gestuelle** : dos au filet, coude près du corps (puis levé), prise revers (pouce à plat), accélération par extension de l'avant-bras et du poignet.
- **Appuis** : pas croisé, pivot, dos tourné vers le filet à l'impact.
- **Variantes** : dégagement de revers (haut et profond), amorti de revers (rare), smash de revers (très avancé).
- **Réponses probables** : l'adversaire récupère l'initiative si le volant est court.
- **Erreurs** : prise coup droit (pas de puissance), recul trop tardif, buste qui se tord au dernier moment.
- **Règle d'or** : **contourner** quand c'est possible. Sinon, revers haut et profond. Éviter de jouer des coups « fins » en revers sous pression.

#### [TECH-FRAPPE-CONTOURNEMENT] Contournement (round-the-head)
**Mots-clés :** contournement, coup droit côté revers, tronc, aérien, around the head
- **Objectif** : jouer en coup droit un volant situé du côté revers, au-dessus de la tête.
- **Gestuelle** : buste incliné vers la gauche (pour un droitier), raquette passe au-dessus de la tête, impact haut.
- **Appuis** : 1 à 2 pas latéraux avec crochet arrière, déplacement avec le buste en avance.
- **Intérêt** : permet de transformer un côté faible (revers) en côté fort (coup droit) pour attaquer.
- **Risques** : déséquilibre (côté ouvert), mauvaise reprise d'appuis, difficile en défense de smash court.
- **Pour un profil aérien** : outil majeur, à entraîner dans toutes les variantes (dégagement, smash, amorti).

### 3.4 Frappes de milieu de court (défense et transition)

#### [TECH-FRAPPE-DRIVE] Drive
**Mots-clés :** drive, à plat, tendu, poignet, avant-bras, rapidité, rameur, transition
- **Objectif** : accélérer l'échange par une trajectoire tendue au-dessus du filet, déstabiliser l'adversaire, prendre le temps.
- **Gestuelle** : armé court, impact à hauteur d'épaule, **avant-bras et poignet** actifs, prise coup droit ou revers.
- **Appuis** : pas chassés rapides, position basse, retour au centre.
- **Réponses probables** : drive en retour, lift ou contre-lift.
- **Usage en simple** : surtout pour **casser le rythme**, sortir d'une défense, ou punir un volant moyen.
- **Contre un profil rameur** : à utiliser avec prudence (c'est son terrain).

#### [TECH-FRAPPE-BLOCAGE] Blocage (défense contre un smash)
**Mots-clés :** blocage, block, défense, smash adverse, filet, rebond
- **Objectif** : renvoyer un smash adverse en le ralentissant au maximum pour le faire tomber au filet.
- **Gestuelle** : raquette devant, poignet ferme, geste minimal, accompagnement court. Le tamis « absorbe » et dirige.
- **Appuis** : position basse, centre de gravité bas.
- **Zones visées** : AG / AD adverse (tombé). Si c'est trop haut, retour d'attaque.
- **Réponses probables** : tombé, lift de l'adversaire, ou nouveau smash si le blocage est haut.
- **Erreurs** : blocage trop haut, bras mou, absence de prise de revers.

#### [TECH-FRAPPE-LIFT-DEFENSIF] Lift défensif (défense contre un smash)
**Mots-clés :** lift, lob, défense, haut et profond, redonner l'initiative, smash adverse
- **Objectif** : renvoyer un smash haut et profond pour gagner du temps et se replacer.
- **Gestuelle** : geste long et montant du bras, accompagnement vers l'avant, prise coup droit ou revers.
- **Appuis** : fente latérale, relance immédiate.
- **Réponses probables** : nouvelle attaque (smash, dégagement attaque).
- **Erreurs** : lift court (attaqué), lift qui sort, geste trop mou.
- **Règle** : un lift **haut et profond** vaut mieux qu'un lift tendu mais attaquable.

#### [TECH-FRAPPE-CONTRE-ATTAQUE] Contre-attaque (contre à plat, contre croisé)
**Mots-clés :** contre, counter, contre croisé, contre à plat, rameur, retournement
- **Objectif** : retourner une attaque en diagonale ou à plat pour inverser l'initiative.
- **Gestuelle** : anticipation, raquette devant, poignet orienté vers la diagonale.
- **Condition** : lecture de la trajectoire du smash, placement du bras devant, prise rapide.
- **Zones visées** : croisé (diagonale), corps de l'adversaire.
- **Réponses probables** : lift, tombé de l'adversaire (qui est étiré).

### 3.5 Frappes d'avant de court (filet)

#### [TECH-FRAPPE-TOMBE] Tombé de filet (net shot, tumble)
**Mots-clés :** tombé, filet, net shot, hairpin, épingle, doigts, poignet, haut, bande
- **Objectif** : faire passer le volant juste au-dessus du filet, qui tombe près de la bande, pour forcer l'adversaire à lifter.
- **Gestuelle** : poignet souple, raquette devant, volant frappé **le plus haut possible**, devant la bande, geste court et doux (peu de mouvement du bras).
- **Appuis** : fente avant, genou au-dessus du pied, retour rapide.
- **Trajectoire** : en « épingle » (tombé en dessous de la bande) ou à plat (tombé au ras du filet).
- **Zones visées** : AG ou AD, en variant (droit et croisé).
- **Réponses probables** : tombé en retour, lift, ou poussette si ton tombé est haut.
- **Erreurs** : tombé trop haut (kill), dans le filet (impact trop bas, geste trop long), retour de fente trop lent.
- **Correctif** : impact plus haut, volant frappé devant la bande, **viser la hauteur** (volant qui passe juste au-dessus et qui tombe).

#### [TECH-FRAPPE-TOMBE-CROISE] Tombé croisé
**Mots-clés :** tombé croisé, cross net, diagonale, déséquilibrer, écart
- **Gestuelle** : poignet et doigts orientent le volant en diagonale, tamis légèrement ouvert.
- **Intérêt** : créer un étirement maximal, contraint l'adversaire à changer de direction.
- **Risque** : plus long, offre un volant plus haut, donc attaquable.

#### [TECH-FRAPPE-BRUSH-SPIN] Brush, spin et volant tourné
**Mots-clés :** brush, spin, rotation, volant tourné, filet, poignet, tromper
- **Gestuelle** : le tamis frotte la base du volant avec une action latérale du poignet, volant frappé près du haut du filet.
- **Effet** : le volant tourne sur lui-même, rendant le retour plus imprécis.
- **Réponses probables** : lift ou tombé du retour, souvent imprécis.

#### [TECH-FRAPPE-LIFT-FILET] Lift de filet (lob depuis le filet)
**Mots-clés :** lift, lob, filet, haut et profond, sortir de difficulté
- **Objectif** : renvoyer un volant du filet vers le fond adverse, haut et profond, pour se replacer.
- **Gestuelle** : geste long, montant, prise coup droit ou revers, volant très haut.
- **Appuis** : fente, relance, retour au centre.
- **Réponses probables** : smash, dégagement attaque.
- **Règle** : un lift **haut et profond** (près de la ligne de fond) laisse le temps de se replacer.

#### [TECH-FRAPPE-POUSSETTE] Poussette (push)
**Mots-clés :** poussette, push, plat, milieu, corps, prendre l'initiative
- **Objectif** : frapper un volant haut près du filet en trajectoire plate vers le milieu du terrain, le corps ou le fond.
- **Gestuelle** : geste court et plat, avant-bras et poignet, impact devant.
- **Réponses probables** : lift, contre au filet.

#### [TECH-FRAPPE-KILL] Kill (rush, frappe d'attaque au filet)
**Mots-clés :** kill, rush, filet, descendant, finir, point
- **Objectif** : finir un volant haut au filet.
- **Gestuelle** : geste court et descendant, au-dessus de la bande, raquette devant.
- **Appuis** : avancer rapidement, raquette prête.

### 3.6 Service et retour de service

#### [TECH-SERVICES] Services
**Mots-clés :** service, court, long, haut, flick, tendu, serveur, simple, double
- **Service court (revers ou coup droit)** : volant poussé juste au-dessus du filet, tombe près de la ligne de service court. Pousse du poignet, geste court. En simple, il est moins utilisé qu'en double mais reste un outil pour casser le rythme.
- **Service long (haut)** : geste ample, trajectoire haute, le volant retombe presque à la verticale près de la ligne de fond. **Service de référence en simple.**
- **Service tendu (flick)** : démarre comme un service court, avec une accélération soudaine du poignet, volant tendu au-dessus de l'adversaire.
- **Position du serveur (simple)** : près de la ligne médiane, proche de la ligne de service court (laisser la marge de recul).
- **Erreurs** : faute de hauteur (volant au-dessus de 1,15 m), service court trop haut (attaqué), service long trop court (smashé).
- **Indicateurs d'analyse** : % de services directs perdus (fautes), % de services qui subissent une attaque.

#### [TECH-RETOUR-SERVICE] Retour de service
**Mots-clés :** retour de service, réception, service long, service court, premier coup
- **Position (simple)** : près de la ligne médiane, en avant de la ligne de service court (à peu près à la ligne de service court ou légèrement derrière), poids sur l'avant des pieds.
- **Sur service long** : recul rapide, armé, dégagement attaque, amorti ou smash selon la hauteur.
- **Sur service court** : tombé, poussette, ou lift selon la position.
- **Principe** : le retour de service est l'occasion de **prendre l'initiative** immédiatement.
- **Erreurs** : prise de service en retard, recul tardif, volant joué sous la ceinture au lieu de monter.


---

## 4. TACTIQUE

### 4.1 Principes fondamentaux

#### [TACT-PRINCIPES] Principes généraux du jeu
**Mots-clés :** tactique, principes, initiative, temps, espace, rythme, tempo, trajectoire
- **Temps** : gagner du temps (dégagement haut, lift profond) ou en faire perdre à l'adversaire (dégagement tendu, drive, attaque rapide).
- **Espace** : agrandir le terrain (écarter l'adversaire à droite, à gauche, devant, derrière) pour ouvrir des angles.
- **Initiative** : celui qui frappe en haut et devant est en attaque ; celui qui frappe bas et derrière est en défense. Toute stratégie vise à gagner et à garder l'initiative, ou à la récupérer.
- **Rythme (tempo)** : alterner temps lents et rapides pour que l'adversaire ne se cale pas.
- **Variation** : changer la vitesse, la trajectoire, la zone, la hauteur. Un schéma répété devient prévisible.
- **Marge** : viser des zones larges (30 à 50 cm de la ligne) tant que l'adversaire n'est pas en difficulté. Réserver la précision maximale aux volants très favorables.
- **Économie** : chaque point est un coût physique et mental. Ne chercher le point gagnant que sur des volants favorables.
- **Simple vs double** : en simple, la **profondeur et la largeur** du terrain sont les armes principales ; en double, c'est la **hauteur** et la **vitesse**.

#### [TACT-ETATS-ECHANGE] États de l'échange : attaque, neutre, défense
**Mots-clés :** état, attaque, neutre, défense, bascule, transition, initiative
- **ATTAQUE** : le volant est frappé en haut et devant, l'adversaire est en retard ou en déséquilibre. Coups typiques : smash, amorti, dégagement attaque, kill, poussette. Objectif : finir ou obtenir un retour faible.
- **NEUTRE** : aucun joueur n'a l'avantage. Coups typiques : dégagement, tombé, lift haut, drive. Objectif : **construire** pour passer en attaque ou obliger l'adversaire à défendre.
- **DEFENSE** : le volant est bas, derrière ou tardif. Coups typiques : lift, blocage, défense. Objectif : **neutraliser** (revenir à NEUTRE) sans prendre de risque.
- **Bascule** : les échanges se gagnent par la capacité à faire passer l'adversaire de NEUTRE à DEFENSE. La faute directe provient souvent d'une tentative de sauter une étape (jouer ATTAQUE alors que la situation est NEUTRE ou DEFENSE).
- **Règle de décision** : avant chaque frappe, se demander : « Suis-je en ATTAQUE, NEUTRE ou DEFENSE ? » puis choisir le coup de la catégorie correspondante.
- Indicateurs d'analyse : nombre de fautes directes jouées en situation NEUTRE ou DEFENSE (tentatives d'attaque non justifiées).

#### [TACT-MARGE-RISQUE] Marge de sécurité et gestion du risque
**Mots-clés :** marge, risque, consistance, faute directe, 80 %, hiérarchie, zone cible
- **Hiérarchie de puissance** : majorité des frappes à 70-80 %, 100 % réservé aux volants favorables.
- **Zones de marge** : viser le milieu des demi-terrains, 30 à 50 cm au-dessus du filet, 1 à 2 m avant la ligne de fond.
- **Règle des 3 situations** : (1) volant très favorable → viser une zone précise ; (2) volant moyen → viser une zone large ; (3) volant défavorable → viser haut, profond et au centre.
- **Prix de la faute directe** : une faute directe offre le point, mais surtout casse la dynamique et pèse sur le mental. À niveau égal, le joueur qui fait moins de fautes directes gagne.
- **Principe de consistance** : le coup « le plus sûr qui reste utile » est préférable au coup « parfait mais fragile ».

### 4.2 Tactique en simple

#### [TACT-SIMPLE-BASES] Fondements du jeu en simple
**Mots-clés :** simple, profondeur, largeur, fond de court, centre, construction
- Le jeu de simple repose sur la **couverture d'un grand espace en solo** : les trajectoires profondes et larges fatiguent et déséquilibrent.
- Le **centre** est la position de départ ; chaque frappe de l'adversaire est lue pour ajuster.
- Les **diagonales** donnent plus de marge (plus longues) ; les **longs de ligne** donnent plus de vitesse (plus courts, moins de temps).
- Le simple alterne **phases de construction** (dégagements, amortis, tombés pour déplacer) et **phases de finition** (smash, kill, coups gagnants sur volant favorable).
- Un échange gagnant se construit en général en **2 à 4 frappes** avant l'attaque finale. Un échange trop tôt tranchant (attaque au premier volant) perd en consistance.

#### [TACT-SCHEMAS-SIMPLE] Schémas tactiques types en simple
**Mots-clés :** schéma, pattern, enchaînement, coin à coin, amorti-lift, dégagement-amorti, triangle
- **Fond-filet (« coin à coin »)** : alterner fond profond et tombé de filet pour faire courir l'adversaire sur toute la longueur. Variante : fond droit puis tombé gauche (diagonale).
- **Diagonale-long de ligne** : jouer en diagonale pour étirer, puis en long de ligne pour surprendre (volant plus rapide).
- **Dégagement-amorti** : un dégagement profond pour repousser, puis un amorti (même armé). Gain : l'adversaire recule puis doit avancer.
- **Amorti croisé puis lift de l'adversaire → smash** : le tombé force un lift, qu'on attaque.
- **Smash de construction** : smash coupé ou 75 % pour forcer un lift ou un blocage, puis amorti ou kill pour finir.
- **Triangle** : trois points du terrain adverse, par exemple FG → AD → FG, pour épuiser et créer une faille.
- **Jeu sur le corps** : smash ou poussette sur le corps, pour gêner la prise de raquette.
- **Changement de rythme** : une série de volants lents (dégagements hauts) puis un dégagement attaque ou un drive rapide.
- **Jeu de patience** : accepter 6 à 10 frappes si besoin, en gardant la qualité de placement, pour user l'adversaire et attendre un volant favorable.
- Indicateurs d'analyse : schémas qui rapportent des points (réutilisation) ; schémas qui échouent (changer).

#### [TACT-SERVICE-RETOUR] Tactique de service et de retour en simple
**Mots-clés :** service, retour, début d'échange, premier volant, tactique
- **Service** : service long haut pour repousser (référence), service court de temps en temps pour casser la prévisibilité. Varier la zone (diagonale vs centre).
- **Retour sur service long** : reculer vite, dégagement attaque ou amorti, smash si le volant est bas.
- **Retour sur service court** : tombé croisé, poussette au fond, ou lift haut si en retard.
- **Principe** : le début d'échange est le moment où l'initiative se prend. Une qualité de retour prépare le reste.
- **Erreur courante** : retour de service précipité (smash sans placement) ou lift court.

#### [TACT-GESTION-SCORE] Gestion du score, des phases de match et du 3e set
**Mots-clés :** score, début de manche, milieu de manche, fin de manche, intervalle, 3e manche, pression, break
- **Début de manche** : installer son jeu (qualité de placement, rythme) sans prendre de risques inutiles ; observer l'adversaire.
- **Milieu de manche** : appliquer le plan de jeu ; varier si l'adversaire s'ajuste.
- **Intervalle** : se concentrer sur 1 ou 2 consignes simples (« profond et large », « relâche le bras »), boire, s'essuyer, éviter de ressasser les points perdus.
- **Fin de manche** : en tête, **ne pas changer de jeu** (garder les mêmes schémas, ne pas se crisper) ; en retard, **ajuster** un paramètre (rythme, zone, service) plutôt que tout changer.
- **Séries de points** : après une série adverse (3 à 4 points), ralentir (prendre son temps, remettre un schéma simple). Après sa propre série, ne pas relâcher la qualité.
- **Dernier set (3e manche)** : la fatigue physique et mentale pèse, favoriser les schémas simples et les marges.
- **Système 3×15** **[À VÉRIFIER]** : un écart de 3 à 4 points équivaut à une avance plus forte qu'en 3×21 ; le **début de manche** et la gestion des séries courtes sont décisifs.
- Indicateurs d'analyse : score à 11 / 15 ; séries encaissées ; fautes directes par phase de manche.

### 4.3 Adapter son jeu selon l'adversaire

#### [TACT-LECTURE-ADVERSAIRE] Lire l'adversaire (les 3 premiers échanges)
**Mots-clés :** lecture, adversaire, profil, points forts, points faibles, observation, plan de jeu
- À observer dès le début : latéralité (droitier, gaucher), déplacement (vitesse, fluidité, reprise), qualité du dégagement (profondeur, coup de revers), tolérance à la longueur de l'échange, côté faible (revers, fond de revers, filet).
- À tester : retour de service, filet (tombé, lift), amorti (réaction), smash (qualité de défense), changements de rythme.
- Mettre à jour le plan : **2 ou 3 observations simples** (« dégage mal du revers », « se déplace vite en avant, lent vers l'arrière ») suffisent pour orienter.
- Erreur courante : appliquer le même schéma contre tout le monde ; vouloir « tout tester » (dispersion).

#### [TACT-CONTRE-RAMEUR] Contre un profil rameur
**Mots-clés :** rameur, contre, drive, vitesse, smash plat, défense active, jeu bas
- **Caractéristiques** : aime la vitesse, le jeu à plat, le contre, le drive, les volants joués en dessous de l'épaule, une bonne défense qui renvoie fort.
- **Risque pour un joueur aérien** : un **smash plat et rapide** donne de l'énergie au rameur, qui le contre à plat ou en croisé.
- **Plan de jeu** :
  - **Retirer la vitesse** : smash coupé, demi-smash, amorti, dégagement haut. Éviter le smash à 100 % sur trajectoire plate.
  - **Viser le corps ou le revers** plutôt que les lignes avec marge faible.
  - **Avancer d'un pas après le smash** pour couvrir le contre.
  - **Faire jouer en l'air** : alterner dégagement haut et amorti, pour l'éloigner de sa zone de confort. Attaquer sur un lift faible.
  - **Éviter les échanges à plat** (drives) sauf pour casser le rythme ponctuellement.
  - **Garder la hauteur** : le rameur est moins à l'aise quand le volant est haut et profond.
  - **Utiliser le filet** : tombés précis pour le faire lifter, puis attaque.
- **Erreurs fréquentes** : enchaîner les smashs, se faire entraîner dans un jeu de vitesse, jouer des dégagements courts.
- **Indicateurs d'analyse** : % de smashs contrés par ce profil ; zone où le contre arrive ; échanges perdus au-delà de 8 frappes.

#### [TACT-CONTRE-AERIEN] Contre un profil aérien (comme soi)
**Mots-clés :** aérien, fond de court, smash, dégagement, filet, jeu bas
- **Caractéristiques** : à l'aise en jeu haut, privilégie dégagement, amorti, smash.
- **Plan de jeu** : le sortir de sa zone de confort par le **jeu bas** (tombés, poussettes, drives), jouer sur le corps, limiter ses dégagements hauts en jouant tendu, attaquer ses lifts courts.
- **Erreurs** : lui donner des volants hauts ou des dégagements courts.

#### [TACT-CONTRE-FILET] Contre un joueur de filet (touche précise, rapide)
**Mots-clés :** filet, tombé, précision, avant, vitesse de main
- **Plan de jeu** : éviter les échanges au filet (zone de confort), jouer des dégagements profonds pour l'éloigner, attaquer ses lifts courts, varier l'amorti pour le faire reculer.
- **Erreurs** : s'engager dans un duel de tombés ; amorti trop haut (kill).

#### [TACT-CONTRE-PUISSANT] Contre un joueur puissant (smasher, rapide)
**Mots-clés :** puissant, smash, vitesse, défense, patience
- **Plan de jeu** : lifts hauts et profonds, éviter les volants courts, utiliser le blocage et le jeu au filet pour le faire avancer, défense calme et placement, attendre la fatigue ou les fautes.

#### [TACT-CONTRE-REGULIER] Contre un joueur régulier, défensif (contre-puncheur)
**Mots-clés :** régulier, défensif, patience, user, construire, consistance
- **Caractéristiques** : renvoie tout, peu de fautes directes, joue sur l'attente de l'erreur.
- **Plan de jeu** : **patience** (c'est le terrain du manque de patience en attaque), construire en 4 à 6 frappes, varier les zones, alterner profondeur et filet, **user** physiquement, ne pas forcer sur un volant moyen.
- **Erreur** : attaquer trop tôt sur volant moyen, ce qui offre les fautes directes.

#### [TACT-CONTRE-GAUCHER] Contre un gaucher
**Mots-clés :** gaucher, angle, croisé, revers, diagonale inversée
- Les diagonales et les croisés sont inversés : le revers adverse se trouve de l'autre côté. Adapter les zones habituelles.
- Repérer la zone faible (revers) dès les premiers échanges et l'exploiter systématiquement.
- Adapter ses déplacements : angle de retour différent.

#### [TACT-CONTRE-GRAND-PETIT] Contre un grand ou un petit gabarit
**Mots-clés :** grand, petit, taille, portée, filet, fond
- **Grand gabarit** : large amplitude, bonne portée, souvent plus lent au déplacement bas ; jouer bas, au corps, et le faire changer de direction.
- **Petit gabarit** : souvent rapide, plus à l'aise en bas ; jouer haut et profond, utiliser les amortis.

#### [TACT-ADAPTATION] Quand et comment ajuster son plan
**Mots-clés :** ajustement, adaptation, plan B, changer de jeu, schéma qui ne marche pas
- Critère : si un schéma perd **3 points sur 4** dans une phase, changer **un paramètre** (zone, rythme, hauteur, coup) et pas tout.
- Plan B préparé à l'avance (ex. contre un rameur : coupé et corps).
- Ne pas changer de plan sous le coup de la frustration. Changer sur la base d'une **observation**.

### 4.4 Double et mixte (aperçu)

#### [TACT-DOUBLE] Principes du double
**Mots-clés :** double, mixte, attaque, défense, rotation, formation, avant arrière, côte à côte
- **Formations** : **attaque** (un joueur devant, un derrière : « avant-arrière ») quand on a l'initiative (volant haut) ; **défense** (côte à côte) quand on subit l'attaque.
- **Rotation** : le passage de l'une à l'autre se joue sur la frappe (lift → côte à côte, smash → avant-arrière).
- **Rôle du joueur avant** : contrôler le filet, intercepter, pousser ; **joueur arrière** : smash, dégagement attaque, amorti.
- **Rythme** : très rapide ; service court dominant, drive et poussette fréquents.
- **Mixte** : la dame se place souvent devant, l'homme derrière ; la cible est souvent la dame (cible faible sur le smash) ; les rotations sont plus rares.
- **Règles de service double** : zone de service plus courte (service long limité), voir `[REGLE-TERRAIN]`.

---

## 5. PRÉPARATION PHYSIQUE ET SANTÉ

> Tous les repères chiffrés de cette section sont **indicatifs**. En cas de douleur, de blessure ou de pathologie : avis d'un médecin du sport ou d'un kinésithérapeute, pas de diagnostic ici.

### [PHYS-EXIGENCES] Exigences physiques du simple
**Mots-clés :** exigences, effort intermittent, intensité, échanges courts, répétition, aérobie, anaérobie
- Effort **intermittent** à haute intensité : échanges de quelques secondes à une vingtaine de secondes, récupérations courtes entre les points. Ordre de grandeur, à ajuster selon le niveau et le système de marquage.
- Sollicitations dominantes : **explosivité** (démarrages, sauts, fentes), **répétition d'efforts courts**, **endurance aérobie** (qui sert à récupérer entre les points et à tenir 3 manches), **force du bas du corps** (fentes, freinage), **mobilité** (hanches, épaules, chevilles).
- Un match en 3 manches peut durer de 30 à plus de 60 minutes : la capacité à **répéter** les efforts compte autant que le pic.
- Conséquences tactiques : la fatigue dégrade d'abord les appuis (arriver en retard), puis la précision (fautes directes), puis la lucidité (mauvais choix). **Un pic de fautes directes en fin de match est souvent un signe de fatigue physique ou mentale.**

### [PHYS-QUALITES] Les qualités physiques à développer
**Mots-clés :** qualités physiques, vitesse, détente, force, puissance, endurance, souplesse, coordination, gainage
| Qualité | Rôle au badminton | Exemples de travail |
|---|---|---|
| Vitesse de réaction et de départ | Split step, première impulsion | Départs sur signal, jeux de réaction, shadow avec stimulus |
| Vitesse gestuelle | Armé rapide, frappe vive | Frappes à vide, élastiques légers, frappes relâchées à 50-60 % |
| Détente / puissance | Jump smash, reprise d'appuis | Sauts, pliométrie adaptée, bonds |
| Force du bas du corps | Fentes, freinage, stabilité | Squat, fentes, montées sur banc, travail unipodal |
| Force du haut du corps et de l'épaule | Smash, prévention épaule | Gainage scapulaire, tirages, rotateurs externes |
| Gainage / transmission | Chaîne cinétique | Planches, rotations avec élastique, gainage dynamique |
| Endurance aérobie | Récupération, répétition | Course continue, intermittent 30/30, vélo |
| Endurance spécifique (lactique, répétition) | Tenir les longs échanges | Séquences de shadow ou multivolants de 20-40 s |
| Mobilité / souplesse | Fente profonde, armé ample | Mobilité hanche, cheville, thoracique, épaule |
| Coordination / proprioception | Appuis, équilibre | Exercices d'équilibre, échelle de rythme, lancers |

### [PHYS-PLANIF] Planification
**Mots-clés :** planification, séance, semaine, cycle, charge, récupération, surcharge
- Principe : alterner **charge et récupération** ; éviter d'enchaîner plusieurs séances intenses sans repos.
- Exemple de semaine pour un compétiteur loisir qui s'entraîne 2 à 3 fois par semaine : 1 séance technique + multivolants, 1 séance jeu et situations, 1 séance physique (renforcement ou intermittent), avec 1 à 2 jours de repos complet.
- **Avant une compétition** : réduire le volume, conserver un peu d'intensité, soigner le sommeil.
- **Après une compétition** : récupération active, pas de séance intense pendant 24 à 48 h.
- **Progressivité** : augmenter la charge par paliers (par exemple +10 % par semaine environ), pas par à-coups.

### [PHYS-ECHAUFFEMENT] Échauffement
**Mots-clés :** échauffement, mobilité, activation, progressif, avant match
- Durée indicative : 10 à 20 minutes.
- Structure :
  1. **Activation générale** : footing léger, déplacements variés, 3 à 5 min.
  2. **Mobilité dynamique** : chevilles, hanches, tronc, épaules, poignets.
  3. **Activation musculaire** : fentes, squats, gainage court, élastiques pour l'épaule.
  4. **Spécifique** : shadow (déplacements à vide) sur 6 coins, frappes progressives (dégagements, amortis, smashs à 50 puis 80 %), tombés.
  5. **Intensité match** : quelques échanges rapides pour monter en régime.
- À éviter : étirements statiques longs juste avant l'effort (préférer le dynamique).

### [PHYS-PREVENTION] Prévention des blessures
**Mots-clés :** blessure, prévention, épaule, genou, cheville, tendon d'Achille, coude, dos, surcharge
- **Zones à risque** : épaule (coiffe des rotateurs), coude (épicondylite), poignet, genou (tendinopathie rotulienne, ligaments), cheville (entorses), tendon d'Achille, mollet, lombaires.
- **Prévention** : échauffement sérieux, gainage et renforcement équilibrés, mobilité, progression de la charge, bonnes chaussures de salle (amorti, maintien), récupération.
- **Entorses de cheville** : proprioception et renforcement ; ne pas rejouer sur une cheville douloureuse non évaluée.
- **Épaule** : renforcement des rotateurs externes et des stabilisateurs de la scapula, éviter d'augmenter brutalement le volume de smashs.
- **Coude et avant-bras** : relâchement de la prise (voir `[TECH-PRISE-RAQUETTE]`), étirements doux, matériel adapté (tension, manche).
- **Genou** : alignement genou-pied lors des fentes, renforcement quadriceps et ischio-jambiers, travail de réception de saut.
- **Signal d'alerte** : douleur qui persiste plus de quelques jours, qui augmente à l'effort ou qui gêne la vie quotidienne → consulter.

### [PHYS-RECUPERATION] Récupération, sommeil, nutrition, hydratation
**Mots-clés :** récupération, sommeil, nutrition, hydratation, tournoi, repas, fatigue
- **Sommeil** : première variable de récupération et de performance ; viser une durée suffisante et régulière, surtout la veille d'une compétition.
- **Hydratation** : boire régulièrement avant, pendant (petites quantités à chaque intervalle) et après ; adapter à la chaleur de la salle.
- **Nutrition (principes généraux)** : repas équilibré 2 à 3 h avant l'effort (glucides complexes, un peu de protéines, peu de gras), collation légère et digeste si besoin pendant un tournoi, repas avec protéines et glucides après l'effort. Aucune restriction sévère ni régime en période d'entraînement sans avis d'un professionnel.
- **Tournoi sur une journée** : prévoir collations, boisson, vêtements de rechange, ne pas essayer un aliment nouveau le jour J.
- **Récupération active** : marche, mobilité, étirements doux, sommeil. Éviter l'excès d'alcool après compétition.

### [PHYS-RELACHEMENT-HAUT-CORPS] Relâchement du haut du corps et vitesse du bras
**Mots-clés :** relâchement, vitesse, armé, fouetter, tension, crispation, épaule, avant-bras
- **Principe** : la vitesse d'une frappe vient de la **succession fluide** des segments, pas de la contraction musculaire maximale. Les muscles trop tendus avant l'accélération **freinent** le mouvement.
- **Pour sentir le relâchement** :
  - Frappes à **50-60 % de puissance** en cherchant la vitesse de poignet ; le volant doit partir « tout seul ».
  - Frappes **sans volant** (shadow) en laissant le bras « tomber » derrière la tête puis « fouetter ».
  - Lancers de balle ou d'objet léger avec armé complet (même chaîne cinétique).
  - Respiration : **expirer** à l'accélération, ne pas bloquer le souffle.
- **Armé plus fort et plus rapide** : combiner (1) mobilité thoracique et d'épaule, (2) rotation du tronc par les hanches, (3) relâchement du bras, (4) serrage des doigts uniquement à l'impact.
- Indicateurs : volant qui part avec plus de vitesse à effort égal, moins de fatigue d'avant-bras, geste plus fluide en vidéo.

---

## 6. PRÉPARATION MENTALE

### [MENT-PRINCIPES] Fondements mentaux de la performance
**Mots-clés :** mental, concentration, confiance, émotion, routine, pression, attention
- Le mental ne s'oppose pas au technique : il **conditionne** la qualité d'exécution (relâchement, décision, patience).
- Trois leviers : **attention** (où se porte ma concentration), **émotions** (frustration, stress, euphorie), **décisions** (choix tactiques sous pression).
- Dans un sport à échanges rapides, l'attention se joue sur **le point en cours**, pas sur le score, ni sur l'erreur d'avant.

### [MENT-FRUSTRATION] Gestion de la frustration et du « forcer »
**Mots-clés :** frustration, forcer, colère, faute directe, tilt, crispation, patience, boucle
- **Cycle typique** : faute directe → frustration → envie de « se rattraper » → frappe trop forte ou trop risquée → nouvelle faute → spirale. C'est le mécanisme central du manque de patience en attaque.
- **Signaux d'alerte personnels** (à repérer) : mâchoire serrée, grip crispé, respiration courte, geste précipité, regard baissé, service rapide.
- **Outils** :
  - **Respiration** : une expiration longue entre deux points.
  - **Rituel de réinitialisation** : tourner le dos au terrain, regarder les cordes, souffler, se replacer mentalement (3 à 5 secondes).
  - **Consigne unique** pour le point suivant : « profond et large », « relâche le bras », « 2 échanges de placement ». Une seule.
  - **Règle des deux échanges** : après 2 fautes directes de suite, imposer **2 échanges de pur placement** avant de retenter une attaque.
  - **Recadrage** : une faute est une information, pas un jugement sur soi. Remplacer « je suis nul » par « quel coup, quelle situation ? ».
- **Prévention** : jouer avec des marges (voir `[TACT-MARGE-RISQUE]`) pour limiter les occasions de frustration.

### [MENT-ROUTINES] Routines avant, pendant et après le point
**Mots-clés :** routine, entre deux points, avant le service, rituel, concentration, reset
- **Entre deux points** (10-20 s) : (1) laisser partir l'émotion (respiration), (2) se replacer, (3) décider d'un **schéma simple** pour le point suivant, (4) service.
- **Avant le service ou le retour** : position stable, respiration, regard sur l'adversaire, intention du premier coup.
- **Après une série perdue** : ralentir, reprendre son temps, remettre un schéma sûr.
- **À l'intervalle** : 1 ou 2 points de focus, boire, ne pas refaire le match.
- **Routine d'avant-match** : échauffement identique, visualisation des deux ou trois schémas de jeu, intention (« construire, être patient »).

### [MENT-CONFIANCE-PRESSION] Confiance, pression et points importants
**Mots-clés :** confiance, pression, point important, fin de manche, 3e manche, stress, enjeu
- La pression pousse à **précipiter** (frapper trop fort, réduire les marges) ou à **ralentir** (attentisme). Reconnaître sa tendance personnelle.
- Sur les points importants : **garder le même jeu**, viser des zones larges, utiliser ses schémas les plus fiables.
- **Confiance** : se nourrit de preuves (réussites passées, bilans d'entraînement), pas d'humeur ; noter chaque semaine 2 choses réussies.
- **Gestion de l'enjeu** : se concentrer sur le **processus** (placement, relâchement, patience) plutôt que sur le résultat (gagner, monter de classement).

### [MENT-OBJECTIFS] Objectifs et progression
**Mots-clés :** objectifs, progression, processus, résultat, performance, suivi, bilan
- 3 niveaux : **résultat** (gagner), **performance** (fautes directes, % de services), **processus** (consigne technique ou mentale à appliquer).
- Privilégier des **objectifs de processus** en match : « 20 échanges avec 3 frappes de construction avant attaque », « 0 smash plat contre ce profil ».
- Bilan après chaque match : voir `[ANAL-RETOUR-MATCH]`.

### [MENT-IMAGERIE] Visualisation et dialogue interne
**Mots-clés :** visualisation, imagerie, dialogue interne, self-talk, mot clé, ancrage
- **Visualisation** : se représenter un échange réussi (placement, geste relâché, retour au centre) 2 à 3 minutes avant la séance ou le match.
- **Dialogue interne** : mots-clés courts et positifs (« relâche », « grand », « patience », « haut et profond »), plutôt que des interdictions (« ne pas faire de faute »).
- **Ancrage** : associer un geste (poser la main sur la raquette, toucher les cordes) à un mot-clé pour se recentrer.

---

## 7. MÉTHODE D'ANALYSE DE MATCH

> Section centrale pour le skill `badminton-analyste`. Elle définit le vocabulaire, les données à relever, les indicateurs et la démarche de diagnostic.

### [ANAL-PRINCIPES] Principes d'analyse
**Mots-clés :** analyse, méthode, observation, hypothèse, fait, biais, échantillon
- **Séparer faits et hypothèses** : « 12 smashs dans le filet » est un fait ; « tu forces par frustration » est une hypothèse à confirmer.
- **Échantillon** : un match unique est un petit échantillon. Les tendances se confirment sur **3 à 5 matchs**. Signaler quand un constat repose sur peu d'occurrences.
- **Contexte** : toujours relever adversaire (profil), score, manche, fatigue, enjeu, conditions (salle, volants).
- **Hiérarchiser** : retenir **1 à 2 axes** de progression par analyse, pas une liste de 10 problèmes.
- **Biais à éviter** : mémoire sélective (on retient les fautes les plus récentes), attribution (on accuse l'adversaire ou la chance), généralisation d'un seul match.
- Sans vidéo ni données : ne pas inventer ; demander une description (score, coups, zones) ou les séquences utiles.

### [ANAL-TAXONOMIE-POINTS] Taxonomie des résultats de point
**Mots-clés :** faute directe, faute provoquée, coup gagnant, point gagné, point perdu, taxonomie, FD, FP
Chaque point se classe dans une de ces catégories (du point de vue du joueur analysé) :
- **CG : Coup gagnant** : le joueur marque sans que l'adversaire touche le volant (ou le touche sans pouvoir répondre).
- **FPA : Faute provoquée de l'adversaire** : l'adversaire fait une faute sous la pression d'un bon coup du joueur (volant difficile, étirement).
- **FDA : Faute directe de l'adversaire** : l'adversaire fait une faute sans pression réelle.
- **FD : Faute directe du joueur** : faute sans pression de l'adversaire (filet, sortie).
- **FP : Faute provoquée du joueur** : faute sous la pression d'un bon coup adverse.
- **CGA : Coup gagnant de l'adversaire** : point perdu sans possibilité de toucher le volant.
- **FS : Faute de service** (hauteur, pieds, trajectoire) : à compter à part.
- Règle de distinction FD / FP : poser la question « le joueur avait-il le **temps et l'équilibre** pour jouer correctement ? ». Oui → FD. Non → FP.

### [ANAL-TAXONOMIE-FAUTES] Taxonomie des fautes (type, zone, cause)
**Mots-clés :** faute, filet, sortie fond, sortie côté, trajectoire, cause, type de faute
Pour chaque faute, relever :
1. **Coup joué** (dégagement, amorti, smash, tombé, lift, contre-amorti, retour de service, service, drive…).
2. **Résultat** : *filet* (dans le filet), *sortie fond* (au-delà de la ligne de fond), *sortie côté* (hors latérales), *court* (retour attaquable, pas une faute directe mais une perte d'initiative).
3. **Situation** : ATTAQUE / NEUTRE / DEFENSE (`[TACT-ETATS-ECHANGE]`).
4. **Hauteur d'impact** : au-dessus de la tête, à l'épaule, sous la ceinture.
5. **Position** : volant devant, au-dessus, derrière le joueur ; joueur en équilibre ou non.
6. **Cause probable** (hypothèse) : voir `[ANAL-DIAGNOSTIC-CAUSES]`.

### [ANAL-DONNEES-A-RELEVER] Données à relever (grille de saisie)
**Mots-clés :** grille, saisie, données, statistiques, tagging, tableau, fiche de match
**Niveau 1 : synthèse du match**
- Date, adversaire (profil : rameur, aérien, filet, puissant, régulier ; latéralité), compétition, système de marquage (3×21 ou 3×15), scores par manche, durée.
**Niveau 2 : décomposition des points (par manche)**
- Points gagnés et perdus par catégorie (CG, FPA, FDA, FD, FP, CGA, FS).
- Score à l'intervalle, séries de points (max encaissé, max marqué), points de 18-21 ou de 11-15 selon le système.
**Niveau 3 : détail par coup**
- Pour chaque coup en faute ou en point : type de coup, zone de départ (`[ZONE-GRILLE-9]`), zone d'arrivée, état de l'échange, résultat.
**Niveau 4 : échanges**
- Durée ou nombre de frappes par échange ; répartition des points selon la longueur (1-3 frappes, 4-8, 9 et plus).
- Qui a eu l'initiative, qui a terminé le point.

**Modèle de tableau de relevé par point (à copier)**
| Point | Score | Serveur | Longueur (frappes) | Dernier coup | Qui | Résultat (CG / FPA / FDA / FD / FP / CGA / FS) | Zone | État avant le dernier coup | Remarque |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0-0 | J | 6 | Amorti | J | FD | AG (filet) | NEUTRE | Impact sous la ceinture |

### [ANAL-INDICATEURS] Indicateurs clés et lecture
**Mots-clés :** indicateurs, statistiques, ratio, taux, consistance, efficacité, seuils
| Indicateur | Calcul | Lecture indicative |
|---|---|---|
| Ratio fautes directes | FD joueur / points perdus | Plus il est élevé, plus le problème est la consistance. Au niveau D9-D8, les FD représentent souvent une part importante des points perdus ; si elles sont majoritaires, la priorité est la consistance |
| FD par coup | FD du coup / nombre de fois où ce coup est joué | Identifie le coup le plus fragile |
| Taux de conversion d'attaque | Points gagnés après un smash / nombre de smashs | Faible : smash mal placé, trop tôt ou trop lisible |
| Taux de smash contré | Smashs retournés en attaque / smashs joués | Élevé contre un profil rameur : manque de variation |
| Points par longueur d'échange | Points gagnés selon 1-3, 4-8, 9+ frappes | Montre si on gagne les échanges courts (service-retour) ou longs (patience, endurance) |
| FD en phase NEUTRE / DEFENSE | FD jouées alors qu'on n'avait pas l'initiative | Marque les attaques non justifiées (manque de patience) |
| Efficacité du service / retour | Points gagnés sur service ; sur retour | Révèle l'initiative d'entrée d'échange |
| Séries encaissées | Nombre max de points consécutifs perdus | Fragilité mentale ou tactique à repérer |
| Évolution par manche | FD, points gagnés par manche | Chute en fin de match = fatigue ou mental |
| Retour au centre | Position à la frappe adverse (observation vidéo) | Qualité de la reprise d'appuis |

### [ANAL-DEMARCHE] Démarche d'analyse en 6 étapes
**Mots-clés :** démarche, étapes, diagnostic, rapport, plan d'action, analyse de vidéo
1. **Contexte** : adversaire, enjeu, état physique et mental, conditions.
2. **Faits globaux** : score, séries, répartition des points (CG, FD, FP…).
3. **Zoom** : 2 ou 3 coups ou schémas qui concentrent les fautes ou les points perdus.
4. **Diagnostic** : pour chacun, formuler une ou deux hypothèses de cause (technique, placement/appuis, tactique, physique, mental) via `[ANAL-DIAGNOSTIC-CAUSES]`.
5. **Solutions** : actions concrètes à appliquer en match (consigne) et à l'entraînement (exercice, voir section 9).
6. **Suivi** : 1 ou 2 indicateurs à surveiller sur les prochains matchs.

### [ANAL-DIAGNOSTIC-CAUSES] Arbre de diagnostic : symptôme → causes probables → pistes
**Mots-clés :** diagnostic, cause, symptôme, remède, filet, sortie, arbre de décision

**Symptôme : dégagement qui sort au fond**
- Causes : volant frappé trop en arrière ou en retard ; effort excessif (forcer) ; trajectoire trop plate ; position sous le volant.
- Pistes : arriver plus tôt derrière le volant (`[TECH-APPUIS-FOND]`), viser la profondeur utile, relâcher le bras (`[TECH-ARME]`), dégager à 70-80 %.

**Symptôme : dégagement trop court (attaqué)**
- Causes : pas d'armé complet, déséquilibre, manque de hauteur, fatigue.
- Pistes : armé complet même sous pression, frapper plus haut, flexion des jambes, dégagement haut défensif.

**Symptôme : amorti dans le filet**
- Causes : impact trop bas ; décélération excessive ; visée de la bande ; armé différent du dégagement (hésitation) ; déséquilibre.
- Pistes : monter l'impact, viser la marge de 30-50 cm (`[TECH-FRAPPE-AMORTI]`), armé identique au dégagement, amorti croisé pour sécuriser.

**Symptôme : contre-amorti ou tombé dans le filet**
- Causes : joué en retard (volant déjà bas) ; manque d'anticipation ; geste trop long ; pression de la précision.
- Pistes : anticiper l'amorti, monter vers le volant, jouer **lift ou tombé croisé** quand en retard (`[TECH-FRAPPE-CONTRE-AMORTI]`).

**Symptôme : smash dans le filet**
- Causes : impact trop bas ou trop en arrière ; geste en retard ; smash sur volant défavorable ; tamis ouvert ; volant en dessous de l'épaule.
- Pistes : décider de smasher uniquement sur volant favorable, frapper plus haut, pronation, smash coupé ou 75-80 %.

**Symptôme : smash qui sort**
- Causes : trajectoire trop plate ; manque de pronation ; frappe trop devant ou trop forte ; angle visé trop large.
- Pistes : placement dans la zone large, accélération avec pronation, impact légèrement plus devant.

**Symptôme : smash contré en attaque (surtout par profil rameur)**
- Causes : smash plat, rapide et lisible ; zone répétée ; absence de couverture après smash ; enchaînement de smashs.
- Pistes : `[TACT-CONTRE-RAMEUR]` (coupé, corps, avancer d'un pas, alterner).

**Symptôme : retours de service qui échouent**
- Causes : recul tardif ; lecture du service en retard ; prise en retard ; retour précipité.
- Pistes : position d'attente, split step avant le service, retour simple (dégagement attaque ou tombé), éviter le smash prématuré.

**Symptôme : points perdus sur volant moyen en phase neutre**
- Causes : attaque non justifiée (manque de patience) ; recherche de la ligne.
- Pistes : règle des deux échanges, `[TACT-ETATS-ECHANGE]`, jeu en 3 temps.

**Symptôme : fautes directes en cascade**
- Causes : frustration (`[MENT-FRUSTRATION]`), fatigue, pression du score.
- Pistes : rituel entre points, consigne unique, marges, ralentir le service.

**Symptôme : retard systématique au fond ou perte d'équilibre après frappe**
- Causes : départ tardif, pas de split step, reprise d'appuis trop longue.
- Pistes : `[TECH-POSITION-ATTENTE]`, `[TECH-APPUIS-FOND]`, exercices d'appuis (`[EXO-FOOTWORK]`).

**Symptôme : baisse de niveau en fin de match**
- Causes : fatigue physique, hydratation, concentration.
- Pistes : `[PHYS-RECUPERATION]`, endurance spécifique, routines.

### [ANAL-VIDEO] Analyse à partir d'une vidéo
**Mots-clés :** vidéo, caméra, angle, ralenti, plan, observation, enregistrement
- **Angles recommandés** : plan fixe **depuis l'arrière du terrain** en hauteur (vue des deux demi-terrains) pour la tactique et les placements ; plan **latéral** pour la technique (armé, impact, appuis).
- **À observer** : position d'attente, split step, premier appui, hauteur d'impact, équilibre à la frappe, retour au centre, positionnement de l'adversaire à chaque frappe.
- **Limites** : ne décrire que ce qui est réellement visible. Si le volant n'est pas visible, la position adverse inconnue ou la qualité d'image insuffisante : le signaler et demander une description.
- **Méthode de visionnage** : 1ère passe sans noter pour ressentir le match ; 2ème passe en relevant les points perdus ; 3ème passe sur 3 ou 4 séquences ciblées au ralenti.

### [ANAL-RETOUR-MATCH] Questionnaire de bilan personnel après match
**Mots-clés :** bilan, questionnaire, ressenti, après match, retour d'expérience, debrief
À remplir à chaud (3 minutes) puis à compléter à froid :
1. Résultat, adversaire (profil), contexte (enjeu, fatigue).
2. Mon plan de jeu avant le match (1 ou 2 consignes). L'ai-je appliqué ?
3. Ce qui a bien marché (2 choses).
4. Ce qui m'a fait perdre le plus de points (coup, situation, moment).
5. Mes fautes directes étaient plutôt : au filet / dehors / en transition / au service / retour.
6. Mon état mental : à quels moments ai-je forcé ? Qu'est-ce qui l'a déclenché ?
7. Mon état physique : à quel moment ai-je été en retard ?
8. Un seul axe à travailler d'ici le prochain match.

### [ANAL-RAPPORT-TYPE] Modèle de rapport d'analyse de match
**Mots-clés :** rapport, modèle, restitution, synthèse, plan d'action
```
# Analyse du match : [date] vs [adversaire / profil]
## 1. Contexte et faits
- Score, durée, système de marquage, enjeu
- Répartition des points : CG / FPA / FDA / FD / FP / CGA / FS
## 2. Ce qui a fonctionné (2 ou 3 points)
## 3. Principaux points perdus (2 ou 3 schémas)
- Coup / zone / état de l'échange / hypothèse de cause
## 4. Diagnostic (technique, placement, tactique, physique, mental)
## 5. Plan d'action
- En match : 1 ou 2 consignes simples
- À l'entraînement : exercices (réf. EXO-...) et critères de réussite
## 6. Indicateurs à suivre sur les 3 prochains matchs
```
- Distinguer clairement : **observations** (données du match), **hypothèses** (diagnostic), **recommandations**.

### [ANAL-COMPARAISON] Suivi sur plusieurs matchs
**Mots-clés :** suivi, tendance, évolution, comparaison, historique, progression
- Tenir un tableau par match : FD par coup, ratio FD, taux de smash contré, points par longueur d'échange, résultat contre quel profil.
- Une amélioration réelle se lit sur 3 à 5 matchs, pas sur un seul.
- Comparer à **soi-même** (progression) plutôt qu'à des normes absolues.
- Segmenter par **profil d'adversaire** : un indicateur peut être bon contre un profil et mauvais contre un autre.

---

## 8. PROFIL DU JOUEUR SUIVI

> Section à **mettre à jour régulièrement**. Elle sert de contexte par défaut pour les analyses et les conseils. Les éléments ci-dessous viennent des déclarations du joueur ; ne pas les présenter comme des mesures.

### [PROFIL-SYNTHESE] Synthèse du profil
**Mots-clés :** profil, joueur, D9, D8, simple, aérien, polyvalent, objectifs
- **Niveau** : D9, début D8 (classement FFBaD, voir `[NIV-CLASSEMENTS-FFBAD]`).
- **Discipline principale** : simple.
- **Jeu** : polyvalent, axé sur l'**agrandissement du terrain** (dégagement, amorti, smash).
- **Préférence motrice** : **aérienne** (à l'aise en jeu haut, moins à l'aise en jeu bas).
- **Points à travailler déclarés** : manque de patience en attaque ; recherche de consistance (tendance à forcer et à faire des fautes directes, avec frustration).
- **Fautes directes les plus fréquentes déclarées** : dégagement, contre-amorti, amorti.
- **Difficulté tactique déclarée** : smashs contrés, notamment par des profils rameur.
- **Chantiers techniques en cours** : reprise d'appuis (reprise décalée) ; relâchement du haut du corps avec un armé plus fort et plus rapide.
- **Hypothèses de travail (à confirmer par l'analyse)** : une part importante des points perdus vient de fautes directes sur des coups de la zone aérienne et du filet ; la frustration alimente la boucle faute → forcer → faute ; la précision recherchée sur les lignes réduit la marge.

### [PROFIL-AXES-PRIORITAIRES] Axes de progression prioritaires (hypothèses initiales)
**Mots-clés :** axes, priorités, consistance, patience, marge, filet, reprise d'appuis
1. **Consistance** : élargir les marges de visée (30 à 50 cm), hiérarchie de puissance (70-80 %), règle des deux échanges (`[TACT-MARGE-RISQUE]`, `[MENT-FRUSTRATION]`).
2. **Patience en attaque** : construire en 2 à 4 frappes avant de finir ; smash utilisé pour forcer un lift (`[TACT-ETATS-ECHANGE]`, `[TACT-SCHEMAS-SIMPLE]`).
3. **Fautes sur amorti, contre-amorti, dégagement** : armé identique, impact plus haut, lift si en retard, arriver tôt derrière le volant (`[TECH-FRAPPE-AMORTI]`, `[TECH-FRAPPE-CONTRE-AMORTI]`, `[TECH-FRAPPE-DEGAGEMENT-DEF]`).
4. **Variation du smash contre les rameurs** : coupé, corps, avancer d'un pas (`[TACT-CONTRE-RAMEUR]`).
5. **Reprise d'appuis décalée et relâchement du haut du corps** (`[TECH-APPUIS-FOND]`, `[PHYS-RELACHEMENT-HAUT-CORPS]`).

### [PROFIL-INDICATEURS-SUIVI] Indicateurs à suivre en priorité pour ce profil
**Mots-clés :** suivi, indicateurs, fautes directes, amorti, dégagement, smash contré
- FD par coup : dégagement (filet / sortie fond / trop court), amorti (filet), contre-amorti (filet), retour de service.
- FD jouées en situation NEUTRE ou DEFENSE (attaques non justifiées).
- Taux de smash contré par profil d'adversaire.
- Nombre de frappes de construction avant la première attaque.
- Séries de points encaissées et réaction (frustration).
- Qualité de la reprise d'appuis (retour au centre) : observation vidéo.
- Évolution des FD entre la 1ère et la dernière manche.

### [PROFIL-REGLES-PERSO] Règles personnelles de jeu proposées (à valider par le joueur)
**Mots-clés :** règles, consignes, plan de jeu, patience, attaque, smash, volant favorable
- Règle d'attaque : « je n'attaque à fond que si le volant est devant moi, en haut, et que l'adversaire est déséquilibré ou au fond. Sinon, je relance en placement. »
- Règle de marge : « 70-80 % par défaut ; 100 % réservé aux volants favorables. »
- Règle de frustration : « après une faute directe, une consigne unique pour le point suivant ; après deux fautes, deux échanges de pur placement. »
- Règle de lecture : « si je suis en retard sur un contre-amorti, je joue lift ou tombé croisé. »
- Règle contre rameur : « smash coupé ou 75 %, sur le corps ou le revers, j'avance d'un pas, je n'enchaîne pas les smashs. »

---

## 9. BIBLIOTHÈQUE D'EXERCICES ET SITUATIONS DE JEU

> Format : **Objectif**, **Organisation**, **Consignes**, **Variantes** (plus facile / plus difficile), **Critères de réussite**. Durées et volumes indicatifs, à adapter.

### 9.1 Appuis et déplacements

#### [EXO-FOOTWORK] Shadow (jeu de jambes à vide) sur 6 coins
**Mots-clés :** shadow, jeu de jambes, 6 coins, appuis, retour au centre, footwork, reprise d'appuis
- **Objectif** : automatiser les déplacements, la reprise d'appuis et le retour au centre.
- **Organisation** : seul, un point de départ au centre, 6 repères (2 filet, 2 milieu, 2 fond). Un partenaire ou un chronomètre indique la direction.
- **Consignes** : split step, déplacement, geste de frappe à vide, **retour au centre en 2 à 3 appuis**, split step.
- **Variantes** : + facile : ordre prévisible, 15 s ; + difficile : ordre aléatoire, 30 s, avec un geste d'armé complet, ou avec un élastique de résistance.
- **Critères de réussite** : équilibre à l'appui, retour au centre sans petits pas, regard haut, split step présent à chaque cycle.
- **Volume indicatif** : 4 à 6 séries de 20 à 30 s, récupération 30 à 40 s.

#### [EXO-REPRISE-APPUIS] Reprise d'appuis décalée au fond
**Mots-clés :** reprise d'appuis, décalée, fond, pied d'appel, réception, relance
- **Objectif** : stabiliser la réception et relancer vers le centre.
- **Organisation** : seul ou avec un partenaire qui lance des volants au fond.
- **Consignes** : (1) arriver derrière le volant, (2) frapper en équilibre, (3) réception **stable** (pas de recul du buste), (4) premier pas de relance **vers le centre**, (5) split step avant le volant suivant.
- **Variantes** : + facile : sans volant, au ralenti ; + difficile : alternance fond droit / fond gauche, volants rapprochés.
- **Critères de réussite** : pas de pas de recul, retour en 2 appuis, geste d'armé relâché.

#### [EXO-FENTES-FILET] Fentes au filet avec retour
**Mots-clés :** fente, filet, retour, genou, équilibre
- **Objectif** : fente stable et retour actif.
- **Consignes** : fente, tombé (avec volant) ou frappe à vide, retour en 2 pas.
- **Critères** : genou aligné, buste droit, retour sans temps mort.

### 9.2 Régularité et placement

#### [EXO-MULTIVOLANTS-FOND] Multivolants de fond (dégagement, amorti, smash coupé)
**Mots-clés :** multivolants, fond, dégagement, amorti, smash, régularité, placement
- **Objectif** : répéter l'armé identique et le placement dans des zones larges.
- **Organisation** : un lanceur envoie des volants hauts au fond ; le joueur alterne dégagement et amorti en conservant le même armé.
- **Consignes** : arriver tôt, impact haut, viser des **zones larges** (cible de 1,5 m).
- **Variantes** : + facile : volants prévisibles ; + difficile : alternance imposée fond droit / gauche ou ordre aléatoire.
- **Critères de réussite** : sur 20 volants, 15 dans la zone cible ; armé non lisible (filmer pour vérifier).

#### [EXO-REGULARITE-20] Échange de régularité contraint
**Mots-clés :** régularité, consistance, 20 volants, zone, précision
- **Objectif** : automatiser la version « consistante » de ses coups favoris.
- **Organisation** : à deux. 20 volants consécutifs dans le terrain en alternant dégagement et amorti, en cherchant uniquement la zone (pas la ligne).
- **Variantes** : ajouter le smash à 75 % ; ajouter un tombé de filet.
- **Critères de réussite** : atteindre 20 consécutifs ; en cas de faute, on recommence à zéro.

#### [EXO-ZONES-CIBLES] Jeu avec zones cibles
**Mots-clés :** cibles, zones, placement, visée, marge
- **Organisation** : placer des cibles (plots, serviettes) de 1,5 m de large dans les coins adverses.
- **Consignes** : chaque volant dans la cible rapporte 1 point ; viser **le centre de la cible**, pas le bord.
- **Critères de réussite** : pourcentage de volants dans la cible sur 30 volants.

### 9.3 Filet et défense

#### [EXO-FILET-TOMBE] Tombés et lifts au filet
**Mots-clés :** tombé, filet, lift, contre-amorti, précision, doigts, poignet
- **Objectif** : toucher du volant haut, devant la bande, geste court.
- **Organisation** : échange croisé au filet à deux ; le joueur A tombe, le joueur B lifte, A smashe au centre ou tombe.
- **Consignes** : impact haut, poignet souple, retour de fente actif.
- **Critères de réussite** : 10 tombés consécutifs sous la hauteur de bande + 30 cm.

#### [EXO-CONTRE-AMORTI] Contre-amorti avec lecture d'amorti
**Mots-clés :** contre-amorti, anticipation, lift, décision, lecture
- **Organisation** : un partenaire joue amorti ou amorti slicé aléatoires ; le joueur choisit entre contre-amorti (si volant haut) et lift (si volant bas).
- **Critères de réussite** : bon choix de coup dans 80 % des cas ; contre-amorti uniquement sur volant au-dessus de la ceinture.

#### [EXO-DEFENSE-SMASH] Défense de smash (blocage, lift, contre)
**Mots-clés :** défense, smash, blocage, lift, contre, rameur
- **Organisation** : un partenaire smashe depuis le fond ; le joueur alterne blocage, lift et contre croisé.
- **Variantes** : smashs à 60 % puis 80 % ; zones prévues puis aléatoires.
- **Critères de réussite** : retours dans le terrain ; lift profond ; blocage près du filet.

### 9.4 Construction et patience en attaque

#### [EXO-ATTAQUE-3-TEMPS] Attaque en 3 temps
**Mots-clés :** patience, construction, 3 temps, smash, placement, situation de jeu
- **Objectif** : se forcer à construire avant d'attaquer.
- **Organisation** : échange libre ; **seul le 3e volant** (après deux coups de placement) peut être un smash à fond.
- **Variantes** : + facile : 2e volant ; + difficile : 4e volant.
- **Critères de réussite** : nombre de smashs à fond joués sur volant favorable ; baisse des FD en attaque.

#### [EXO-SMASH-VARIE] Smash varié contre profil rameur
**Mots-clés :** smash coupé, 75 %, corps, rameur, variation, couverture du contre
- **Organisation** : le joueur smashe, le partenaire contre (profil rameur imposé).
- **Consignes** : alterner coupé, 75 %, plein ; viser le corps ou le revers ; **avancer d'un pas** après chaque smash.
- **Critères de réussite** : moins de contres gagnants du partenaire ; couverture du contre efficace.

#### [EXO-POINT-BONUS] Jeu à points bonus
**Mots-clés :** bonus, construction, patience, jeu à thème, situation
- **Organisation** : set à thème. Un point **bonus** si le joueur gagne un échange en ayant joué au moins 2 coups de construction avant l'attaque.
- **Variantes** : retirer un point pour toute faute directe en attaque sur un volant non favorable.

### 9.5 Mental et pression

#### [EXO-ROUTINE-POINT] Entraînement à la routine entre deux points
**Mots-clés :** routine, entre points, respiration, concentration, reset
- **Organisation** : en match d'entraînement, appliquer la routine complète entre chaque point (respiration, replacement, consigne unique).
- **Critères de réussite** : routine appliquée à chaque point ; baisse des fautes en série.

#### [EXO-PRESSION] Jeux sous pression simulée
**Mots-clés :** pression, fin de manche, score imposé, 17-17, 3e manche
- **Organisation** : démarrer des manches à des scores serrés (par exemple 16-16 en 3×21 ou 12-12 en 3×15), jouer des points importants avec enjeu (punition légère ou bonus).
- **Objectifs** : garder son jeu, appliquer les règles personnelles (`[PROFIL-REGLES-PERSO]`).

### 9.6 Physique spécifique

#### [EXO-PHYS-INTERMITTENT] Intermittent spécifique
**Mots-clés :** intermittent, endurance, 30/30, shadow, répétition
- **Exemples** : 30 s de shadow à haute intensité / 30 s de récupération × 8 à 12 ; séquences de multivolants de 20 à 40 s avec récupération courte.
- **Critères de réussite** : maintenir la qualité de geste jusqu'à la fin de la série.

#### [EXO-PHYS-RENFO] Renforcement général orienté badminton
**Mots-clés :** renforcement, gainage, fentes, épaule, pliométrie, élastique
- **Exemples** : fentes avant et latérales, squat, montées sur banc, gainage frontal et latéral, rotations avec élastique, travail d'épaule avec élastique (rotation externe), petits sauts de réception. Séances de 20 à 40 min, 1 à 2 fois par semaine, progressivité obligatoire.

---

## 10. REPÈRES DE NIVEAU

### [NIV-CLASSEMENTS-FFBAD] Classements fédéraux français
**Mots-clés :** classement, FFBaD, NC, P12, P11, P10, D9, D8, D7, R6, R5, R4, N3, N2, N1
- Échelle (du plus faible au plus fort) : **NC → P12 → P11 → P10 → D9 → D8 → D7 → R6 → R5 → R4 → N3 → N2 → N1**.
- Le **classement** est établi par discipline (SH, SD, DH, DD, DX) et évolue selon des points acquis en compétition, selon les règles fédérales. **[À VÉRIFIER]** le mode de calcul et les dates de mise à jour (FFBaD).
- Le niveau **D9 / D8** correspond à un joueur de compétition départementale, avec une technique de base acquise et des schémas de jeu en cours de construction.

### [NIV-REPERES-D9-D8] Repères indicatifs pour un joueur D9 / D8
**Mots-clés :** niveau, D9, D8, repères, faiblesses typiques, priorités
> Ces repères sont des **tendances observées** d'après les pratiques d'entraînement, pas des normes officielles.
- **Points forts typiques** : mobilité acceptable, coups de fond de court, premiers schémas tactiques.
- **Faiblesses typiques** : consistance (fautes directes nombreuses), filet imprécis, retour de service peu construit, manque de lecture de l'adversaire, choix tactiques précipités sous pression, fatigue physique et mentale en 3e manche.
- **Leviers de progression à ce niveau** : réduire les fautes directes (marges), construire l'échange (3 temps), qualité des appuis, maîtrise du filet (tombé, lift), service-retour solide, routines mentales.
- **Ce qui fait passer un cap** : être **plus régulier** que son adversaire sur les volants neutres, et plus **lucide** dans le choix attaque / construction.

---

## 11. ANNEXES

### [ANNEXE-CHECK-AVANT-MATCH] Checklist avant match
**Mots-clés :** checklist, avant match, préparation, routine, matériel
- Sommeil suffisant la veille, repas équilibré 2 à 3 h avant, hydratation.
- Matériel : raquettes (2), cordages en état, chaussures, vêtements de rechange, grips, volants, boisson, collation.
- Échauffement complet (`[PHYS-ECHAUFFEMENT]`).
- Intention de jeu : 2 consignes maximum (par exemple « construire en 3 temps », « profond et large »).
- Informations sur l'adversaire (si connu) : profil, points forts, point faible.

### [ANNEXE-CHECK-PENDANT-MATCH] Checklist pendant le match
**Mots-clés :** checklist, pendant match, intervalle, ajustement, rythme
- Routine entre chaque point (respiration, replacement, consigne).
- Lire l'adversaire (`[TACT-LECTURE-ADVERSAIRE]`).
- À l'intervalle : 1 ou 2 points de focus, hydratation.
- Si frustration : règle des deux échanges.
- Si série encaissée : ralentir, schéma simple.

### [ANNEXE-CHECK-APRES-MATCH] Checklist après match
**Mots-clés :** checklist, après match, récupération, bilan, vidéo
- Récupération (hydratation, repas, étirements doux).
- Bilan à chaud (`[ANAL-RETOUR-MATCH]`).
- Relevé des statistiques ou de la vidéo dans les 48 h.
- 1 axe à travailler pour la prochaine séance.

### [ANNEXE-PRINCIPES-ANALYSTE] Rappels pour le skill d'analyse
**Mots-clés :** consignes, analyste, rappel, rigueur, source, incertitude
- Appuyer les analyses sur cette base ; **ne pas lui attribuer** d'affirmations absentes.
- Signaler les **limites** : peu de données, vidéo partielle, absence de contexte.
- Proposer **1 ou 2 axes** hiérarchisés, reliés à `[PROFIL-AXES-PRIORITAIRES]`.
- Donner des **alternatives** selon la réaction de l'adversaire.
- Relier chaque recommandation à un **exercice** (section 9) et à un **indicateur de suivi**.
- Pour la santé : orienter vers un professionnel, ne pas diagnostiquer.

### [ANNEXE-SOURCES] Sources et ressources à consulter pour compléter la base
**Mots-clés :** sources, ressources, FFBaD, BWF, règlement, formation, références
- **FFBaD** (Fédération française de badminton) : ffbad.org : règlement, classement, formation, ressources pédagogiques.
- **BWF** (Badminton World Federation) : bwfbadminton.com : Laws of Badminton, actualités sur le système de marquage 3×15.
- Pour compléter : ressources de formation fédérale (modules de formation, fiches pédagogiques), travaux de préparation physique en sports de raquette, littérature de psychologie du sport.
- Cette base n'est pas une reproduction de sources ; les passages **[À VÉRIFIER]** doivent être confrontés aux sources officielles avant décision importante.

### [ANNEXE-MAINTENANCE] Comment faire évoluer cette base
**Mots-clés :** maintenance, mise à jour, évolution, version, enrichir
- Ajouter une fiche : respecter le format `### [PREFIXE-SUJET] Titre`, une ligne `**Mots-clés :**` (5 à 10 mots, avec synonymes et termes anglais), puis le contenu structuré.
- Ne jamais changer un identifiant existant (les renvois y font référence). Si nécessaire, ajouter un alias dans les mots-clés.
- Mettre à jour `[PROFIL-SYNTHESE]` après chaque bilan significatif (changement de niveau, nouveaux chantiers).
- Ajouter dans la section 7 les statistiques de chaque match analysé, sous forme d'historique (voir `[ANAL-COMPARAISON]`).
- Vérifier régulièrement les passages **[À VÉRIFIER]**, en particulier `[REGLE-SCORE]` (passage au 3×15).
