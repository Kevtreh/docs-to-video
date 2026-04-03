import os
import logging
import uuid
import cv2
import numpy as np
from pathlib import Path
from typing import List, Optional, Tuple

logger = logging.getLogger(__name__)

DEFAULT_DURATION = 2.0
DEFAULT_FPS = 30
SUPPORTED_FPS = [15, 24, 30, 60]


class VideoGenerator:
    """Generate MP4 video from a list of images."""

    def __init__(self):
        self.codecs = ['mp4v', 'avc1', 'XVID', 'MJPG']

    def create_video(
        self,
        images: List[str],
        output: str,
        duration: float = DEFAULT_DURATION,
        fps: int = DEFAULT_FPS,
        keep_temp: bool = False
    ) -> bool:
        """Create a video from a list of images.
        
        Args:
            images: List of paths to image files
            output: Output video file path
            duration: Duration per image in seconds
            fps: Frames per second
            keep_temp: Whether to keep temporary files
            
        Returns:
            True if successful, False otherwise
        """
        if not images:
            raise ValueError("Aucune image à convertir en vidéo")
        
        if fps not in SUPPORTED_FPS:
            logger.warning(f"FPS {fps} non supporté, utilisation de {DEFAULT_FPS}")
            fps = DEFAULT_FPS
        
        logger.info(f"Création de la vidéo: {output}")
        logger.info(f"Images: {len(images)}, Durée/Image: {duration}s, FPS: {fps}")
        
        temp_dir = os.path.join(os.path.dirname(output), f'video_temp_{uuid.uuid4().hex[:8]}')
        os.makedirs(temp_dir, exist_ok=True)
        
        try:
            target_width, target_height = self._calculate_target_resolution(images)
            logger.info(f"Résolution cible: {target_width}x{target_height}")
            
            processed_images = self._resize_images(images, temp_dir, target_width, target_height)
            
            if not self._write_video(processed_images, output, fps, duration):
                return False
            
            logger.info(f"Vidéo créée avec succès: {output}")
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors de la création de la vidéo: {e}")
            return False
            
        finally:
            if not keep_temp:
                self._cleanup_temp(temp_dir)

    def _calculate_target_resolution(self, images: List[str]) -> Tuple[int, int]:
        """Calculate target resolution based on largest image.
        
        Args:
            images: List of image paths
            
        Returns:
            (width, height) tuple
        """
        max_width = 0
        max_height = 0
        
        for img_path in images:
            try:
                img = cv2.imread(img_path)
                if img is not None:
                    h, w = img.shape[:2]
                    max_width = max(max_width, w)
                    max_height = max(max_height, h)
            except Exception as e:
                logger.warning(f"Impossible de lire l'image {img_path}: {e}")
        
        if max_width == 0 or max_height == 0:
            logger.warning("Aucune image lisible, utilisation résolution par défaut")
            return 1280, 720
        
        width = (max_width // 2) * 2
        height = (max_height // 2) * 2
        
        return width, height

    def _resize_images(
        self,
        images: List[str],
        temp_dir: str,
        target_width: int,
        target_height: int
    ) -> List[str]:
        """Resize all images to target resolution.
        
        Args:
            images: List of image paths
            temp_dir: Directory to save resized images
            target_width: Target width
            target_height: Target height
            
        Returns:
            List of paths to resized images
        """
        resized = []
        
        for i, img_path in enumerate(images):
            try:
                img = cv2.imread(img_path)
                if img is None:
                    logger.warning(f"Image illisible ignorée: {img_path}")
                    continue
                
                h, w = img.shape[:2]
                
                if w == target_width and h == target_height:
                    resized.append(img_path)
                    continue
                
                resized_img = cv2.resize(img, (target_width, target_height), interpolation=cv2.INTER_LANCZOS4)
                
                output_path = os.path.join(temp_dir, f'frame_{i:04d}.png')
                cv2.imwrite(output_path, resized_img)
                resized.append(output_path)
                
            except Exception as e:
                logger.warning(f"Erreur traitement {img_path}: {e}")
        
        return resized

    def _write_video(
        self,
        images: List[str],
        output: str,
        fps: int,
        duration: float
    ) -> bool:
        """Write video file from images.
        
        Args:
            images: List of image paths
            output: Output video path
            fps: Frames per second
            duration: Duration per image
            
        Returns:
            True if successful
        """
        if not images:
            raise ValueError("Aucune image à convertir")
        
        first_img = cv2.imread(images[0])
        if first_img is None:
            raise ValueError("Impossible de lire la première image")
        
        height, width = first_img.shape[:2]
        
        fourcc = None
        codec = None
        for c in self.codecs:
            fourcc = cv2.VideoWriter_fourcc(*c)
            codec = c
            break
        
        writer = cv2.VideoWriter(output, fourcc, fps, (width, height))
        
        if not writer.isOpened():
            raise RuntimeError(f"Impossible de créer la vidéo avec le codec {codec}")
        
        frames_per_image = int(fps * duration)
        
        try:
            for img_path in images:
                img = cv2.imread(img_path)
                if img is None:
                    continue
                
                for _ in range(frames_per_image):
                    writer.write(img)
                    
        finally:
            writer.release()
        
        return True

    def _cleanup_temp(self, temp_dir: str):
        """Remove temporary directory.
        
        Args:
            temp_dir: Directory to remove
        """
        try:
            import shutil
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
        except Exception as e:
            logger.warning(f"Impossible de nettoyer le répertoire temporaire: {e}")


def create_video(
    images: List[str],
    output: str,
    duration: float = DEFAULT_DURATION,
    fps: int = DEFAULT_FPS
) -> bool:
    """Convenience function to create a video.
    
    Args:
        images: List of image paths
        output: Output video path
        duration: Duration per image
        fps: Frames per second
        
    Returns:
        True if successful
    """
    generator = VideoGenerator()
    return generator.create_video(images, output, duration, fps)


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python -m src.video_generator <image_dir> <output_video>")
        sys.exit(1)
    
    image_dir = sys.argv[1]
    output = sys.argv[2]
    
    images = [os.path.join(image_dir, f) for f in os.listdir(image_dir) 
             if f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp'))]
    
    success = create_video(images, output)
    print(f"SUCCESS" if success else "FAILED")
