"""
Test Suite - Boundary Value Tests

Tests for boundary conditions at threshold values to ensure correct
phase transitions and edge case handling.
"""

import pytest
from flight_phase import FlightData, FlightPhase, evaluate_flight_phase


def test_ground_boundary_at_exact_altitude_threshold():
    """GIVEN altitude exactly at ground threshold WHEN evaluated THEN behavior is deterministic"""
    # GIVEN - just below threshold (should be GROUND)
    input_data = FlightData(
        altitude_m=49,
        airspeed_kmh=30,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=False,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.GROUND


def test_not_ground_when_altitude_at_threshold():
    """GIVEN altitude at or above ground threshold WHEN evaluated THEN not GROUND"""
    # GIVEN - at threshold
    input_data = FlightData(
        altitude_m=50,
        airspeed_kmh=30,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=False,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result != FlightPhase.GROUND


def test_ground_boundary_at_exact_airspeed_threshold():
    """GIVEN airspeed exactly at ground threshold WHEN evaluated THEN behavior is deterministic"""
    # GIVEN - just below threshold
    input_data = FlightData(
        altitude_m=10,
        airspeed_kmh=59,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=False,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.GROUND


def test_takeoff_boundary_at_altitude_threshold():
    """GIVEN altitude just below takeoff threshold with climbing WHEN evaluated THEN returns TAKEOFF"""
    # GIVEN
    input_data = FlightData(
        altitude_m=499,
        airspeed_kmh=180,
        vertical_speed_mps=3.5,
        pitch_deg=10.0,
        autopilot_enabled=False,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.TAKEOFF


def test_not_takeoff_when_altitude_at_threshold():
    """GIVEN altitude at takeoff threshold WHEN evaluated THEN not TAKEOFF"""
    # GIVEN
    input_data = FlightData(
        altitude_m=500,
        airspeed_kmh=180,
        vertical_speed_mps=3.5,
        pitch_deg=10.0,
        autopilot_enabled=False,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result != FlightPhase.TAKEOFF


def test_climb_at_minimum_vertical_speed_threshold():
    """GIVEN vertical speed just above climb threshold WHEN evaluated THEN returns CLIMB"""
    # GIVEN
    input_data = FlightData(
        altitude_m=2000,
        airspeed_kmh=300,
        vertical_speed_mps=2.1,
        pitch_deg=3.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.CLIMB


def test_cruise_at_minimum_altitude_boundary():
    """GIVEN altitude just above cruise threshold with level flight WHEN evaluated THEN returns CRUISE"""
    # GIVEN
    input_data = FlightData(
        altitude_m=3001,
        airspeed_kmh=750,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.CRUISE


def test_cruise_at_vertical_speed_upper_boundary():
    """GIVEN vertical speed at upper cruise boundary WHEN evaluated THEN returns CRUISE"""
    # GIVEN
    input_data = FlightData(
        altitude_m=10000,
        airspeed_kmh=800,
        vertical_speed_mps=1.0,
        pitch_deg=0.5,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.CRUISE


def test_cruise_at_vertical_speed_lower_boundary():
    """GIVEN vertical speed at lower cruise boundary WHEN evaluated THEN returns CRUISE"""
    # GIVEN
    input_data = FlightData(
        altitude_m=10000,
        airspeed_kmh=800,
        vertical_speed_mps=-1.0,
        pitch_deg=-0.5,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.CRUISE


def test_descent_at_vertical_speed_threshold():
    """GIVEN vertical speed just below descent threshold WHEN evaluated THEN returns DESCENT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=5000,
        airspeed_kmh=500,
        vertical_speed_mps=-2.1,
        pitch_deg=-2.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.DESCENT


def test_descent_at_minimum_altitude_boundary():
    """GIVEN altitude just above descent threshold WHEN evaluated THEN returns DESCENT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=1001,
        airspeed_kmh=400,
        vertical_speed_mps=-3.0,
        pitch_deg=-2.5,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.DESCENT


def test_approach_at_altitude_threshold():
    """GIVEN altitude at approach threshold with descent WHEN evaluated THEN returns APPROACH"""
    # GIVEN
    input_data = FlightData(
        altitude_m=1000,
        airspeed_kmh=250,
        vertical_speed_mps=-2.0,
        pitch_deg=-1.5,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.APPROACH


def test_maximum_valid_altitude():
    """GIVEN altitude at maximum valid range WHEN evaluated THEN processes normally"""
    # GIVEN
    input_data = FlightData(
        altitude_m=45000,
        airspeed_kmh=900,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.CRUISE


def test_maximum_valid_airspeed():
    """GIVEN airspeed at maximum valid range WHEN evaluated THEN processes normally"""
    # GIVEN
    input_data = FlightData(
        altitude_m=8000,
        airspeed_kmh=1000,
        vertical_speed_mps=0.5,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.CRUISE