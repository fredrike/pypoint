"""Tests for the Minut Point device info payload."""

import pytest

from pypoint import Device


class FakeSession:
    """Minimal session stub returning a canned raw device payload."""

    def __init__(self, device):
        """Initialize the fake session."""
        self._device = device

    def device_raw(self, device_id):  # pylint: disable=unused-argument
        """Return the canned raw representation of a device."""
        return self._device


@pytest.mark.parametrize(
    (
        "hardware_version",
        "firmware",
        "expected_hw_version",
        "expected_sw_version",
        "expected_model",
    ),
    [
        pytest.param(
            "1", {"installed": "2.0.0"}, "1", "2.0.0", "Point v1", id="strings"
        ),
        pytest.param(1, {"installed": 2}, "1", "2", "Point v1", id="integers"),
        pytest.param(0, {"installed": 0}, "0", "0", "Point v0", id="zero-versions"),
        pytest.param(
            None, {"installed": None}, None, None, "Point", id="null-versions"
        ),
        pytest.param(None, None, None, None, "Point", id="missing-firmware"),
        pytest.param(3, {}, "3", None, "Point v3", id="missing-installed"),
    ],
)
def test_device_info_versions_are_strings(
    hardware_version,
    firmware,
    expected_hw_version,
    expected_sw_version,
    expected_model,
):
    """Version fields must be strings (or None) for the device registry."""
    payload = {
        "device_id": "abcd",
        "device_mac": "00:11:22:33:44:55",
        "description": "Hallway",
        "hardware_version": hardware_version,
        "firmware": firmware,
    }
    device_info = Device(FakeSession(payload), "abcd").device_info
    assert device_info["hw_version"] == expected_hw_version
    assert device_info["sw_version"] == expected_sw_version
    assert device_info["model"] == expected_model
    assert "hw_version" in device_info
    if expected_hw_version is not None:
        assert isinstance(device_info["hw_version"], str)
    if expected_sw_version is not None:
        assert isinstance(device_info["sw_version"], str)
