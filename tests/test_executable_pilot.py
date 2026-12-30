import unittest
from executors.pilot import run
class ExecutionTests(unittest.TestCase):
    def test_maturity(self):
        result=run("deposit-maturity-ladder",{"as_of":"2026-12-30","records":[
            {"id":"1","currency":"BDT","maturity":"2026-12-29","amount":"100.10"},
            {"id":"2","currency":"BDT","maturity":"2027-01-29","amount":"200.20"},
            {"id":"3","currency":"USD","maturity":"2027-04-01","amount":"10"}]})
        self.assertEqual(result["currencies"]["BDT"]["total"],"300.30")
        self.assertEqual(result["currencies"]["BDT"]["buckets"],{"overdue":"100.10","0-30":"200.20"})
        self.assertEqual(result["currencies"]["USD"]["buckets"],{"91-365":"10"})
    def test_concentration(self):
        result=run("customer-concentration-analysis",{"records":[{"customer_id":"a","currency":"USD","amount":"50"},{"customer_id":"a","currency":"USD","amount":"25"},{"customer_id":"b","currency":"USD","amount":"25"}]})
        self.assertEqual(result["currencies"]["USD"]["top_one_pct"],"75.0000")
        self.assertEqual(result["currencies"]["USD"]["hhi_0_to_10000"],"6250.0000")
        self.assertIsNone(run("customer-concentration-analysis",{"records":[{"customer_id":"a","currency":"USD","amount":"0"}]})["currencies"]["USD"]["top_one_pct"])
    def test_inventory(self):
        result=run("inventory-count-variance",{"records":[{"sku":"A","location":"L","unit":"pcs","book":"5","actual":"3","unit_cost":"2.50","currency":"BDT"}]})
        self.assertEqual(result["items"][0]["quantity_variance"],"-2")
        self.assertEqual(result["items"][0]["value_variance"],"-5.00")
    def test_intervals(self):
        result=run("forecast-interval-calibration",{"records":[{"origin":"2026-01-01","target":"2026-01-02","horizon":1,"lower":"1","upper":"3","actual":"3"},{"origin":"2026-01-02","target":"2026-01-03","horizon":1,"lower":"1","upper":"3","actual":"4"}]})
        self.assertEqual(result["horizons"]["1"]["coverage_pct"],"50.0000")
        self.assertEqual(result["horizons"]["1"]["mean_width"],"2.0000")
    def test_budget(self):
        result=run("budget-commitment-availability",{"records":[{"category":"A","period":"2026","currency":"BDT","budget":"100","actual":"70","open_commitment":"45"}]})
        self.assertEqual(result["items"][0]["available"],"-15")
        self.assertTrue(result["items"][0]["over_budget"])
    def test_invalid(self):
        with self.assertRaises(ValueError): run("execute-shell",{})
        with self.assertRaises(ValueError): run("deposit-maturity-ladder",{"as_of":"2026-12-30","records":[{"id":"a","currency":"BDT","maturity":"2027-01-01","amount":"NaN"}]})
        with self.assertRaises(ValueError): run("forecast-interval-calibration",{"records":[{"origin":"2026-01-01","target":"2026-01-02","horizon":1,"lower":"3","upper":"1","actual":"2"}]})
        r={"category":"A","period":"2026","currency":"BDT","budget":"100","actual":"70","open_commitment":"45"}
        with self.assertRaises(ValueError): run("budget-commitment-availability",{"records":[r,r]})
        with self.assertRaises(ValueError): run("inventory-count-variance",{"records":[{"sku":"A","location":"L","unit":"pcs","book":"5","actual":"-1"}]})
