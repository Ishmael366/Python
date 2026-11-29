import unittest,os
from unittest.mock import patch
from main import create_graph
class Graph(unittest.TestCase):
 def test_preview_and_write(self):
  calls=[]
  def api(method,url,**kwargs):calls.append((method,url,kwargs));return {'isSuccess':True}
  self.assertFalse(create_graph('student','reading','Reading',call=api)['written']);self.assertEqual(calls,[])
  with patch.dict(os.environ,{'PIXELA_TOKEN':'fixture'}):self.assertTrue(create_graph('student','reading','Reading',write=True,call=api)['written'])
  self.assertEqual(calls[0][1],'https://pixe.la/v1/users/student/graphs');self.assertEqual(calls[0][2]['data']['type'],'float')
