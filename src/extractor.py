import os
import zipfile
import logging
import uuid
import tempfile
from pathlib import Path
from typing import List, Optional
import xml.etree.ElementTree as ET

logger = logging.getLogger(__name__)

SUPPORTED_FORMATS = {'.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.tif', '.webp'}

MEDIA_NS = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
DRAWING_NS = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
BLIP_NS = '{http://schemas.openxmlformats.org/drawingml/2006/main}blip'
BLIP_PREFIX = '{http://schemas.openxmlformats.org/drawingml/2006/main}blip'
PIC_NS = '{http://schemas.openxmlformats.org/drawingml/2006/picture}'

DOCX_MEDIA_PATH = 'word/media'


class ImageExtractor:
    """Extract images from DOCX files."""

    def __init__(self, output_dir: Optional[str] = None):
        self.output_dir = output_dir or tempfile.gettempdir()
        self.extracted_images: List[str] = []

    def extract_from_docx(self, docx_path: str) -> List[str]:
        """Extract all images from a DOCX file.
        
        Args:
            docx_path: Path to the DOCX file
            
        Returns:
            List of paths to extracted images
        """
        if not os.path.exists(docx_path):
            raise FileNotFoundError(f"Fichier DOCX non trouvé: {docx_path}")
        
        if not docx_path.lower().endswith('.docx'):
            raise ValueError(f"Le fichier doit être au format .docx: {docx_path}")
        
        logger.info(f"Extraction des images depuis: {docx_path}")
        
        extracted = []
        temp_dir = os.path.join(self.output_dir, f'docx_extract_{uuid.uuid4().hex[:8]}')
        os.makedirs(temp_dir, exist_ok=True)
        
        try:
            with zipfile.ZipFile(docx_path, 'r') as docx:
                media_files = [f for f in docx.namelist() 
                              if f.startswith(DOCX_MEDIA_PATH) 
                              and any(f.lower().endswith(ext) for ext in SUPPORTED_FORMATS)]
                
                for media_file in media_files:
                    filename = os.path.basename(media_file)
                    unique_filename = self._ensure_unique_filename(filename, extracted)
                    output_path = os.path.join(temp_dir, unique_filename)
                    
                    with docx.open(media_file) as source:
                        with open(output_path, 'wb') as target:
                            target.write(source.read())
                    
                    extracted.append(output_path)
                    logger.debug(f"Image extraite: {unique_filename}")
                
                shapes_images = self._extract_from_shapes(docx, temp_dir)
                extracted.extend(shapes_images)
                
        except zipfile.BadZipFile:
            raise ValueError(f"Fichier DOCX corrompu ou invalide: {docx_path}")
        
        self.extracted_images = sorted(extracted)
        logger.info(f"Nombre d'images extraites: {len(self.extracted_images)}")
        
        return self.extracted_images

    def _extract_from_shapes(self, docx: zipfile.ZipFile, temp_dir: str) -> List[str]:
        """Extract images embedded in shapes/drawings.
        
        Args:
            docx: ZipFile object of the DOCX
            temp_dir: Directory to save extracted images
            
        Returns:
            List of paths to extracted images
        """
        extracted = []
        
        try:
            document_xml = docx.read('word/document.xml')
            root = ET.fromstring(document_xml)
            
            for elem in root.iter():
                if 'blip' in elem.attrib.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed', ''):
                    rel_id = elem.attrib.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                    if rel_id:
                        image_data = self._get_image_from_relationship(docx, rel_id, temp_dir)
                        if image_data:
                            extracted.append(image_data)
                
                for child in elem:
                    if 'blip' in child.tag.lower():
                        rel_id = child.attrib.get('r:embed') or child.attrib.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                        if rel_id:
                            image_data = self._get_image_from_relationship(docx, rel_id, temp_dir)
                            if image_data:
                                extracted.append(image_data)
                                
        except KeyError:
            logger.debug("Pas de document.xml trouvé")
            
        return extracted

    def _get_image_from_relationship(self, docx: zipfile.ZipFile, rel_id: str, temp_dir: str) -> Optional[str]:
        """Extract image from relationship ID.
        
        Args:
            docx: ZipFile object
            rel_id: Relationship ID
            temp_dir: Output directory
            
        Returns:
            Path to extracted image or None
        """
        try:
            rels_xml = docx.read('word/_rels/document.xml.rels')
            root = ET.fromstring(rels_xml)
            
            for elem in root.findall('.//{*}Relationship'):
                if elem.attrib.get('Id') == rel_id:
                    target = elem.attrib.get('Target')
                    if target:
                        media_path = os.path.join('word', target.lstrip('/'))
                        if media_path in docx.namelist():
                            ext = os.path.splitext(target)[1].lower()
                            if ext in SUPPORTED_FORMATS:
                                filename = f"shape_{rel_id}{ext}"
                                output_path = os.path.join(temp_dir, filename)
                                
                                with docx.open(media_path) as source:
                                    with open(output_path, 'wb') as target_file:
                                        target_file.write(source.read())
                                
                                logger.debug(f"Image extraite depuis shape: {filename}")
                                return output_path
        except KeyError:
            pass
        
        return None

    def _ensure_unique_filename(self, filename: str, existing: List[str]) -> str:
        """Ensure filename is unique by adding suffix if needed.
        
        Args:
            filename: Original filename
            existing: List of existing filenames
            
        Returns:
            Unique filename
        """
        base, ext = os.path.splitext(filename)
        unique_name = filename
        counter = 1
        
        while unique_name in [os.path.basename(f) for f in existing]:
            unique_name = f"{base}_{counter}{ext}"
            counter += 1
            
        return unique_name


def extract_images(docx_path: str, output_dir: Optional[str] = None) -> List[str]:
    """Convenience function to extract images from a DOCX file.
    
    Args:
        docx_path: Path to the DOCX file
        output_dir: Directory to save extracted images
        
    Returns:
        List of paths to extracted images
    """
    extractor = ImageExtractor(output_dir)
    return extractor.extract_from_docx(docx_path)


if __name__ == '__main__':
    import sys
    import tempfile
    
    logging.basicConfig(level=logging.INFO)
    
    if len(sys.argv) < 2:
        print("Usage: python -m src.extractor <docx_file>")
        sys.exit(1)
    
    docx_path = sys.argv[1]
    images = extract_images(docx_path)
    print(f"Images extraites: {len(images)}")
    for img in images:
        print(f"  - {img}")
