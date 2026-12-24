import unittest
from src.split_audit import audit
class SplitAudit(unittest.TestCase):
 def test_clean_groups(self): self.assertFalse(audit(['a','b'],['c'])['group_leakage'])
 def test_leakage(self): self.assertEqual(audit(['a','b'],['b','c'])['overlap_groups'],['b'])
 def test_unseen_labels(self): self.assertEqual(audit(['a'],['b'],[0],[0,1])['unseen_test_labels'],[1])
 def test_empty_rejected(self):
  with self.assertRaises(ValueError): audit([],['a'])
 def test_partial_labels_rejected(self):
  with self.assertRaises(ValueError): audit(['a'],['b'],[0],None)
if __name__=='__main__': unittest.main()
