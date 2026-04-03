import os
import sys
import argparse
import logging
import tempfile
from pathlib import Path

from src.extractor import ImageExtractor
from src.video_generator import VideoGenerator


def setup_logging(verbose: bool = False):
    """Configure logging."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )


def main():
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        prog='docx-to-video',
        description='Convertir les images dun document DOCX en vidéo MP4',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Exemples dutilisation:
  docx-to-video document.docx -o video.mp4
  docx-to-video document.docx -o video.mp4 --duration 3.0 --fps 24
  docx-to-video document.docx --keep-temp -v
        '''
    )
    
    parser.add_argument(
        'input',
        nargs='?',
        help='Fichier DOCX source'
    )
    
    parser.add_argument(
        '-o', '--output',
        default=None,
        help='Fichier vidéo de sortie (défaut: <nom>.mp4)'
    )
    
    parser.add_argument(
        '-d', '--duration',
        type=float,
        default=2.0,
        metavar='SEC',
        help='Durée daffichage par image en secondes (défaut: 2.0)'
    )
    
    parser.add_argument(
        '-f', '--fps',
        type=int,
        default=30,
        metavar='FPS',
        help=f'Images par seconde (défaut: 30, options: 15, 24, 30, 60)'
    )
    
    parser.add_argument(
        '--keep-temp',
        action='store_true',
        help='Garder les images extraites après traitement'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Mode détaillé (afficher tous les logs)'
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version='docx-to-video 1.0.0'
    )
    
    args = parser.parse_args()
    
    setup_logging(args.verbose)
    logger = logging.getLogger(__name__)
    
    if args.input is None:
        parser.print_help()
        sys.exit(1)
    
    input_file = args.input
    
    if not os.path.exists(input_file):
        logger.error(f"Fichier non trouvé: {input_file}")
        sys.exit(1)
    
    if not input_file.lower().endswith('.docx'):
        logger.error(f"Le fichier doit être au format .docx")
        sys.exit(1)
    
    if args.duration < 1 or args.duration > 10:
        logger.error("La durée doit être entre 1 et 10 secondes")
        sys.exit(1)
    
    if args.fps not in [15, 24, 30, 60]:
        logger.error("FPS doit être: 15, 24, 30 ou 60")
        sys.exit(1)
    
    output_file = args.output
    if output_file is None:
        base_name = os.path.splitext(os.path.basename(input_file))[0]
        output_file = f"{base_name}.mp4"
    
    if not output_file.lower().endswith('.mp4'):
        output_file += '.mp4'
    
    temp_dir = tempfile.mkdtemp(prefix='docx_to_video_')
    
    try:
        logger.info(f"Extraction des images depuis: {input_file}")
        
        extractor = ImageExtractor(temp_dir)
        images = extractor.extract_from_docx(input_file)
        
        if not images:
            logger.error("Aucune image trouvée dans le document DOCX")
            sys.exit(1)
        
        logger.info(f"Nombre dimages extraites: {len(images)}")
        
        logger.info(f"Génération de la vidéo: {output_file}")
        
        generator = VideoGenerator()
        success = generator.create_video(
            images=images,
            output=output_file,
            duration=args.duration,
            fps=args.fps,
            keep_temp=args.keep_temp
        )
        
        if success:
            size_mb = os.path.getsize(output_file) / (1024 * 1024)
            logger.info(f"Vidéo créée avec succès!")
            logger.info(f"  Fichier: {output_file}")
            logger.info(f"  Taille: {size_mb:.2f} MB")
            print(f"\n✓ Vidéo créée: {output_file}")
        else:
            logger.error("Échec de la création de la vidéo")
            sys.exit(1)
            
    except KeyboardInterrupt:
        logger.warning("\nOpération annulée par lutilisateur")
        sys.exit(130)
        
    except Exception as e:
        logger.error(f"Erreur: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)
        
    finally:
        if not args.keep_temp:
            try:
                import shutil
                if os.path.exists(temp_dir):
                    shutil.rmtree(temp_dir)
            except Exception:
                pass


if __name__ == '__main__':
    main()
