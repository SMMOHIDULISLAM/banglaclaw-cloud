import unittest
from scripts.import_upstream_skills import exclusion_reason, SKILL_JSON_ROOT, UPSTREAM_SKILL_ROOT
class LicenseGateTests(unittest.TestCase):
    def test_unknown_and_missing_notice_fail_closed(self):
        p="dev/example"; f=f"{SKILL_JSON_ROOT}/{p}.json"
        for value in ("All rights reserved","Unknown custom","", "MIT"):
            self.assertIsNotNone(exclusion_reason({"path":p,"license":value},f,{f},lambda *_:None))
    def test_recognized_matching_notice(self):
        p="dev/example"; f=f"{SKILL_JSON_ROOT}/{p}.json"; notice=f"{UPSTREAM_SKILL_ROOT}/{p}/LICENSE"
        self.assertIsNone(exclusion_reason({"path":p,"license":"MIT"},f,{f,notice},lambda *_:b"MIT License. Permission is hereby granted, free of charge"))
        self.assertIsNotNone(exclusion_reason({"path":p,"license":"MIT"},f,{f,notice},lambda *_:b"Apache License"))
