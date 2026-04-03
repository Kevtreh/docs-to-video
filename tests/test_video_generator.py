import os
import sys
import unittest
import tempfile
from unittest.mock import Mock, patch, MagicMock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.video_generator import VideoGenerator, create_video


class TestVideoGenerator(unittest.TestCase):
    """Tests for VideoGenerator class."""
    
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
    
    def test_calculate_target_resolution(self):
        """Test resolution calculation."""
        generator = VideoGenerator()
        
        with patch('cv2.imread') as mock_imread:
            mock_img = MagicMock()
            mock_img.shape = [720, 1280, 3]
            mock_imread.return_value = mock_img
            
            width, height = generator._calculate_target_resolution(['/fake/img.png'])
            
            self.assertEqual(width, 1280)
            self.assertEqual(height, 720)
    
    def test_calculate_target_resolution_no_images(self):
        """Test resolution with no readable images."""
        generator = VideoGenerator()
        
        with patch('cv2.imread') as mock_imread:
            mock_imread.return_value = None
            
            width, height = generator._calculate_target_resolution(['/fake/img.png'])
            
            self.assertEqual(width, 1280)
            self.assertEqual(height, 720)
    
    def test_cleanup_temp(self):
        """Test temporary directory cleanup."""
        generator = VideoGenerator()
        
        test_dir = tempfile.mkdtemp()
        self.assertTrue(os.path.exists(test_dir))
        
        generator._cleanup_temp(test_dir)
        
        self.assertFalse(os.path.exists(test_dir))
    
    def test_invalid_fps(self):
        """Test FPS validation."""
        generator = VideoGenerator()
        
        with patch.object(generator, '_calculate_target_resolution', return_value=(1280, 720)):
            with patch.object(generator, '_resize_images', return_value=['/fake/img.png']):
                with patch.object(generator, '_write_video', return_value=True):
                    with patch('cv2.VideoWriter'):
                        generator.create_video(
                            images=['/fake/img.png'],
                            output='/output.mp4',
                            duration=2.0,
                            fps=999
                        )


class TestCreateVideo(unittest.TestCase):
    """Tests for create_video convenience function."""
    
    def test_convenience_function(self):
        """Test that create_video calls VideoGenerator."""
        with patch('src.video_generator.VideoGenerator') as mock_generator:
            mock_instance = Mock()
            mock_instance.create_video.return_value = True
            mock_generator.return_value = mock_instance
            
            result = create_video(['/img.png'], '/output.mp4')
            
            mock_instance.create_video.assert_called_once()
            self.assertTrue(result)


if __name__ == '__main__':
    unittest.main()
