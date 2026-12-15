from setuptools import setup, find_packages

# Nom du package PyPI ('pip install NAME')
NAME = "aait"

# Version du package PyPI
VERSION = "6.1.3"  # la version doit être supérieure à la précédente sinon la publication sera refusée

# Facultatif / Adaptable à souhait
AUTHOR = "TigerODM community"
AUTHOR_EMAIL = "TigerODM@institut-ia.com"
URL = "https://github.com/TigerODM/TigerODM"
DESCRIPTION = "TigerODM add-on for Orange Data Mining: local LLMs (.gguf), embeddings, RAG, AI agents, translation, optimization and automation, 100% offline."
LICENSE = "GPL-3.0-or-later"

# 'orange3 add-on' permet de rendre l'addon téléchargeable via l'interface addons d'Orange
KEYWORDS = ["orange3 add-on", "orange3", "orange-data-mining", "tigerodm", "local-llm", "llm", "gguf", "rag", "embeddings", "ai-agents", "no-code", "offline-ai"]

# Tous les packages python existants dans le projet (avec un __ini__.py)
PACKAGES = find_packages()
PACKAGES = [pack for pack in PACKAGES if "AAIT" in pack]
PACKAGES.append("orangecontrib")
print(PACKAGES)



# Fichiers additionnels aux fichiers .py (comme les icons ou des .ows)
PACKAGE_DATA = {
    "orangecontrib.AAIT.widgets": ["icons/*", "designer/*"],
    "orangecontrib.AAIT.llm": ["resources/*"],
    "orangecontrib.AAIT.utils.tools": ["owcorpus_ok.txt"],
    "orangecontrib.AAIT.audit_widget": ["dataTests/*"],
}
# /!\ les noms de fichier 'orangecontrib.hkh_bot.widgets' doivent correspondre à l'arborescence

# Dépendances

INSTALL_REQUIRES = [
    "torch",
    "sentence-transformers",
    "sacremoses",
    "transformers",
    "sentencepiece",
    "optuna",
    "spacy",
    "markdown",
    "python-multipart>=0.0.31",
    "PyMuPDF",
    "chonkie[st, code, semantic]",
    "GPUtil",
    "unidecode",
    "python-docx",
    "psutil",
    "thefuzz",
    "beautifulsoup4",
    "rank_bm25",
    "json-repair",
    "gguf",
    "flaml",
    "lightgbm",
    "CATEGORIT==0.0.4",
    # Versions minimales qui corrigent des failles connues (même liste que la distribution Windows de TigerODM)
    "idna>=3.15",
    "pygments>=2.20.0",
    "requests>=2.33.0",
    "urllib3>=2.7.0",
]


# Spécifie le dossier contenant les widgets et le nom de section qu'aura l'addon sur Orange
ENTRY_POINTS = {
    "orange.widgets": (
        "Advanced Artificial Intelligence Tools = orangecontrib.AAIT.widgets",
        "AAIT - API = orangecontrib.API.widgets",
        "AAIT - MODELS = orangecontrib.LLM_MODELS.widgets",
        "AAIT - LLM INTEGRATION = orangecontrib.LLM_INTEGRATION.widgets",
        "AAIT - TOOLBOX = orangecontrib.TOOLBOX.widgets",
        "AAIT - ALGORITHM = orangecontrib.ALGORITHM.widgets",
        "AAIT - AGENTIC = orangecontrib.AGENTIC.widgets",
        "AAIT - META WIDGETS = orangecontrib.META_WIDGETS.widgets",
    )
}
# /!\ les noms de fichier 'orangecontrib.hkh_bot.widgets' doivent correspondre à l'arborescence

NAMESPACE_PACKAGES = ["orangecontrib"]

# --- Métadonnées affichées sur PyPI (projet TigerODM) ---
# Présentation : pypi/<paquet>/README.md du dépôt https://github.com/TigerODM/TigerODM, lue à la construction
# depuis le dépôt. Dans une archive déjà construite, elle est absente : la description courte la remplace.
from pathlib import Path
_PRESENTATION = Path(__file__).resolve().parent / "pypi" / NAME / "README.md"
LONG_DESCRIPTION = _PRESENTATION.read_text(encoding="utf-8") if _PRESENTATION.exists() else DESCRIPTION

PROJECT_URLS = {
    "Homepage": "https://www.tigerodm.com/",
    "Source": "https://github.com/TigerODM/TigerODM",
    "Issues": "https://github.com/TigerODM/TigerODM/issues",
    "Discussions": "https://github.com/TigerODM/TigerODM/discussions",
    "Download": "https://www.tigerodm.com/download.html",
    "Supported by": "https://www.institut-ia.org/tiger-odm/",
}

CLASSIFIERS = [
    "Environment :: Plugins",
    "Intended Audience :: Science/Research",
    "Intended Audience :: Developers",
    "Intended Audience :: End Users/Desktop",
    "Natural Language :: English",
    "Natural Language :: French",
    "Operating System :: Microsoft :: Windows",
    "Operating System :: MacOS",
    "Programming Language :: Python :: 3",
    "Topic :: Scientific/Engineering :: Artificial Intelligence",
    "Topic :: Scientific/Engineering :: Information Analysis",
]

setup(name=NAME,
      version=VERSION,
      author=AUTHOR,
      author_email=AUTHOR_EMAIL,
      url=URL,
      description=DESCRIPTION,
      license=LICENSE,
      keywords=KEYWORDS,
      packages=PACKAGES,
      package_data=PACKAGE_DATA,
      install_requires=INSTALL_REQUIRES,
      entry_points=ENTRY_POINTS,
      long_description=LONG_DESCRIPTION,
      long_description_content_type="text/markdown",
      project_urls=PROJECT_URLS,
      classifiers=CLASSIFIERS,
      namespace_packages=NAMESPACE_PACKAGES,
      )
