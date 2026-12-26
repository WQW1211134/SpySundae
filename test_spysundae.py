# test_spysundae.py
"""
Tests for SpySundae module.
"""

import unittest
from spysundae import SpySundae

class TestSpySundae(unittest.TestCase):
    """Test cases for SpySundae class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SpySundae()
        self.assertIsInstance(instance, SpySundae)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SpySundae()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
