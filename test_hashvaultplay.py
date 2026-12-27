# test_hashvaultplay.py
"""
Tests for HashVaultPlay module.
"""

import unittest
from hashvaultplay import HashVaultPlay

class TestHashVaultPlay(unittest.TestCase):
    """Test cases for HashVaultPlay class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = HashVaultPlay()
        self.assertIsInstance(instance, HashVaultPlay)
        
    def test_run_method(self):
        """Test the run method."""
        instance = HashVaultPlay()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
