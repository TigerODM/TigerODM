"""Construit l'archive PyPI (sdist) d'un add-on de TigerODM : aait, io4it, img4it ou hlit.

    python pypi/construire.py aait

Le setup.py du paquet (pypi/<paquet>/setup.py) est copié à la racine du dépôt le temps de la construction, puis
retiré. L'archive est écrite dans pypi/dist/. La publication reste à faire à part :

    python -m twine upload pypi/dist/aait-<version>.tar.gz

Avant de construire, la version du setup.py est comparée à la dernière version publiée sur PyPI : PyPI refuse une
version déjà publiée ou plus ancienne.
"""
import json
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

PAQUETS = ("aait", "io4it", "img4it", "hlit")
ICI = Path(__file__).resolve().parent
RACINE = ICI.parent


def version_du_setup(setup_py):
    m = re.search(r'^VERSION\s*=\s*"([^"]+)"', setup_py.read_text(encoding="utf-8"), flags=re.M)
    if not m:
        sys.exit(f"VERSION introuvable dans {setup_py}")
    return m.group(1)


def version_sur_pypi(paquet):
    try:
        with urllib.request.urlopen(f"https://pypi.org/pypi/{paquet}/json", timeout=15) as r:
            return json.load(r)["info"]["version"]
    except Exception as e:  # pas de réseau : on construit quand même, en le signalant
        print(f"Attention : version publiée sur PyPI inconnue ({e}).")
        return None


def plus_recente(a, b):
    def cle(v):
        return [int(x) if x.isdigit() else x for x in re.split(r"[.\-]", v)]
    return cle(a) > cle(b)


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in PAQUETS:
        sys.exit(f"Usage : python pypi/construire.py <{'|'.join(PAQUETS)}>")
    paquet = sys.argv[1]
    source = ICI / paquet / "setup.py"
    cible = RACINE / "setup.py"

    version = version_du_setup(source)
    publiee = version_sur_pypi(paquet)
    print(f"{paquet} : version du setup.py {version}, dernière version sur PyPI {publiee or '?'}")
    if publiee and not plus_recente(version, publiee):
        sys.exit(f"Augmentez VERSION dans {source.relative_to(RACINE)} : PyPI a déjà la {publiee}.")

    if cible.exists():
        sys.exit("Un setup.py est déjà à la racine du dépôt : retirez-le avant de construire.")
    shutil.copyfile(source, cible)
    try:
        sortie = ICI / "dist"
        subprocess.run([sys.executable, "setup.py", "-q", "sdist", "--dist-dir", str(sortie)],
                       cwd=RACINE, check=True)
    finally:
        cible.unlink(missing_ok=True)
        for dossier in RACINE.glob("*.egg-info"):
            shutil.rmtree(dossier, ignore_errors=True)
        shutil.rmtree(RACINE / "build", ignore_errors=True)
    print(f"Archive prête : pypi/dist/{paquet}-{version}.tar.gz")


if __name__ == "__main__":
    main()
