"""
Test Suite - Fault Injection Tests

Tests for system behavior under fault conditions and sensor failures.
"""

import pytest
from flight_phase import FlightData, FlightPhase, evaluate_flight_phase


def test_fault_when_sensor_health_not_ok():
    """GIVEN sensor health is not OK WHEN evaluated THEN returns FAULT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=10000,
        airspeed_kmh=800,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=False
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.FAULT


def test_fault_overrides_ground_phase():
    """GIVEN sensor fault during ground phase WHEN evaluated THEN FAULT takes precedence"""
    # GIVEN
    input_data = FlightData(
        altitude_m=10,
        airspeed_kmh=30,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=False,
        sensor_health_ok=False
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.FAULT


def test_fault_overrides_cruise_phase():
    """GIVEN sensor fault during cruise phase WHEN evaluated THEN FAULT takes precedence"""
    # GIVEN
    input_data = FlightData(
        altitude_m=12000,
        airspeed_kmh=850,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=False
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.FAULT


def test_fault_overrides_takeoff_phase():
    """GIVEN sensor fault during takeoff phase WHEN evaluated THEN FAULT takes precedence"""
    # GIVEN
    input_data = FlightData(
        altitude_m=200,
        airspeed_kmh=150,
        vertical_speed_mps=5.0,
        pitch_deg=12.0,
        autopilot_enabled=False,
        sensor_health_ok=False
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.FAULT


def test_fault_when_no_phase_conditions_match():
    """GIVEN valid inputs but no phase matches WHEN evaluated THEN returns FAULT"""
    # GIVEN - scenario that doesn't match any phase
    input_data = FlightData(
        altitude_m=100,
        airspeed_kmh=200,
        vertical_speed_mps=0.5,
        pitch_deg=1.0,
        autopilot_enabled=False,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.FAULT


def test_fault_when_descending_at_low_altitude_slowly():
    """GIVEN slow descent at low altitude WHEN evaluated THEN may return FAULT if no match"""
    # GIVEN - descending but not fast enough for APPROACH
    input_data = FlightData(
        altitude_m=800,
        airspeed_kmh=200,
        vertical_speed_mps=-0.5,
        pitch_deg=-0.5,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.FAULT