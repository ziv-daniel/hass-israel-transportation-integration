"""Constants for the Israel Transportation integration."""

from datetime import timedelta
from typing import Final

# Integration domain
DOMAIN: Final = "israel_transportation"

# Configuration and options
CONF_STATION_ID: Final = "station_id"
CONF_STATION_NAME: Final = "station_name"
CONF_BUS_LINES: Final = "bus_lines"
CONF_UPDATE_INTERVAL: Final = "update_interval"
CONF_MAX_ARRIVALS: Final = "max_arrivals"
CONF_TRANSPORT_TYPE: Final = "transport_type"
CONF_FROM_STATION: Final = "from_station"
CONF_TO_STATION: Final = "to_station"
CONF_FROM_STATION_NAME: Final = "from_station_name"
CONF_TO_STATION_NAME: Final = "to_station_name"

# Transport types
TRANSPORT_TYPE_BUS: Final = "bus"
TRANSPORT_TYPE_TRAIN: Final = "train"
TRANSPORT_TYPE_LIGHT_RAIL: Final = "light_rail"

# Transport type labels
TRANSPORT_TYPE_LABELS: Final = {
    TRANSPORT_TYPE_BUS: "Bus",
    TRANSPORT_TYPE_TRAIN: "Train",
    TRANSPORT_TYPE_LIGHT_RAIL: "Light Rail",
}

# Transport type icons
TRANSPORT_TYPE_ICONS: Final = {
    TRANSPORT_TYPE_BUS: "mdi:bus",
    TRANSPORT_TYPE_TRAIN: "mdi:train",
    TRANSPORT_TYPE_LIGHT_RAIL: "mdi:tram",
}

# Default values
DEFAULT_SCAN_INTERVAL: Final = timedelta(seconds=30)
DEFAULT_MAX_ARRIVALS: Final = 3
MIN_SCAN_INTERVAL: Final = timedelta(seconds=15)
MAX_SCAN_INTERVAL: Final = timedelta(minutes=10)

# API configuration
API_BASE_URL: Final = "https://api.busnearby.co.il"
API_SEARCH_URL: Final = "https://app.busnearby.co.il/stopSearch"
API_TIMEOUT: Final = 10

# Israel MOT API configuration (for buses and light rail).
#
# The old bus.gov.il/WebApi/api/passengerinfo endpoints were removed when the
# portal was rebuilt — they now serve the site's SPA shell as HTML. These are the
# services the current MOT route planner (route.bus.gov.il) calls. Anonymous, no
# API key. URLs are built as {base}/{locale}/{Controller/Action}.
MOT_API_BASE_URL: Final = "https://api.bus.gov.il/prod/mot-scheduler-prod/api"
MOT_PLANNER_BASE_URL: Final = "https://api.bus.gov.il/prod/route-planner-prod/api"
MOT_API_LOCALE: Final = "he"
GOV_API_TIMEOUT: Final = 15

# Which routes serve a stop is reference data; cache it rather than re-fetching
# it on every arrivals poll (seconds).
MOT_ROUTES_CACHE_TTL: Final = 3600

# Arrival times cost one request per route, so bound the work per poll.
MOT_MAX_CONCURRENT_REQUESTS: Final = 5
MOT_MAX_ROUTES_PER_POLL: Final = 12
MAX_RETRIES: Final = 3
RETRY_DELAY: Final = 2

# Time thresholds (in minutes)
APPROACHING_THRESHOLD: Final = 10
FAR_AWAY_THRESHOLD: Final = 60
NIGHT_HOUR_START: Final = 22
NIGHT_HOUR_END: Final = 6

# Sensor configuration
ATTR_LINE_NUMBER: Final = "line_number"
ATTR_STATION_ID: Final = "station_id"
ATTR_STATION_NAME: Final = "station_name"
ATTR_NEXT_ARRIVAL: Final = "next_arrival"
ATTR_REAL_TIME: Final = "real_time"
ATTR_DIRECTION: Final = "direction"
ATTR_UPCOMING_ARRIVALS: Final = "upcoming_arrivals"
ATTR_LAST_UPDATE: Final = "last_update"
ATTR_ATTRIBUTION: Final = "attribution"
ATTR_STATUS: Final = "status"

# Values of ATTR_STATUS. "no_service" = the last poll succeeded but the line
# has no upcoming arrival (e.g. after the last bus of the night).
STATUS_ACTIVE: Final = "active"
STATUS_NO_SERVICE: Final = "no_service"

# Attribution
ATTRIBUTION: Final = "Data provided by Israel Ministry of Transportation"
ATTRIBUTION_BUSNEARBY: Final = "Data provided by BusNearby"
ATTRIBUTION_GOV: Final = "Data provided by Israel Ministry of Transportation"
ATTRIBUTION_RAIL: Final = "Data provided by Israel Railways"

# Error messages
ERROR_STATION_NOT_FOUND: Final = "station_not_found"
ERROR_NO_LINES_CONFIGURED: Final = "no_lines_configured"
ERROR_API_UNAVAILABLE: Final = "api_unavailable"
ERROR_INVALID_RESPONSE: Final = "invalid_response"
ERROR_NETWORK_ERROR: Final = "network_error"
ERROR_TIMEOUT: Final = "timeout"
ERROR_CANNOT_CONNECT: Final = "cannot_connect"
ERROR_UNKNOWN: Final = "unknown"
ERROR_INVALID_STATION_RESPONSE: Final = "invalid_station_response"

# User agent for API requests
USER_AGENT: Final = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
