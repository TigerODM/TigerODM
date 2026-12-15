<p align="center">
  <img src="orangecontrib/HLIT/widgets/icons/tiger.png" alt="TigerODM logo" width="128"><br>
  <b>TigerODM</b><br>
  <b>Open-source, local and no-code generative AI platform • Plateforme d'IA générative open source, locale et no-code</b>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: GPL-3.0" src="https://img.shields.io/badge/license-GPL--3.0-blue"></a>
  <img alt="125 widgets" src="https://img.shields.io/badge/widgets-125-orange">
  <img alt="Windows | macOS" src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS-lightgrey">
  <img alt="100% offline" src="https://img.shields.io/badge/runs-100%25%20offline-green">
  <a href="https://orangedatamining.com/"><img alt="Based on Orange Data Mining" src="https://img.shields.io/badge/based%20on-Orange%20Data%20Mining-ff7f0e"></a>
</p>

<p align="center">
  <a href="https://www.tigerodm.com/">Site officiel / Website</a> •
  <a href="https://www.tigerodm.com/download.html">Téléchargement / Download</a> •
  <a href="https://www.tigerodm.com/widgets.html">Widgets</a> •
  <a href="https://www.tigerodm.com/tigerchat.html">TigerChat</a> •
  <a href="https://github.com/TigerODM/TigerODM/discussions">Discussions</a> •
  <a href="https://www.institut-ia.org/tiger-odm/">Entreprises / Enterprise</a>
</p>

**TigerODM** est une plateforme open source (GPL-3.0) d'IA générative locale et no-code, dérivée d'Orange Data Mining, développée par une communauté soutenue par l'Institut Français d'Intelligence Artificielle.

**TigerODM** is an open-source (GPL-3.0), local, no-code generative AI platform derived from Orange Data Mining, developed by a community supported by the French Institute of Artificial Intelligence (Institut IA).

