from setuptools import setup, find_packages

# Configuration
NAME = "io4it"
VERSION = "4.0.36"

INSTALL_REQUIRES = [
    "torchvision",
    "torch",
    "pylatexenc",
    "docopt",
    "boto3",
    "opencv-python-headless",
    "docling>=2.94.0",
    "docling-core", 
    "pypandoc",
    "pypandoc-binary",
    "scikit-learn",
    "openai",
    "pip-system-certs",
    "docx2pdf",
    "msal",
    "exchangelib",
    "html2text",
    "ddgs",
    "CATEGORIT",
    # Versions minimales qui corrigent des failles connues (même liste que la distribution Windows de TigerODM)
    "cryptography>=48.0.1",
    "idna>=3.15",
    "pillow>=12.2.0",
    "pygments>=2.20.0",
    "pyjwt>=2.13.0",
    "requests>=2.33.0",
    "urllib3>=2.7.0",
]

AUTHOR = "TigerODM community"
AUTHOR_EMAIL = "TigerODM@institut-ia.com"
URL = "https://github.com/TigerODM/TigerODM"
DESCRIPTION = "TigerODM add-on for Orange Data Mining: document processing (Docling, Markdown, Office, PDF), email, S3, Excel, web search and API connectors."
LICENSE = "GPL-3.0-or-later"
KEYWORDS = ["orange3 add-on", "orange3", "orange-data-mining", "tigerodm", "docling", "pdf", "markdown", "document-processing", "email", "s3", "web-search", "no-code"]

PACKAGES = find_packages()
PACKAGES = [pack for pack in PACKAGES if "orangecontrib" in pack and "IO4IT" in pack]
PACKAGES.append("orangecontrib")

PACKAGE_DATA = {
    "orangecontrib.IO4IT.widgets": ["icons/*", "designer/*","../utils/config.json","../toolViews/*","../toolViews/designer/*"],
    "orangecontrib.IO4IT.utils": ["pst_extractor/*"]
}

ENTRY_POINTS = {
    "orange.widgets": (
        "IO4IT = orangecontrib.IO4IT.widgets",
        "AAIT - ALGORITHM = orangecontrib.ALGORITHM.widgets",
        "AAIT - API = orangecontrib.API.widgets",
        "AAIT - MODELS = orangecontrib.LLM_MODELS.widgets",
        "AAIT - LLM INTEGRATION = orangecontrib.LLM_INTEGRATION.widgets",
        "AAIT - TOOLBOX = orangecontrib.TOOLBOX.widgets",
    ),
}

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

setup(
    name=NAME,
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
