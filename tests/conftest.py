# Permet à pytest d'importer les modules à la racine du projet
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
