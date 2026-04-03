import os
import sys
import unittest
import zipfile
import tempfile
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.extractor import ImageExtractor, extract_images


class TestImageExtractor(unittest.TestCase):
    """Tests for ImageExtractor class."""
    
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
    
    def test_ensure_unique_filename(self):
        """Test unique filename generation."""
        extractor = ImageExtractor(self.temp_dir)
        existing = ['image1.png', 'image2.png']
        
        result = extractor._ensure_unique_filename('image1.png', existing)
        self.assertEqual(result, 'image1_1.png')
        
        result = extractor._ensure_unique_filename('image3.png', existing)
        self.assertEqual(result, 'image3.png')
    
    def test_extract_missing_file(self):
        """Test extraction from non-existent file."""
        extractor = ImageExtractor(self.temp_dir)
        
        with self.assertRaises(FileNotFoundError):
            extractor.extract_from_docx('/nonexistent/doc.docx')
    
    def test_extract_invalid_extension(self):
        """Test extraction with invalid file extension."""
        extractor = ImageExtractor(self.temp_dir)
        
        with self.assertRaises(ValueError):
            extractor.extract_from_docx('/path/to/file.pdf')
    
    @patch('src.extractor.zipfile.ZipFile')
    def test_extract_corrupt_file(self, mock_zip):
        """Test extraction from corrupted DOCX."""
        mock_zip.side_effect = zipfile.BadZipFile()
        extractor = ImageExtractor(self.temp_dir)
        
        with self.assertRaises(ValueError):
            extractor.extract_from_docx('/path/to/corrupt.docx')


class TestExtractImages(unittest.TestCase):
    """Tests for extract_images convenience function."""
    
    def test_convenience_function(self):
        """Test that extract_images calls ImageExtractor."""
        with patch('src.extractor.ImageExtractor') as mock_extractor:
            mock_instance = Mock()
            mock_instance.extract_from_docx.return_value = ['/path/to/img.png']
            mock_extractor.return_value = mock_instance
            
            result = extract_images('/path/to/doc.docx')
            
            mock_instance.extract_from_docx.assert_called_once()
            self.assertEqual(result, ['/path/to/img.png'])


if __name__ == '__main__':
    unittest.main()
