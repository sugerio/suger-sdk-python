"""Credential configuration for the hand-written dev API tests."""

import importlib.util
import io
import os
from pathlib import Path
import unittest
from unittest.mock import patch


class TestLiveTestConfig(unittest.TestCase):
    def load_live_tests(self):
        path = Path(__file__).with_name("test_simple_test.py")
        spec = importlib.util.spec_from_file_location("live_test_config", path)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.TestSimpleTest

    def assert_live_tests_skip(self):
        # Running the suite must skip before setUp can make a dev API request.
        live_tests = self.load_live_tests()
        self.assertTrue(getattr(live_tests, "__unittest_skip__", False))
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(
            live_tests
        )
        result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
        self.assertEqual(result.testsRun, 3)
        self.assertEqual(len(result.skipped), 3)
        self.assertTrue(result.wasSuccessful())

    def test_missing_key_skips_all_live_tests(self):
        with patch.dict(os.environ):
            os.environ.pop("SUGER_API_KEY", None)
            self.assert_live_tests_skip()

    def test_empty_key_skips_all_live_tests(self):
        with patch.dict(os.environ, {"SUGER_API_KEY": ""}):
            self.assert_live_tests_skip()

    def test_full_header_is_used_without_modification(self):
        header = "Key unit-test-placeholder"
        with patch.dict(os.environ, {"SUGER_API_KEY": header}):
            live_tests = self.load_live_tests()
            self.assertFalse(getattr(live_tests, "__unittest_skip__", False))
            case = live_tests("test_get_offer")
            case.setUp()
            # Keep a failed assertion from revealing a configured credential.
            self.assertTrue(
                case.api.configuration.api_key["APIKeyAuth"] == header,
                "The dev API tests must use SUGER_API_KEY as the full header",
            )
            self.assertEqual(
                case.api.configuration.host, "https://api.dev.suger.cloud"
            )