- [🇫🇷 Français](#-français)
- [🇬🇧 English](#-english)

---

# 🇫🇷 Français

## En bref

| | |
|---|---|
| **Ce que c'est** | Une plateforme no-code pour construire des outils d'IA générative (chat, RAG, agents, traitement de documents) en reliant des widgets par glisser-déposer |
| **Où ça tourne** | Sur votre ordinateur, entièrement hors ligne : aucun cloud, aucune donnée qui sort |
| **Matériel** | Processeur seul, ou n'importe quelle carte graphique (AMD, Intel, NVIDIA) grâce à Vulkan |
| **Modèles** | LLM et modèles de vision locaux au format `.gguf` (Qwen, Mistral, Llama, Gemma, Falcon, Solar…) |
| **Widgets** | 125, en plus de ceux d'Orange Data Mining |
| **Systèmes** | Windows et macOS (version portable, sans droits administrateur) |
| **Licence** | GNU GPL v3.0 : gratuit, utilisable commercialement, code source ouvert |
| **Porté par** | Une communauté de contributeurs, soutenue par l'[Institut Français d'Intelligence Artificielle](https://www.institut-ia.org/) |

## Une base académique éprouvée, complétée pour l'entreprise

TigerODM est dérivée d'[Orange Data Mining](https://orangedatamining.com/), la plateforme open source d'analyse de données développée depuis plus de vingt ans à l'Université de Ljubljana. Elle en reprend le principe : des widgets que l'on relie par glisser-déposer pour construire des traitements, sans écrire de code. Les widgets de TigerODM sont des extensions Orange (Orange 3.40 ou plus récent) : ils s'utilisent avec les widgets et extensions d'Orange.

TigerODM y ajoute ce qu'il faut pour utiliser l'IA générative en entreprise :

- **IA générative locale** : LLM et modèles de vision au format `.gguf`, exécutés sur la machine, sur processeur ou sur n'importe quelle carte graphique grâce à Vulkan.
- **Travail sur les documents de l'entreprise** : conversion de PDF, Word, PowerPoint et Excel en Markdown (Docling), OCR, découpage, embeddings, reranking, RAG, classification et extraction d'informations.
- **Connexion au système d'information** : messageries (lecture et envoi de mails), stockage S3, Excel, recherche web, API en entrée et en sortie, et connecteurs vers les ERP, CRM, MES, GED et PLM.
- **Agents et automatisation** : agents IA multimodaux, boucles, déclencheurs et chaînes de traitement qui tournent sans intervention.
- **Fonctionnement hors ligne** : aucune connexion extérieure n'est nécessaire et aucune donnée ne quitte la machine, ce qui permet de traiter des données sensibles (RH, qualité, achats) dans le respect du RGPD.
- **Pas de facturation au token** : les modèles tournent en local, le coût ne dépend pas du volume traité.

Orange reste un outil de référence pour l'analyse de données et l'apprentissage automatique. TigerODM en fait une plateforme d'IA générative souveraine, prête pour les données et les outils de l'entreprise.

## Comparaison avec d'autres outils

Comparaison factuelle au 14/12/2026. Chaque outil a ses points forts : choisissez selon votre besoin.

| | **TigerODM** | Ollama + Open WebUI | AnythingLLM | Flowise / n8n | Orange Data Mining |
|---|---|---|---|---|---|
| Construction visuelle de traitements (no-code) | ✅ widgets | ❌ (interface de chat) | ⚠️ partielle (flux d'agents) | ✅ | ✅ widgets |
| Moteur de LLM local intégré | ✅ `.gguf`, Vulkan | ✅ | ✅ | ❌ (à brancher, ex. Ollama) | ❌ |
| 100 % hors ligne | ✅ | ✅ | ✅ | ⚠️ si auto-hébergé avec un LLM local | ✅ |
| Interface de chat pour les utilisateurs | ✅ TigerChat | ✅ | ✅ | ⚠️ widget de chat | ❌ |
| RAG sur documents | ✅ | ✅ | ✅ | ✅ | ❌ |
| Analyse de données et apprentissage automatique classiques | ✅ (Orange) | ❌ | ❌ | ❌ | ✅ |
| Installation | Archive portable, sans droits admin | Installateur + Docker ou pip | Installateur de bureau | Docker ou npm | Installateur |
| Usage multi-utilisateurs sur serveur | ✅ TigerChat (open source), ou la [Box IA](https://www.institut-ia.org/box-ia/) : serveur clé en main, matériel et logiciel intégrés | ✅ | ✅ (version Docker) | ✅ | ❌ |
| Licence | GPL-3.0 | MIT + licence Open WebUI | MIT | Apache-2.0 / Sustainable Use License | GPL-3.0 |

## Installation

### Windows

1. Téléchargez [`TigerODM.zip`](https://tigerodmrepo.com/public/data/TigerODM.zip) (14,7 Go) depuis la [page de téléchargement](https://www.tigerodm.com/download.html).
   Ordinateur portable de 8 Go de mémoire ou plus, avec ou sans carte graphique : prenez la version **Lite**, [`TigerODMLite.zip`](https://www.tigerodmrepo.com/public/data/TigerODMLite.zip) (5,5 Go).
2. Créez le dossier `C:\IA`.
3. Décompressez l'archive dans `C:\IA`, et vérifiez que l'installation se trouve bien dans `C:\IA\TigerODM`.
4. Lancez **TigerODM** (la plateforme) ou **TigerChat** (le chat) avec leurs raccourcis.

Aucun droit administrateur n'est nécessaire. Les instructions détaillées sont dans le fichier `README.txt` de l'archive.

### macOS

Téléchargez `TigerODM_Mac.dmg` (ou la version Lite) depuis la [page de téléchargement](https://www.tigerodm.com/download.html), ouvrez-le et suivez les instructions.

### Depuis les sources (développeurs)

Les widgets de ce dépôt sont des extensions [Orange3](https://github.com/biolab/orange3) (Orange 3.40 ou plus récent), dans `orangecontrib/` :

| Dossier | Widgets | Contenu |
|---|---|---|
| `orangecontrib/AAIT` | 82 | LLM locaux, embeddings, RAG, agents, traduction, optimisation, automatisation |
| `orangecontrib/IO4IT` | 25 | Documents (Docling, Markdown, Office, PDF), mails, S3, Excel, recherche web, API |
| `orangecontrib/IMG4IT` | 11 | Image : OCR, embeddings, détection d'anomalies, détection de formes |
| `orangecontrib/HLIT` | 7 | Interfaces et serveur distant, agent IA |

## Exemples d'usage

- Construire des agents IA multimodaux intégrés au système d'information
- Générer des rapports qualité à partir des données d'un MES ou d'un ERP
- Résumer des dossiers RH confidentiels sans exposer aucune donnée
- Proposer des réponses aux mails entrants
- Créer un assistant d'achat relié à un ERP local
- Classer, extraire et interroger (RAG) des documents sensibles
- Modéliser des systèmes complexes à nombreux paramètres

## Questions fréquentes

**Comment utiliser un LLM en local sans savoir coder ?**
Installez TigerODM, puis reliez un widget de modèle (par exemple « Qwen Instruct 7B Q4 ») à un widget « Query LLM » ou « Converse LLM ». Tout se fait par glisser-déposer, sans ligne de code ni connexion internet.

**Faut-il une carte graphique ?**
Non. TigerODM fonctionne sur processeur seul. Une carte graphique, de n'importe quelle marque (AMD, Intel, NVIDIA), accélère les traitements grâce à Vulkan.

**Mes données quittent-elles mon ordinateur ?**
Non. Les modèles tournent en local. Seuls les widgets que vous choisissez d'utiliser pour appeler un service extérieur (API, recherche web, S3) se connectent à l'extérieur.

**Quelle différence avec Orange Data Mining ?**
TigerODM est construit sur Orange et reste compatible avec lui. Il ajoute 125 widgets pour l'IA générative, les documents, les agents et les connecteurs d'entreprise.

**Puis-je l'utiliser commercialement ?**
Oui. La licence GPL-3.0 permet l'usage commercial. Si vous redistribuez une version modifiée, elle doit rester sous GPL-3.0, avec son code source.

**Comment déployer TigerODM pour toute une entreprise ?**
L'Institut Français d'Intelligence Artificielle propose un serveur clé en main, la [Box IA](https://www.institut-ia.org/box-ia/), ainsi que la formation et la connexion au système d'information : voir [TigerODM en entreprise](https://www.institut-ia.org/tiger-odm/).

## Écosystème, documentation et déploiement en entreprise

- **Site officiel et téléchargements** : [tigerodm.com](https://www.tigerodm.com/), [téléchargement](https://www.tigerodm.com/download.html)
- **Catalogue des widgets** : [tigerodm.com/widgets.html](https://www.tigerodm.com/widgets.html)
- **TigerChat**, le chat et RAG local construit avec TigerODM : [tigerodm.com/tigerchat.html](https://www.tigerodm.com/tigerchat.html)
- **Déploiement en entreprise** (Box IA, formation, connecteurs au système d'information), par l'Institut IA : [institut-ia.org/box-ia](https://www.institut-ia.org/box-ia/), [institut-ia.org/tiger-odm](https://www.institut-ia.org/tiger-odm/)
- **Guide : serveur IA local pour PME** : [institut-ia.org/ressources/serveur-ia-local-pme](https://www.institut-ia.org/ressources/serveur-ia-local-pme/)

## Contribuer

TigerODM est un projet communautaire, et les contributions sont les bienvenues : code, nouveaux widgets, tests, documentation, traductions, retours d'usage.

- Lisez le [guide de contribution](CONTRIBUTING.md) et le [code de conduite](CODE_OF_CONDUCT.md).
- Posez vos questions et partagez vos workflows dans les [Discussions](https://github.com/TigerODM/TigerODM/discussions).
- Signalez un bug ou proposez une idée dans les [Issues](https://github.com/TigerODM/TigerODM/issues).
- Faille de sécurité : voir [SECURITY.md](SECURITY.md).

Merci à [tous les contributeurs](https://github.com/TigerODM/TigerODM/graphs/contributors).

## Licence et citation

TigerODM est distribué sous licence [GNU General Public License v3.0](LICENSE). Il est dérivé d'Orange Data Mining (GPL-3.0), voir [NOTICE](NOTICE). Pour citer TigerODM dans un travail de recherche, utilisez le bouton « Cite this repository » de GitHub ([CITATION.cff](CITATION.cff)).

---

# 🇬🇧 English

## At a glance

| | |
|---|---|
| **What it is** | A no-code platform to build generative AI tools (chat, RAG, agents, document processing) by connecting drag-and-drop widgets |
| **Where it runs** | On your own computer, fully offline: no cloud, no data leaving the machine |
| **Hardware** | CPU only, or any GPU (AMD, Intel, NVIDIA) through Vulkan |
| **Models** | Local LLMs and vision models in `.gguf` format (Qwen, Mistral, Llama, Gemma, Falcon, Solar…) |
| **Widgets** | 125, on top of Orange Data Mining's own |
| **Systems** | Windows and macOS (portable version, no administrator rights needed) |
| **License** | GNU GPL v3.0: free, commercial use allowed, open source code |
| **Backed by** | A community of contributors, supported by the [French Institute of Artificial Intelligence](https://www.institut-ia.org/) (Institut IA) |

## A proven academic foundation, extended for the enterprise

TigerODM is derived from [Orange Data Mining](https://orangedatamining.com/), the open-source data analysis platform developed for over twenty years at the University of Ljubljana. It keeps Orange's approach: widgets connected by drag-and-drop to build workflows, with no code to write. TigerODM's widgets are Orange add-ons (Orange 3.40 or later): they work together with Orange's own widgets and add-ons.

TigerODM adds what is needed to use generative AI in a business setting:

- **Local generative AI**: `.gguf` LLMs and vision models running on the machine, on the CPU or on any GPU through Vulkan.
- **Working with company documents**: PDF, Word, PowerPoint and Excel to Markdown (Docling), OCR, chunking, embeddings, reranking, RAG, classification and information extraction.
- **Connection to information systems**: email (read and send), S3 storage, Excel, web search, input and output APIs, and connectors to ERP, CRM, MES, DMS and PLM.
- **Agents and automation**: multimodal AI agents, loops, triggers and unattended processing pipelines.
- **Offline operation**: no outside connection required and no data leaves the machine, so sensitive data (HR, quality, purchasing) can be processed in compliance with the GDPR.
- **No per-token billing**: models run locally, so cost does not depend on volume.

Orange remains a reference tool for data analysis and machine learning. TigerODM turns it into a sovereign generative AI platform, ready for business data and tools.

## Comparison with other tools

Factual comparison as of 2026-12-14. Each tool has its strengths: choose according to your needs.

| | **TigerODM** | Ollama + Open WebUI | AnythingLLM | Flowise / n8n | Orange Data Mining |
|---|---|---|---|---|---|
| Visual workflow building (no-code) | ✅ widgets | ❌ (chat interface) | ⚠️ partial (agent flows) | ✅ | ✅ widgets |
| Built-in local LLM engine | ✅ `.gguf`, Vulkan | ✅ | ✅ | ❌ (plug one in, e.g. Ollama) | ❌ |
| 100% offline | ✅ | ✅ | ✅ | ⚠️ if self-hosted with a local LLM | ✅ |
| Chat interface for end users | ✅ TigerChat | ✅ | ✅ | ⚠️ chat widget | ❌ |
| RAG on documents | ✅ | ✅ | ✅ | ✅ | ❌ |
| Classic data analysis and machine learning | ✅ (Orange) | ❌ | ❌ | ❌ | ✅ |
| Installation | Portable archive, no admin rights | Installer + Docker or pip | Desktop installer | Docker or npm | Installer |
| Multi-user server use | ✅ TigerChat (open source), or the [Box IA](https://www.institut-ia.org/box-ia/): turnkey server, integrated hardware and software | ✅ | ✅ (Docker version) | ✅ | ❌ |
| License | GPL-3.0 | MIT + Open WebUI License | MIT | Apache-2.0 / Sustainable Use License | GPL-3.0 |

## Installation

### Windows

1. Download [`TigerODM.zip`](https://tigerodmrepo.com/public/data/TigerODM.zip) (14.7 GB) from the [download page](https://www.tigerodm.com/download.html).
   Laptop with 8 GB of memory or more, with or without a GPU: take the **Lite** version, [`TigerODMLite.zip`](https://www.tigerodmrepo.com/public/data/TigerODMLite.zip) (5.5 GB).
2. Create the folder `C:\IA`.
3. Unzip the archive into `C:\IA`, and check that the installation is in `C:\IA\TigerODM`.
4. Start **TigerODM** (the platform) or **TigerChat** (the chat) from their shortcuts.

No administrator rights are needed. Detailed instructions are in the archive's `README.txt`.

### macOS

Download `TigerODM_Mac.dmg` (or the Lite version) from the [download page](https://www.tigerodm.com/download.html), open it and follow the instructions.

### From source (developers)

The widgets in this repository are [Orange3](https://github.com/biolab/orange3) add-ons (Orange 3.40 or later), in `orangecontrib/`:

| Folder | Widgets | Content |
|---|---|---|
| `orangecontrib/AAIT` | 82 | Local LLMs, embeddings, RAG, agents, translation, optimization, automation |
| `orangecontrib/IO4IT` | 25 | Documents (Docling, Markdown, Office, PDF), email, S3, Excel, web search, APIs |
| `orangecontrib/IMG4IT` | 11 | Images: OCR, embeddings, anomaly detection, shape detection |
| `orangecontrib/HLIT` | 7 | Interfaces and remote server, AI agent |

## Use cases

- Build multimodal AI agents integrated into the information system
- Generate quality reports from MES or ERP data
- Summarize confidential HR files without exposing any data
- Suggest replies to incoming emails
- Create a purchasing assistant connected to a local ERP
- Classify, extract and query (RAG) sensitive documents
- Model complex multi-parameter systems

## FAQ

**How can I use a local LLM without coding?**
Install TigerODM, then connect a model widget (for example "Qwen Instruct 7B Q4") to a "Query LLM" or "Converse LLM" widget. Everything is drag-and-drop, with no code and no internet connection.

**Do I need a GPU?**
No. TigerODM runs on CPU only. A GPU of any brand (AMD, Intel, NVIDIA) speeds things up through Vulkan.

**Does my data leave my computer?**
No. Models run locally. Only the widgets you choose to use for calling an outside service (API, web search, S3) connect to the outside.

**How is it different from Orange Data Mining?**
TigerODM is built on Orange and stays compatible with it. It adds 125 widgets for generative AI, documents, agents and enterprise connectors.

**Can I use it commercially?**
Yes. The GPL-3.0 license allows commercial use. If you redistribute a modified version, it must stay under GPL-3.0, with its source code.

**How can I deploy TigerODM across a company?**
The French Institute of Artificial Intelligence offers a turnkey server, the [Box IA](https://www.institut-ia.org/box-ia/), along with training and integration with your information system: see [TigerODM for enterprises](https://www.institut-ia.org/tiger-odm/).

## Ecosystem, documentation and enterprise deployment

- **Website and downloads**: [tigerodm.com](https://www.tigerodm.com/), [download](https://www.tigerodm.com/download.html)
- **Widget catalog**: [tigerodm.com/widgets.html](https://www.tigerodm.com/widgets.html)
- **TigerChat**, the local chat and RAG app built with TigerODM: [tigerodm.com/tigerchat.html](https://www.tigerodm.com/tigerchat.html)
- **Enterprise deployment** (Box IA, training, information system connectors), by Institut IA: [institut-ia.org/box-ia](https://www.institut-ia.org/box-ia/), [institut-ia.org/tiger-odm](https://www.institut-ia.org/tiger-odm/)
- **Guide: local AI server for SMEs** (French): [institut-ia.org/ressources/serveur-ia-local-pme](https://www.institut-ia.org/ressources/serveur-ia-local-pme/)

## Contributing

TigerODM is a community project, and contributions are welcome: code, new widgets, tests, documentation, translations, feedback.

- Read the [contribution guide](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md).
- Ask questions and share your workflows in [Discussions](https://github.com/TigerODM/TigerODM/discussions).
- Report a bug or suggest an idea in [Issues](https://github.com/TigerODM/TigerODM/issues).
- Security issue: see [SECURITY.md](SECURITY.md).

Thanks to [all contributors](https://github.com/TigerODM/TigerODM/graphs/contributors).

## License and citation

TigerODM is distributed under the [GNU General Public License v3.0](LICENSE). It is derived from Orange Data Mining (GPL-3.0), see [NOTICE](NOTICE). To cite TigerODM in research, use GitHub's "Cite this repository" button ([CITATION.cff](CITATION.cff)).
