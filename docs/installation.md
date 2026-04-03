# Guide d'installation

## Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de packages Python)

## Installation步骤

### 1. Préparer l'environnement

```bash
# Créer un environnement virtuel (recommandé)
python -m venv venv

# Activer l'environnement
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

### 2. Installer les dépendances

```bash
# Installation depuis requirements.txt
pip install -r requirements.txt

# Ou installation depuis pyproject.toml
pip install .

# Ou installation développement
pip install -e .
```

### 3. Vérifier l'installation

```bash
python -m src.cli --version
```

## Dépendances

| Package | Version | Description |
|---------|---------|-------------|
| opencv-python | >=4.5.0 | Traitement vidéo et images |
| Pillow | >=8.0.0 | Manipulation d'images |
| python-docx | >=0.8.0 | Lecture documents Word |

## Installation sur Windows

```bash
# Ouvrir PowerShell ou cmd
pip install opencv-python Pillow python-docx
```

## Installation sur macOS

```bash
# Avec Homebrew installé
brew install opencv

pip install Pillow python-docx
```

## Installation sur Linux (Ubuntu/Debian)

```bash
sudo apt-get update
sudo apt-get install python3-pip libopencv-dev python3-opencv
pip install Pillow python-docx
```

## Résolution des problèmes

### Erreur "Module not found"

Assurez-vous d'avoir激活 l'environnement virtuel et que les paquets sont bien installés:

```bash
pip list
```

### Erreur avec OpenCV

Essayez d'installer opencv-python-headless:

```bash
pip uninstall opencv-python
pip install opencv-python-headless
```

### Problèmes de permissions

Sur Linux/macOS:

```bash
sudo pip install -r requirements.txt
```
