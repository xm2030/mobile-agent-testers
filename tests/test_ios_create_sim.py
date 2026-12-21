"""scripts/ios/create_sim.py: runtime version parsing and device-type fallbacks."""
import importlib.util
import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent


def load_create_sim():
    spec = importlib.util.spec_from_file_location(
        "ios_create_sim", ROOT / "scripts" / "ios" / "create_sim.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _runtime(version, identifier=None, available=True, supported=None):
    rt = {
        "version": version,
        "identifier": identifier or f"com.apple.CoreSimulator.SimRuntime.iOS-{version}",
        "isAvailable": available,
    }
    if supported is not None:
        rt["supportedDeviceTypes"] = supported
    return rt


def _device(name, identifier=None):
    slug = name.replace(" ", "-")
    return {
        "name": name,
        "identifier": identifier or f"com.apple.CoreSimulator.SimDeviceType.{slug}",
    }


class TestSelectSimulator(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_create_sim()

    def test_beta_runtime_alongside_release_runtime(self):
        data = {
            "runtimes": [
                _runtime("18.0-beta1"),
                _runtime("18.2"),
            ],
            "devicetypes": [
                _device("iPhone 15"),
                _device("iPhone 16"),
            ],
        }
        model, device_type, rt = self.mod.select_simulator(data, "iPhone 16", "18")
        self.assertEqual(model, "iPhone 16")
        self.assertEqual(device_type["name"], "iPhone 16")
        self.assertEqual(rt["version"], "18.2")

    def test_space_separated_beta_runtime_version(self):
        data = {
            "runtimes": [
                _runtime("18.2 beta"),
            ],
            "devicetypes": [
                _device("iPhone 16"),
            ],
        }
        model, device_type, rt = self.mod.select_simulator(data, "iPhone 16", "18")
        self.assertEqual(model, "iPhone 16")
        self.assertEqual(rt["version"], "18.2 beta")

    def test_missing_device_family_falls_back_to_any_available_device(self):
        data = {
            "runtimes": [
                _runtime("18.2"),
            ],
            "devicetypes": [
                _device("iPhone 16"),
            ],
        }
        model, device_type, rt = self.mod.select_simulator(data, "iPad Pro", "18")
        self.assertEqual(model, "iPhone 16")
        self.assertEqual(device_type["identifier"], "com.apple.CoreSimulator.SimDeviceType.iPhone-16")
        self.assertEqual(rt["version"], "18.2")

    def test_same_family_fallback_preferred_over_other_family(self):
        data = {
            "runtimes": [
                _runtime("18.2"),
            ],
            "devicetypes": [
                _device("iPhone 15"),
                _device("iPhone 16"),
                _device("iPad Air"),
            ],
        }
        model, _, _ = self.mod.select_simulator(data, "iPhone 17", "18")
        self.assertEqual(model, "iPhone 16")

    def test_empty_devicetypes_raises_system_exit(self):
        data = {
            "runtimes": [
                _runtime("18.2", supported=[]),
            ],
            "devicetypes": [],
        }
        with self.assertRaises(SystemExit) as ctx:
            self.mod.select_simulator(data, "iPhone 16", "18")
        self.assertTrue(str(ctx.exception))

    def test_no_available_ios_runtime_raises_system_exit(self):
        data = {
            "runtimes": [
                _runtime("18.2", available=False),
                _runtime("11.0", identifier="com.apple.CoreSimulator.SimRuntime.watchOS-11-0"),
            ],
            "devicetypes": [_device("iPhone 16")],
        }
        with self.assertRaises(SystemExit):
            self.mod.select_simulator(data, "iPhone 16", "18")

    def test_main_outputs_udid_device_and_fallback_notice(self):
        payload = json.dumps(
            {
                "runtimes": [_runtime("18.0-beta1"), _runtime("18.2")],
                "devicetypes": [_device("iPhone 16")],
            }
        )

        def fake_simctl(*args):
            if args[0] == "list":
                return payload
            if args[0] == "create":
                return "12345678-1234-1234-1234-1234567890AB\n"
            raise AssertionError(f"unexpected simctl args: {args}")

        stdout = io.StringIO()
        stderr = io.StringIO()
        with mock.patch.object(self.mod, "simctl", side_effect=fake_simctl):
            with redirect_stdout(stdout), redirect_stderr(stderr):
                self.mod.main(["iPad Pro", "18"])

        self.assertEqual(
            stdout.getvalue().splitlines(),
            [
                "UDID=12345678-1234-1234-1234-1234567890AB",
                "DEVICE=iPhone 16, iOS 18.2",
            ],
        )
        self.assertIn(
            "iPad Pro not available for iOS 18.2: using iPhone 16",
            stderr.getvalue(),
        )


if __name__ == "__main__":
    unittest.main()
