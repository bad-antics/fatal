import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from fatal.core import FatalEngine

class TestFatal(unittest.TestCase):
    def test_strategy(self):
        f=FatalEngine()
        r=f.analyze_strategy("ecstasy")
        self.assertIn("definition",r)
    def test_diagnose(self):
        f=FatalEngine()
        r=f.diagnose_system({"growth_rate":90,"transparency":80,"speed":95})
        self.assertEqual(r["prognosis"],"fatal")
    def test_aphorism(self):
        f=FatalEngine()
        self.assertIsInstance(f.generate_fatal_aphorism(),str)

if __name__=="__main__": unittest.main()
