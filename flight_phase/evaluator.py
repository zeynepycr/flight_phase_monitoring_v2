from flight_phase.model import FlightData, FlightPhase
from flight_phase.constants import (
    ALTITUDE_MIN_M,
    ALTITUDE_MAX_M,
    AIRSPEED_MIN_KMH,
    AIRSPEED_MAX_KMH,
    VERTICAL_SPEED_MIN_MPS,
    VERTICAL_SPEED_MAX_MPS,
    PITCH_MIN_DEG,
    PITCH_MAX_DEG,
    GROUND_ALTITUDE_THRESHOLD_M,
    GROUND_AIRSPEED_THRESHOLD_KMH,
    TAKEOFF_ALTITUDE_THRESHOLD_M,
    TAKEOFF_VERTICAL_SPEED_THRESHOLD_MPS,
    TAKEOFF_PITCH_THRESHOLD_DEG,
    CLIMB_VERTICAL_SPEED_THRESHOLD_MPS,
    CRUISE_VERTICAL_SPEED_MIN_MPS,
    CRUISE_VERTICAL_SPEED_MAX_MPS,
    CRUISE_ALTITUDE_THRESHOLD_M,
    DESCENT_VERTICAL_SPEED_THRESHOLD_MPS,
    DESCENT_ALTITUDE_THRESHOLD_M,
    APPROACH_ALTITUDE_THRESHOLD_M,
    APPROACH_VERTICAL_SPEED_THRESHOLD_MPS,
)


def _is_within_range(value: float, min_val: float, max_val: float) -> bool:

    return min_val <= value <= max_val


def _validate_input(data: FlightData) -> bool:

    if not _is_within_range(data.altitude_m, ALTITUDE_MIN_M, ALTITUDE_MAX_M):
        return False

    if not _is_within_range(data.airspeed_kmh, AIRSPEED_MIN_KMH, AIRSPEED_MAX_KMH):
        return False

    if not _is_within_range(data.vertical_speed_mps, VERTICAL_SPEED_MIN_MPS, VERTICAL_SPEED_MAX_MPS):
        return False

    if not _is_within_range(data.pitch_deg, PITCH_MIN_DEG, PITCH_MAX_DEG):
        return False

    return True


def evaluate_flight_phase(data: FlightData) -> FlightPhase:

    # Input validation (highest priority)
    if not _validate_input(data):
        return FlightPhase.INVALID_INPUT

    # Sensor health check (overrides all flight phases)
    if not data.sensor_health_ok:
        return FlightPhase.FAULT

    # Flight phase determination

    # GROUND: Low altitude AND low airspeed
    if (data.altitude_m < GROUND_ALTITUDE_THRESHOLD_M and
        data.airspeed_kmh < GROUND_AIRSPEED_THRESHOLD_KMH):
        return FlightPhase.GROUND

    # TAKEOFF: Low altitude AND positive vertical speed AND positive pitch
    if (data.altitude_m < TAKEOFF_ALTITUDE_THRESHOLD_M and
        data.vertical_speed_mps > TAKEOFF_VERTICAL_SPEED_THRESHOLD_MPS and
        data.pitch_deg > TAKEOFF_PITCH_THRESHOLD_DEG):
        return FlightPhase.TAKEOFF

    # CLIMB: Positive vertical speed above threshold
    if data.vertical_speed_mps > CLIMB_VERTICAL_SPEED_THRESHOLD_MPS:
        return FlightPhase.CLIMB

    # CRUISE: Near-level flight at high altitude
    if (CRUISE_VERTICAL_SPEED_MIN_MPS <= data.vertical_speed_mps <= CRUISE_VERTICAL_SPEED_MAX_MPS and
        data.altitude_m > CRUISE_ALTITUDE_THRESHOLD_M):
        return FlightPhase.CRUISE

    # DESCENT: Negative vertical speed at moderate/high altitude
    if (data.vertical_speed_mps < DESCENT_VERTICAL_SPEED_THRESHOLD_MPS and
        data.altitude_m > DESCENT_ALTITUDE_THRESHOLD_M):
        return FlightPhase.DESCENT

    # APPROACH: Low altitude with descending
    if (data.altitude_m <= APPROACH_ALTITUDE_THRESHOLD_M and
        data.vertical_speed_mps < APPROACH_VERTICAL_SPEED_THRESHOLD_MPS):
        return FlightPhase.APPROACH

    # Default: No conditions matched - system fault
    return FlightPhase.FAULT