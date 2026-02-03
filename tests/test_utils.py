"""
Unit tests for utility functions
"""
import unittest
import os
import tempfile
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import sanitize_filename, validate_file_size, cleanup_files


class TestUtils(unittest.TestCase):
    
    def test_sanitize_filename(self):
        """Test filename sanitization"""
        # Test basic filename
        self.assertEqual(sanitize_filename("test.mp3"), "test.mp3")
        
        # Test path traversal attempts
        self.assertEqual(sanitize_filename("../../../etc/passwd"), "passwd")
        self.assertEqual(sanitize_filename("..\\..\\windows\\system32"), "system32")
        
        # Test absolute paths
        self.assertEqual(sanitize_filename("/etc/passwd"), "passwd")
        self.assertEqual(sanitize_filename("C:\\Windows\\System32\\file.txt"), "file.txt")
    
    def test_validate_file_size(self):
        """Test file size validation"""
        # 1MB = 1048576 bytes
        self.assertTrue(validate_file_size(1048576, 2))  # 1MB file, 2MB limit
        self.assertTrue(validate_file_size(2097152, 2))  # 2MB file, 2MB limit
        self.assertFalse(validate_file_size(3145728, 2))  # 3MB file, 2MB limit
        self.assertTrue(validate_file_size(0, 1))  # Empty file
    
    def test_cleanup_files(self):
        """Test file cleanup"""
        # Create temporary file
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp_path = tmp.name
            tmp.write(b"test data")
        
        # Verify file exists
        self.assertTrue(os.path.exists(tmp_path))
        
        # Cleanup
        cleanup_files(tmp_path)
        
        # Verify file is deleted
        self.assertFalse(os.path.exists(tmp_path))
    
    def test_cleanup_nonexistent_file(self):
        """Test cleanup handles nonexistent files gracefully"""
        # Should not raise exception
        try:
            cleanup_files("/nonexistent/path/to/file.txt")
        except Exception as e:
            self.fail(f"cleanup_files raised exception: {e}")


if __name__ == '__main__':
    unittest.main()
