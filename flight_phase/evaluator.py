"""
Flight Phase Monitoring Component - Evaluator

This module implements the core flight phase determination logic.
The evaluator is a pure function with no side effects, designed for
deterministic real-time execution.
"""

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
    """
    Check if a numeric value is within the specified range (inclusive).

    Args:
        value: The value to check
        min_val: Minimum valid value (inclusive)
        max_val: Maximum valid value (inclusive)

    Returns:
        True if value is within range, False otherwise
    """
    return min_val <= value <= max_val


def _validate_input(data: FlightData) -> bool:
    """
    Validate that all sensor inputs are within their physical ranges.

    Args:
        data: Flight sensor data to validate

    Returns:
        True if all inputs are valid, False otherwise
    """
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
    """
    Determine the current flight phase based on sensor data.

    This is a pure function with deterministic behavior. It evaluates
    input validation rules first, then applies flight phase logic in
    a strictly defined order.

    Args:
        data: Immutable flight sensor data

    Returns:
        The determined flight phase (one of FlightPhase enum values)

    Decision Logic (evaluated in order):
        1. Input validation - returns INVALID_INPUT if any value out of range
        2. Sensor health check - returns FAULT if sensor_health_ok is False
        3. Flight phase determination using ordered rule evaluation
        4. Default to FAULT if no conditions match
    """
    # Rule 1: Input validation (highest priority)
    if not _validate_input(data):
        return FlightPhase.INVALID_INPUT

    # Rule 2: Sensor health check (overrides all flight phases)
    if not data.sensor_health_ok:
        return FlightPhase.FAULT

    # Flight phase determination (evaluated in strict order)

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