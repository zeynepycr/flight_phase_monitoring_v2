"""
Test Suite - Invalid Input Tests

Tests for input validation and handling of out-of-range sensor values.
"""

import pytest
from flight_phase import FlightData, FlightPhase, evaluate_flight_phase


def test_invalid_input_when_altitude_below_minimum():
    """GIVEN altitude below valid range WHEN evaluated THEN returns INVALID_INPUT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=-10,
        airspeed_kmh=300,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.INVALID_INPUT


def test_invalid_input_when_altitude_above_maximum():
    """GIVEN altitude above valid range WHEN evaluated THEN returns INVALID_INPUT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=50000,
        airspeed_kmh=800,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.INVALID_INPUT


def test_invalid_input_when_airspeed_below_minimum():
    """GIVEN airspeed below valid range WHEN evaluated THEN returns INVALID_INPUT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=5000,
        airspeed_kmh=-50,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.INVALID_INPUT


def test_invalid_input_when_airspeed_above_maximum():
    """GIVEN airspeed above valid range WHEN evaluated THEN returns INVALID_INPUT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=8000,
        airspeed_kmh=1500,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.INVALID_INPUT


def test_invalid_input_when_vertical_speed_below_minimum():
    """GIVEN vertical speed below valid range WHEN evaluated THEN returns INVALID_INPUT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=5000,
        airspeed_kmh=500,
        vertical_speed_mps=-100.0,
        pitch_deg=-10.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.INVALID_INPUT


def test_invalid_input_when_vertical_speed_above_maximum():
    """GIVEN vertical speed above valid range WHEN evaluated THEN returns INVALID_INPUT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=2000,
        airspeed_kmh=300,
        vertical_speed_mps=75.0,
        pitch_deg=15.0,
        autopilot_enabled=False,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.INVALID_INPUT


def test_invalid_input_when_pitch_below_minimum():
    """GIVEN pitch below valid range WHEN evaluated THEN returns INVALID_INPUT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=3000,
        airspeed_kmh=400,
        vertical_speed_mps=-5.0,
        pitch_deg=-95.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.INVALID_INPUT


def test_invalid_input_when_pitch_above_maximum():
    """GIVEN pitch above valid range WHEN evaluated THEN returns INVALID_INPUT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=1000,
        airspeed_kmh=200,
        vertical_speed_mps=10.0,
        pitch_deg=95.0,
        autopilot_enabled=False,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.INVALID_INPUT


def test_invalid_input_overrides_sensor_fault():
    """GIVEN invalid input AND sensor fault WHEN evaluated THEN INVALID_INPUT takes precedence"""
    # GIVEN
    input_data = FlightData(
        altitude_m=-100,
        airspeed_kmh=300,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=False
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.INVALID_INPUT


def test_invalid_input_when_multiple_parameters_out_of_range():
    """GIVEN multiple parameters out of range WHEN evaluated THEN returns INVALID_INPUT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=60000,
        airspeed_kmh=2000,
        vertical_speed_mps=100.0,
        pitch_deg=120.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.INVALID_INPUT


def test_valid_input_at_altitude_minimum_boundary():
    """GIVEN altitude at minimum valid value WHEN evaluated THEN processes normally"""
    # GIVEN
    input_data = FlightData(
        altitude_m=0,
        airspeed_kmh=0,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=False,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.GROUND


def test_valid_input_at_all_maximum_boundaries():
    """GIVEN all parameters at maximum valid values WHEN evaluated THEN processes normally"""
    # GIVEN
    input_data = FlightData(
        altitude_m=45000,
        airspeed_kmh=1000,
        vertical_speed_mps=50.0,
        pitch_deg=90.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result != FlightPhase.INVALID_INPUT