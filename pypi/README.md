# Publication des add-ons sur PyPI

Les quatre add-ons de TigerODM sont publiés sur PyPI sous les noms
[aait](https://pypi.org/project/aait/), [io4it](https://pypi.org/project/io4it/),
[img4it](https://pypi.org/project/img4it/) et [hlit](https://pypi.org/project/hlit/). Le gestionnaire d'add-ons
d'Orange les trouve grâce au mot-clé `orange3 add-on`.

```
pypi/
├── construire.py      construit l'archive d'un paquet dans pypi/dist/
├── aait/
│   ├── setup.py       version, dépendances, widgets, métadonnées PyPI
│   └── README.md      page de présentation affichée sur PyPI
├── io4it/  img4it/  hlit/   (même contenu)
└── dist/              archives construites (ignoré par git)
```

## Publier une nouvelle version

1. Dans `pypi/<paquet>/setup.py`, augmentez `VERSION`. PyPI refuse une version déjà publiée.
2. Construisez l'archive depuis la racine du dépôt :

   ```bash
   python pypi/construire.py aait
   ```

   Le script vérifie que la version est plus récente que celle de PyPI. Il copie le `setup.py` à la racine le temps
   de la construction, puis le retire.
3. Publiez :

   ```bash
   python -m twine upload pypi/dist/aait-<version>.tar.gz
   ```

4. Committez le `setup.py` modifié : le dépôt reste ainsi identique à ce qui est publié.

## Métadonnées

Chaque `setup.py` donne à PyPI une présentation (le `README.md` à côté), les liens vers tigerodm.com, le dépôt
GitHub, les Discussions et la page de l'Institut, la licence GPL-3.0-or-later et des mots-clés. Pour changer une
dépendance ou un widget, modifiez seulement `INSTALL_REQUIRES`, `PACKAGE_DATA` ou `ENTRY_POINTS`.
