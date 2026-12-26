import unittest
from model import generate, FEATURES, BOUNDS
class ModelTests(unittest.TestCase):
    def test_data(self):
        df=generate(); self.assertEqual(len(df),2500); self.assertFalse(df.isna().any().any())
        for k,(lo,hi) in zip(FEATURES,BOUNDS): self.assertTrue(df[k].between(lo,hi).all())
        self.assertTrue(df.efficiency_pct.between(0,100).all())
        self.assertTrue(df.equals(generate()))
if __name__=='__main__': unittest.main()
