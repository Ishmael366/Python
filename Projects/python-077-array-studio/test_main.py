import unittest,numpy as np
from main import explore
class Behavior(unittest.TestCase):
 def test_shapes_transformations_and_product(self):
  a,r=explore(16);self.assertEqual(r['matrix_product'],[[4,4],[10,8]]);np.testing.assert_array_equal(a['Inverted']+a['Original synthetic field'],np.full((16,16,3),255,dtype=np.uint8));self.assertEqual(a['Luminance'].shape,(16,16,3));self.assertTrue(r['synthetic'])
