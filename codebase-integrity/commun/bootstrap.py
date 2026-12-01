"""Chemins partagés par les outils et leurs tests ; aucune écriture ni dépendance applicative."""
from pathlib import Path
import sys

FILE = Path(__file__).resolve()
REPO_ROOT = next((parent for parent in FILE.parents if (parent / 'codebase-integrity').is_dir()), Path.cwd())

def configure_imports():
    for path in sorted((REPO_ROOT / 'codebase-integrity/domaines').glob('*/scripts')):
        if path.is_dir():
            sys.path.insert(0, str(path))
