# 🏸 Badminton Super Coach — Notion to AI Skill

Ce projet synchronise automatiquement vos notes, exercices et schémas tactiques de badminton depuis **Notion** vers un fichier `output/skills.md` prêt à être utilisé dans **Claude** (Projects / Claude Code) et **Gemini** (Gems).

Le skill est à la fois coach et analyste : il peut analyser une situation de jeu, expliquer les choix possibles et proposer des axes de progression personnalisés, en plus de créer des séances d'entraînement. Il s'appuie prioritairement sur les connaissances synchronisées depuis Notion. Si elles ne suffisent pas, il recherche des sources fiables sur Internet lorsque l'outil utilisé le permet et les cite ; sinon, il signale cette limite et peut compléter prudemment avec ses connaissances générales. L'accès à Internet dépend de la plateforme et des outils activés : le fichier du skill ne l'active pas à lui seul.

Par exemple, décrivez une situation (« en double, je recule après mon service court et je subis le retour au filet »), votre niveau et vos contraintes. Le coach peut alors analyser vos options et suggérer des exercices et des critères pour mesurer vos progrès. Pour une vidéo, l'analyse dépend de la capacité de l'outil utilisé à accéder aux images ; sinon, décrivez la séquence. Le suivi d'une conversation à l'autre dépend de l'outil : transmettez à nouveau vos objectifs et résultats si nécessaire.

## 📁 Arborescence du projet

```text
badminton-coach-sync/
├── .github/
│   └── workflows/
│       └── sync-coach.yml   # Action GitHub pour mettre à jour le fichier en 1 clic
├── output/
│   └── skills.md            # Fichier généré (ignoré au début, créé à la 1ère synchro)
├── .env.example             # Modèle des variables d'environnement
├── .gitignore               # Fichiers exclus de Git (dont .env)
├── README.md                # Documentation
├── requirements.txt         # Dépendances Python
└── sync_coach.py            # Script principal d'extraction Notion -> Markdown
```

## 🚀 Installation & Utilisation

### 1. Configuration Notion
1. Créez une intégration sur [notion.so/my-integrations](https://www.notion.so/my-integrations) avec les droits de lecture (*Read content*).
2. Récupérez le **Secret Token** (`ntn_...`).
3. Sur votre page Notion principale "Badminton", cliquez sur `•••` > **Connexions** > ajoutez votre intégration.
4. Récupérez l'**ID de chaque page ou base de données** à synchroniser dans son URL (les 32 caractères à la fin de l'URL).

### 2. Utilisation en local
```bash
# Cloner le repo
git clone https://github.com/votre-user/badminton-coach-sync.git
cd badminton-coach-sync

# Créer l'environnement virtuel et installer les dépendances
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scripts\activate
pip install -r requirements.txt

# Configurer les secrets
cp .env.example .env
# -> Éditez .env avec votre NOTION_TOKEN et NOTION_PAGE_IDS (IDs séparés par des virgules)

# Lancer la génération à la demande
python sync_coach.py
```

### 3. Mise à jour à la demande directement depuis GitHub (Sans terminal)
Grâce au fichier `.github/workflows/sync-coach.yml` inclus :
1. Sur votre dépôt GitHub, allez dans **Settings > Secrets and variables > Actions**.
2. Ajoutez les secrets `NOTION_TOKEN` et `NOTION_PAGE_IDS`. Renseignez les IDs des pages ou bases de données à synchroniser dans `NOTION_PAGE_IDS`, séparés par des virgules.
3. Dès que vous modifiez vos notes dans Notion, allez dans l'onglet **Actions** de GitHub > **Update Badminton Coach Skill** > cliquez sur **Run workflow**.
4. Votre fichier `output/skills.md` est automatiquement mis à jour dans le dépôt !

## 🤖 Importer dans Claude ou Gemini
- **Claude Code :** Placez `skills.md` dans `.claude/skills/badminton-coach/SKILL.md`.
- **Claude.ai (Projects) :** Créez un projet "Coach Badminton" et ajoutez `output/skills.md` dans *Project Knowledge*.
- **Gemini (Gems) :** Créez un Gem "Coach Badminton" et importez `output/skills.md` dans ses fichiers de connaissances.
