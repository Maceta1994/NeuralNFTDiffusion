# test_neuralnftdiffusion.py
"""
Tests for NeuralNFTDiffusion module.
"""

import unittest
from neuralnftdiffusion import NeuralNFTDiffusion

class TestNeuralNFTDiffusion(unittest.TestCase):
    """Test cases for NeuralNFTDiffusion class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NeuralNFTDiffusion()
        self.assertIsInstance(instance, NeuralNFTDiffusion)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NeuralNFTDiffusion()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
