# Plan de Création - Docx to Video Converter

## Stack Technique
- Python 3.8+
- OpenCV (génération vidéo)
- Pillow (traitement d'images)
- python-docx (lecture DOCX optionnelle)
- argparse (interface CLI)

---

## Structure du Projet

```
docs-to-video/
├── src/
│   ├── __init__.py
│   ├── extractor.py       # Extraction images depuis DOCX
│   ├── video_generator.py # Génération vidéo MP4
│   ├── cli.py             # Interface ligne de commande
│   └── utils.py           # Fonctions utilitaires
├── tests/
│   ├── test_extractor.py
│   └── test_video_generator.py
├── docs/
│   ├── installation.md
│   └── usage.md
├── examples/
│   └── sample.docx
├── pyproject.toml
├── setup.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## Phase 1 : Préparation & Structure (J1-J2)

### Tâches :
1. [ ] Créer répertoire `src/` avec `__init__.py`
2. [ ] Créer répertoire `tests/`
3. [ ] Créer répertoire `docs/`
4. [ ] Créer répertoire `examples/`
5. [ ] Créer `requirements.txt`
6. [ ] Créer `pyproject.toml`
7. [ ] Créer `setup.py`
8. [ ] Créer `.gitignore`
9. [ ] Créer `LICENSE` (MIT)
10. [ ] Mettre à jour `projet.txt` avec les améliorations

---

## Phase 2 : Extraction d'Images (J3-J5)

### Tâches :
1. [ ] **Créer `src/extractor.py`**
   - Méthode `extract_from_docx(docx_path: str) -> List[str]`
   - Extraire depuis `word/media/` via zipfile
   - Ajouter extraction depuis shapes/forms Word (drawingml)
   - Gérer noms dupliqués (suffixe `_1`, `_2`, etc.)
   - Logger l'ordre d'extraction

2. [ ] **Créer `src/utils.py`**
   - `validate_docx(path: str) -> bool`
   - `get_image_order(docx_path: str) -> List[str]`
   - `ensure_unique_filename(filename: str, existing: List[str]) -> str`

---

## Phase 3 : Génération Vidéo (J6-J8)

### Tâches :
1. [ ] **Créer `src/video_generator.py`**
   - Classe `VideoGenerator`
   - Méthode `create_video(images: List[str], output: str, duration: float, fps: int)`
   - Déterminer résolution commune (max width/height)
   - Resize automatique des images vers résolution cible
   - Support codec `mp4v` (XVID) avec fallback `avc1`
   - Configurable: durée par image (1-10s), FPS (15/24/30/60)

2. [ ] **Implémenter resize automatique**
   - Calculer max width/height parmi toutes les images
   - Redimensionner chaque image vers cette résolution
   - Conserver le ratio d'aspect avec padding si nécessaire

---

## Phase 4 : Interface CLI (J9-J10)

### Tâches :
1. [ ] **Créer `src/cli.py`**
   - Interface avec argparse
   - Arguments obligatoires: `--input`, `--output`
   - Arguments optionnels:
     - `--duration` (défaut: 2.0 secondes)
     - `--fps` (défaut: 30)
     - `--keep-temp` (garder images extraites)
     - `--verbose` (logs détaillés)
   - Messages d'erreur clairs et colorés

2. [ ] **Intégrer `src/__main__.py`**
   - Point d'entrée: `python -m src`

---

## Phase 5 : Gestion des Erreurs (J11-J12)

### Tâches :
1. [ ] **Validation entrée**
   - Vérifier existence du fichier .docx
   - Vérifier extension (.docx uniquement)
   - Détecter fichier corrompu (zipfile.BadZipFile)

2. [ ] **Gestion cas spéciaux**
   - Docx sans images: message d'erreur explicite
   - Images corrompues: skip + log warning + continuer
   - Erreur codec vidéo: fallback vers autre codec

3. [ ] **Logs détaillés**
   - Logger les étapes de traitement
   - Logger les images ignorées
   - Logger temps de traitement par étape

---

## Phase 6 : Tests & Documentation (J13-J17)

### Tâches :
1. [ ] **Créer tests unitaires**
   - `tests/test_extractor.py`
   - `tests/test_video_generator.py`
   - Couverture > 80%

2. [ ] **Créer documentation**
   - `README.md` (accroche + installation + usage)
   - `docs/installation.md` (détails)
   - `docs/usage.md` (exemples + options)

3. [ ] **Ajouter exemples**
   - Créer/monter un `.docx` de test dans `examples/`

---

## Phase 7 : Finalisation (J18-J20)

### Tâches :
1. [ ] **Tests d'intégration**
   - Tester avec tous les cas de la checklist
   - Tester sur Windows/macOS/Linux

2. [ ] **Corrections bugs**
   - Fixer les bugs identifiés

3. [ ] **Préparer livrables**
   - Archive ZIP complète
   - Nettoyer fichiers temporaires
   - Vérifier Code review

---

## Dépendances à Installer

```bash
pip install opencv-python>=4.5.0
pip install Pillow>=8.0.0
pip install python-docx>=0.8.0
```

---

## Ordre d'Exécution Suggéré

1. Phase 1: Structure du projet
2. Phase 2: Extraction d'images
3. Phase 3: Génération vidéo
4. Phase 4: Interface CLI
5. Phase 5: Gestion erreurs
6. Phase 6: Tests + Docs
7. Phase 7: Finalisation
