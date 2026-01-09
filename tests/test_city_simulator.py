import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestCitySimulator(unittest.TestCase):
    def test_imports(self):
        import city_simulator
        self.assertTrue(hasattr(city_simulator, 'Agent'))

if __name__ == '__main__':
    unittest.main()
