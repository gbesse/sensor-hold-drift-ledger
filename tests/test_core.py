import unittest
from sensor_hold_drift_ledger import run
fixture = {'values': [10, 10, 10, None, 10, 10, 11], 'minimum_length': 3, 'tolerance': 0}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'holds': [{'start': 0, 'stop': 3, 'anchor': 10}], 'missing_samples': 1})
    
    def test_anchor_prevents_slow_walk_from_looking_frozen(self):
        result = run({"values":[1,2,3,4],"minimum_length":3,"tolerance":1})
        self.assertEqual(result["holds"],[])
