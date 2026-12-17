# test_ainftforecast.py
"""
Tests for AINFTForecast module.
"""

import unittest
from ainftforecast import AINFTForecast

class TestAINFTForecast(unittest.TestCase):
    """Test cases for AINFTForecast class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AINFTForecast()
        self.assertIsInstance(instance, AINFTForecast)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AINFTForecast()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
