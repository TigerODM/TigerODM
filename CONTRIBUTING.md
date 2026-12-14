# Contribuer à TigerODM / Contributing to TigerODM

*English below.*

## 🇫🇷 Français

Merci de votre intérêt pour TigerODM ! Le projet est porté par une communauté, soutenue par l'Institut Français d'Intelligence Artificielle. Toutes les contributions sont les bienvenues, pas seulement le code.

### Comment contribuer

- **Une question, un workflow à partager** : ouvrez une [Discussion](https://github.com/TigerODM/TigerODM/discussions).
- **Un bug** : ouvrez une [Issue](https://github.com/TigerODM/TigerODM/issues/new/choose) avec le modèle « Bug », en précisant votre système, votre version et les étapes pour le reproduire.
- **Une idée de fonctionnalité ou de widget** : ouvrez une Issue avec le modèle « Idée ».
- **Du code** : proposez une pull request (voir ci-dessous).
- **De la documentation, une traduction, un exemple** : une pull request aussi.

### Proposer une modification

1. Faites un fork du dépôt, puis créez une branche depuis `main` (`git checkout -b ma-modification`).
2. Faites vos modifications. Les widgets sont des extensions [Orange3](https://github.com/biolab/orange3) (Orange 3.40 ou plus récent), rangés dans `orangecontrib/<extension>/widgets/OW<Nom>.py`.
3. Lancez les tests : `pip install pytest` puis `pytest tests/`. Ils n'ont besoin ni d'Orange ni d'un modèle.
4. Ajoutez un test quand vous corrigez un bug ou ajoutez une fonction qui peut être testée sans modèle.
5. Ouvrez une pull request vers `main` en expliquant ce qui change et pourquoi.

### Règles

- Respectez le [code de conduite](CODE_OF_CONDUCT.md).
- Le code contribué est publié sous [GPL-3.0](LICENSE), comme le reste du projet.
- Pas de clé, mot de passe, donnée personnelle ni fichier de modèle (`.gguf`, `.safetensors`…) dans le dépôt.
- Une faille de sécurité ne se signale pas dans une Issue publique : voir [SECURITY.md](SECURITY.md).

## 🇬🇧 English

Thank you for your interest in TigerODM! The project is driven by a community, supported by the French Institute of Artificial Intelligence. All contributions are welcome, not only code.

### How to contribute

- **A question, a workflow to share**: open a [Discussion](https://github.com/TigerODM/TigerODM/discussions).
- **A bug**: open an [Issue](https://github.com/TigerODM/TigerODM/issues/new/choose) with the "Bug" template, giving your system, version and steps to reproduce.
- **A feature or widget idea**: open an Issue with the "Idea" template.
- **Code**: open a pull request (see below).
- **Documentation, translations, examples**: a pull request too.

### Submitting a change

1. Fork the repository and create a branch from `main` (`git checkout -b my-change`).
2. Make your changes. Widgets are [Orange3](https://github.com/biolab/orange3) add-ons (Orange 3.40 or later), located in `orangecontrib/<add-on>/widgets/OW<Name>.py`.
3. Run the tests: `pip install pytest`, then `pytest tests/`. They need neither Orange nor a model.
4. Add a test when you fix a bug or add a function that can be tested without a model.
5. Open a pull request against `main` explaining what changes and why.

### Rules

- Follow the [code of conduct](CODE_OF_CONDUCT.md).
- Contributed code is released under [GPL-3.0](LICENSE), like the rest of the project.
- No keys, passwords, personal data or model files (`.gguf`, `.safetensors`…) in the repository.
- Security issues must not be reported in a public Issue: see [SECURITY.md](SECURITY.md).
