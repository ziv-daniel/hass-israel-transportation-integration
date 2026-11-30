"""Integration tests for the sensor entities as Home Assistant sees them (#77)."""

from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import patch

import pytest
from homeassistant.components.sensor import ATTR_STATE_CLASS, SensorDeviceClass
from homeassistant.const import ATTR_DEVICE_CLASS, ATTR_FRIENDLY_NAME, STATE_UNKNOWN
from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er

import custom_components.israel_transportation as integration
from custom_components.israel_transportation.const import (
    ATTR_LAST_UPDATE,
    ATTR_STATUS,
    CONF_BUS_LINES,
    CONF_STATION_ID,
    CONF_STATION_NAME,
    CONF_TRANSPORT_TYPE,
    DOMAIN,
    STATUS_ACTIVE,
    STATUS_NO_SERVICE,
)


def _translated_line_name(language: str, line: str) -> str:
    path = Path(integration.__file__).parent / "translations" / f"{language}.json"
    strings = json.loads(path.read_text(encoding="utf-8"))
    template = strings["entity"]["sensor"]["bus_line"]["name"]
    return template.format(line_number=line)


def _line_entity_id(entry, line: str) -> str:
    data = entry.data
    return f"sensor.{data[CONF_TRANSPORT_TYPE]}_{data[CONF_STATION_ID]}_line_{line}"


async def _setup(hass: HomeAssistant, entry, gov_client) -> None:
    entry.add_to_hass(hass)
    with patch(
        "custom_components.israel_transportation.GovApiClient",
        return_value=gov_client,
    ):
        await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()


@pytest.mark.asyncio
async def test_new_entities_get_stop_number_entity_ids(
    hass: HomeAssistant, mock_config_entry, mock_gov_api_client
):
    """Entity ids come from the stop number, not a transliterated name."""
    await _setup(hass, mock_config_entry, mock_gov_api_client)

    registry = er.async_get(hass)
    entity_ids = {
        entity.entity_id
        for entity in er.async_entries_for_config_entry(
            registry, mock_config_entry.entry_id
        )
    }
    expected = {
        _line_entity_id(mock_config_entry, line)
        for line in mock_config_entry.data[CONF_BUS_LINES]
    }
    assert entity_ids == expected


@pytest.mark.asyncio
async def test_device_is_named_after_the_station(
    hass: HomeAssistant, mock_config_entry, mock_gov_api_client
):
    """The device carries the plain station name, with no English prefix."""
    await _setup(hass, mock_config_entry, mock_gov_api_client)

    devices = dr.async_entries_for_config_entry(
        dr.async_get(hass), mock_config_entry.entry_id
    )
    assert [device.name for device in devices] == [
        mock_config_entry.data[CONF_STATION_NAME]
    ]
    assert devices[0].identifiers == {(DOMAIN, mock_config_entry.data[CONF_STATION_ID])}


@pytest.mark.asyncio
async def test_entity_name_is_translated(
    hass: HomeAssistant, mock_config_entry, mock_gov_api_client
):
    """With Hebrew as the system language the line sensor uses the Hebrew name."""
    hass.config.language = "he"
    await _setup(hass, mock_config_entry, mock_gov_api_client)

    line = mock_config_entry.data[CONF_BUS_LINES][0]
    state = hass.states.get(_line_entity_id(mock_config_entry, line))
    station_name = mock_config_entry.data[CONF_STATION_NAME]
    expected = f"{station_name} {_translated_line_name('he', line)}"
    assert state.attributes[ATTR_FRIENDLY_NAME] == expected


@pytest.mark.asyncio
async def test_status_reports_active_and_no_service(
    hass: HomeAssistant, mock_config_entry, mock_gov_api_client
):
    """A line with arrivals is active; a line with none is no_service and unknown."""
    await _setup(hass, mock_config_entry, mock_gov_api_client)

    served = {item["line"] for item in mock_gov_api_client.get_arrivals.return_value}
    for line in mock_config_entry.data[CONF_BUS_LINES]:
        state = hass.states.get(_line_entity_id(mock_config_entry, line))
        if line in served:
            assert state.attributes[ATTR_STATUS] == STATUS_ACTIVE
            assert state.state != STATE_UNKNOWN
        else:
            assert state.attributes[ATTR_STATUS] == STATUS_NO_SERVICE
            assert state.state == STATE_UNKNOWN


@pytest.mark.asyncio
async def test_duration_without_state_class_and_last_poll_time(
    hass: HomeAssistant, mock_config_entry, mock_gov_api_client
):
    """Countdown sensors keep device_class duration but no state_class.

    last_update is the coordinator's last successful poll, not render time.
    """
    await _setup(hass, mock_config_entry, mock_gov_api_client)

    coordinator = hass.data[DOMAIN][mock_config_entry.entry_id]["coordinator"]
    line = mock_config_entry.data[CONF_BUS_LINES][0]
    state = hass.states.get(_line_entity_id(mock_config_entry, line))
    assert state.attributes[ATTR_DEVICE_CLASS] == SensorDeviceClass.DURATION
    assert ATTR_STATE_CLASS not in state.attributes
    assert (
        state.attributes[ATTR_LAST_UPDATE]
        == coordinator.last_update_success_time.isoformat()
    )
