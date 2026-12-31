import unittest
from policy import list_rules,get_rule,list_tools
class Tests(unittest.TestCase):
    def test_inventory(self): self.assertEqual(len(list_rules()),2)
    def test_lookup(self): self.assertEqual(get_rule("demo-web")["action"],"allow")
    def test_missing(self): self.assertIsNone(get_rule("missing"))
    def test_invalid(self):
        with self.assertRaises(ValueError): get_rule("../secret")
    def test_empty(self):
        with self.assertRaises(ValueError): get_rule("")
    def test_allowlist(self): self.assertEqual(list_tools(),["list_rules","get_rule"])
