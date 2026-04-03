# Docx to Video Converter

Convertissez les images d'un document Microsoft Word (.docx) en vidéo MP4.

## Installation

```bash
# Cloner ou télécharger le projet
pip install -r requirements.txt

# Ou installer avec pip
pip install .
```

## Utilisation

### Ligne de commande

```bash
# Utilisation basique
python -m src.cli document.docx -o video.mp4

# Avec options personnalisées
python -m src.cli document.docx -o video.mp4 --duration 3.0 --fps 24

# Garder les images extraites
python -m src.cli document.docx -o video.mp4 --keep-temp

# Mode détaillé
python -m src.cli document.docx -o video.mp4 -v
```

### Options

| Option | Description | Défaut |
|--------|-------------|--------|
| `-o, --output` | Fichier vidéo de sortie | `<nom_doc>.mp4` |
| `-d, --duration` | Durée par image (secondes) | 2.0 |
| `-f, --fps` | Images par seconde | 30 |
| `--keep-temp` | Garder les images extraites | False |
| `-v, --verbose` | Mode détaillé | False |

### En tant que module Python

```python
from src.extractor import extract_images
from src.video_generator import create_video

# Extraire les images
images = extract_images('document.docx')

# Créer la vidéo
create_video(images, 'video.mp4', duration=2.0, fps=30)
```

## Exemples

```bash
# Vidéo avec durée de 5 secondes par image
docx-to-video rapport.docx -o rapport.mp4 --duration 5

# Vidéo haute qualité (24 fps)
docx-to-video presentation.docx -o video.mp4 --fps 24

# Sortie dans un dossier spécifique
docx-to-video document.docx -o ./output/video.mp4
```

## Fonctionnalités

- Extraction automatique des images depuis .docx
- Support des formats: PNG, JPG, JPEG, BMP, TIFF, WEBP
- Génération vidéo MP4 (H.264)
- Résolution automatique basée sur les images sources
- Gestion des erreurs robuste
- Interface CLI intuitive

## Configuration

Vous pouvez modifier les paramètres par défaut dans le code ou utiliser les options CLI.

## Dépannage

**Aucune image extraite ?**
- Vérifiez que le document .docx contient des images
- Les images intégrées dans des shapes sont supportées

**Erreur de codec vidéo ?**
- Essayez avec `--fps 24` ou `--fps 15`

**Vidéo illisible ?**
- Utilisez VLC pour lire les vidéos
- Vérifiez que le codec H.264 est installé

## Licence

MIT License - Voir fichier LICENSE
