# Guide d'utilisation

## Démarrage rapide

```bash
# Convertir un document DOCX en vidéo
python -m src.cli document.docx -o video.mp4
```

## Utilisation détaillée

### Options de base

```bash
python -m src.cli <fichier_docx> -o <fichier_video>
```

- `fichier_docx`: Chemin vers le document Word
- `fichier_video`: Chemin vers le fichier vidéo de sortie

### Options avancées

#### Durée par image

```bash
# 3 secondes par image
python -m src.cli document.docx -o video.mp4 --duration 3.0
```

La durée doit être comprise entre 1 et 10 secondes.

#### Images par seconde (FPS)

```bash
# 24 fps (cinéma)
python -m src.cli document.docx -o video.mp4 --fps 24

# 60 fps (haute qualité)
python -m src.cli document.docx -o video.mp4 --fps 60
```

Valeurs disponibles: 15, 24, 30, 60

#### Garder les images temporaires

```bash
python -m src.cli document.docx -o video.mp4 --keep-temp
```

Utile pour le débogage ou pour réutiliser les images extraites.

#### Mode détaillé

```bash
python -m src.cli document.docx -o video.mp4 -v
```

Affiche tous les messages de log pour le débogage.

## Exemples pratiques

### Exemple 1: Présentation simple

```bash
python -m src.cli presentation.docx -o presentation.mp4
```

Résultat: Vidéo de 2s par image à 30 fps

### Exemple 2: Diaporama lent

```bash
python -m src.cli rapport.docx -o rapport.mp4 --duration 5.0 --fps 15
```

Résultat: Vidéo de 5s par image à 15 fps (fichier plus petit)

### Exemple 3: Sortie personnalisée

```bash
python -m src.cli doc.docx \
  --output ./videos/mon_diaporama.mp4 \
  --duration 2.5 \
  --fps 24 \
  --keep-temp
```

## Utilisation programmeur

### Extraction d'images uniquement

```python
from src.extractor import extract_images

images = extract_images('document.docx')
print(f"Nombre d'images: {len(images)}")
for img in images:
    print(f"  - {img}")
```

### Génération vidéo uniquement

```python
from src.video_generator import create_video

success = create_video(
    images=['img1.png', 'img2.png', 'img3.png'],
    output='video.mp4',
    duration=2.0,
    fps=30
)
```

### Pipeline complet

```python
from src.extractor import extract_images
from src.video_generator import create_video
from src.utils import validate_docx

# Validation
valid, error = validate_docx('document.docx')
if not valid:
    print(f"Erreur: {error}")
    exit(1)

# Extraction
images = extract_images('document.docx')

# Création vidéo
create_video(images, 'video.mp4')
```

## Formats supportés

### Entrée
- .docx (Microsoft Word 2007+)

### Images extraites
- PNG, JPG, JPEG, BMP, TIFF, WEBP

### Sortie
- MP4 (codec H.264/AVC)

## Limites

- Durée max: 10 secondes par image
- Pas de limite sur le nombre d'images
- Résolution: adaptée à la plus grande image source
