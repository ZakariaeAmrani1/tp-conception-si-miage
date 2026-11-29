# tp-conception-si-miage

Prototype de modélisation d'une offre de formation universitaire (OF) en Python.

## Prérequis

- **Python 3.12** (ou supérieur)
- **Graphviz** (`dot`) pour la génération des diagrammes et `TRACE GRAPH`

## Installation

Créer et activer l'environnement virtuel, puis installer les dépendances :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Lancement

Depuis la racine du projet :

- **Mode interactif (REPL)** :
  ```powershell
  python -m src.main
  ```
- **Mode fichier** :
  ```powershell
  python -m src.main chemin\vers\commandes.txt
  ```

## Tests et qualité du code

- **Lancer tous les tests unitaires** :
  ```powershell
  python -m unittest discover -s tests -t . -v
  ```
- **Vérifier la conformité PEP 8 avec flake8** :
  ```powershell
  flake8 src tests
  ```

*(Si l'environnement virtuel n'est pas activé, préfixer par `.venv\Scripts\python.exe` ou `.venv\Scripts\flake8.exe`.)*

## Génération des diagrammes (Graphviz)

```powershell
dot -V

dot -Tpng docs/diagrams/use_cases.dot -o docs/diagrams/use_cases.png
dot -Tpng docs/diagrams/activite_commande.dot -o docs/diagrams/activite_commande.png
dot -Tpng docs/diagrams/activite_couverture.dot -o docs/diagrams/activite_couverture.png
dot -Tpng docs/diagrams/sequence_assign.dot -o docs/diagrams/sequence_assign.png
dot -Tpng docs/diagrams/sequence_create_ue.dot -o docs/diagrams/sequence_create_ue.png
dot -Tpng docs/diagrams/sequence_trace_graph.dot -o docs/diagrams/sequence_trace_graph.png

dot -Tpng docs/conception/classes_it1.dot -o docs/conception/classes_it1.png
dot -Tpng docs/conception/paquetages_it1.dot -o docs/conception/paquetages_it1.png
dot -Tpng docs/conception/objets_it1.dot -o docs/conception/objets_it1.png
```
