# 🏸 Badminton Super Coach — Plugin Claude

Plugin Claude Code qui met vos notes, exercices et schémas tactiques de badminton (synchronisés depuis **Notion**) au service de deux skills :

| Skill | Rôle |
|---|---|
| `badminton-coach` | **Coach** : conçoit des séances, des exercices et des plans de progression, répond aux questions techniques, tactiques, physiques et mentales. |
| `badminton-analyste` | **Analyste / expert** : analyse une situation de jeu, explique les options et leurs conséquences, identifie les axes de progression. |

Les deux skills s'appuient prioritairement sur `knowledge/connaissances.md` (généré depuis Notion). Si cela ne suffit pas, ils cherchent des sources fiables sur Internet quand l'outil le permet et les citent ; sinon ils signalent la limite. Le suivi d'une conversation à l'autre n'est pas conservé : retransmettez vos objectifs et résultats si nécessaire.

## 📁 Arborescence

```text
badminton-coach-sync/
├── .claude-plugin/
│   ├── plugin.json            # Manifeste du plugin
│   └── marketplace.json       # Permet d'installer le plugin depuis ce dépôt
├── skills/
│   ├── badminton-coach/SKILL.md
│   └── badminton-analyste/SKILL.md
├── knowledge/
│   └── connaissances.md       # Généré depuis Notion (ne pas éditer à la main)
├── .github/workflows/sync-coach.yml  # Mise à jour de la base en 1 clic
├── sync_coach.py              # Extraction Notion -> Markdown
├── tests/
├── .env.example
└── requirements.txt
```

## 🔌 Installation du plugin

Depuis Claude Code :

```text
/plugin marketplace add votre-user/badminton-coach-sync   # ou le chemin local du dépôt
/plugin install badminton-coach@badminton-coach-marketplace
```

Pour tester sans installer : `claude --plugin-dir /chemin/vers/badminton-coach-sync`.

Les skills s'invoquent automatiquement selon votre demande, ou explicitement : `/badminton-coach:badminton-coach` et `/badminton-coach:badminton-analyste`.

Exemple : « en double, je recule après mon service court et je subis le retour au filet » → analyse par l'analyste, puis séance proposée par le coach.

## 🔄 Synchronisation Notion

### 1. Configuration Notion
1. Créez une intégration sur [notion.so/my-integrations](https://www.notion.so/my-integrations) avec les droits de lecture (*Read content*).
2. Récupérez le **Secret Token** (`ntn_...`).
3. Sur votre page Notion principale "Badminton", cliquez sur `•••` > **Connexions** > ajoutez votre intégration.
4. Récupérez l'**ID de chaque page ou base de données** à synchroniser dans son URL (les 32 caractères à la fin de l'URL).

### 2. En local
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scriptsctivate
pip install -r requirements.txt

cp .env.example .env
# -> Éditez .env avec NOTION_TOKEN et NOTION_PAGE_IDS (IDs séparés par des virgules)

python sync_coach.py      # régénère knowledge/connaissances.md
```

### 3. Depuis GitHub (sans terminal)
1. Dans **Settings > Secrets and variables > Actions**, ajoutez `NOTION_TOKEN` et `NOTION_PAGE_IDS`.
2. Onglet **Actions** > **Update Badminton Coach Knowledge** > **Run workflow**.
3. `knowledge/connaissances.md` est mis à jour et commité ; mettez ensuite le plugin à jour (`/plugin update`).

## 🧪 Tests
```bash
python -m unittest discover -s tests
```
