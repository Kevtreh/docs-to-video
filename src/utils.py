import os
import zipfile
import logging
from typing import List, Optional

logger = logging.getLogger(__name__)


def validate_docx(path: str) -> tuple[bool, str]:
    """Validate a DOCX file.
    
    Args:
        path: Path to the DOCX file
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not os.path.exists(path):
        return False, f"Fichier non trouvé: {path}"
    
    if not path.lower().endswith('.docx'):
        return False, "Le fichier doit être au format .docx"
    
    try:
        with zipfile.ZipFile(path, 'r') as docx:
            if 'word/document.xml' not in docx.namelist():
                return False, "Format DOCX invalide: document.xml manquant"
    except zipfile.BadZipFile:
        return False, "Fichier DOCX corrompu"
    except Exception as e:
        return False, f"Erreur de lecture: {e}"
    
    return True, ""


def get_image_count(docx_path: str) -> int:
    """Count images in a DOCX file without extracting.
    
    Args:
        docx_path: Path to DOCX file
        
    Returns:
        Number of images found
    """
    count = 0
    media_ns = 'word/media'
    supported = {'.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.tif', '.webp'}
    
    try:
        with zipfile.ZipFile(docx_path, 'r') as docx:
            for name in docx.namelist():
                if name.startswith(media_ns):
                    ext = os.path.splitext(name)[1].lower()
                    if ext in supported:
                        count += 1
    except Exception as e:
        logger.warning(f"Impossible de compter les images: {e}")
    
    return count


def ensure_dir(path: str) -> bool:
    """Ensure a directory exists.
    
    Args:
        path: Directory path
        
    Returns:
        True if directory exists or was created
    """
    try:
        os.makedirs(path, exist_ok=True)
        return True
    except Exception as e:
        logger.error(f"Impossible de créer le répertoire {path}: {e}")
        return False


def get_file_size(path: str) -> str:
    """Get human-readable file size.
    
    Args:
        path: File path
        
    Returns:
        Size string (e.g., "1.5 MB")
    """
    try:
        size = os.path.getsize(path)
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
    except Exception:
        return "Inconnu"
