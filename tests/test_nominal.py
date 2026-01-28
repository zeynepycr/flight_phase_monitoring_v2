"""
Test Suite - Nominal Cases

Tests for expected flight phase behavior under normal operating conditions.
"""

import pytest
from flight_phase import FlightData, FlightPhase, evaluate_flight_phase


def test_ground_phase_when_altitude_and_speed_low():
    """GIVEN aircraft is stationary on ground WHEN evaluated THEN returns GROUND"""
    # GIVEN
    input_data = FlightData(
        altitude_m=10,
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


def test_ground_phase_when_at_zero_altitude_and_speed():
    """GIVEN aircraft is at rest at zero altitude WHEN evaluated THEN returns GROUND"""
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


def test_takeoff_phase_when_climbing_from_low_altitude():
    """GIVEN aircraft is accelerating upward at low altitude with positive pitch WHEN evaluated THEN returns TAKEOFF"""
    # GIVEN
    input_data = FlightData(
        altitude_m=200,
        airspeed_kmh=150,
        vertical_speed_mps=5.0,
        pitch_deg=12.0,
        autopilot_enabled=False,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.TAKEOFF


def test_climb_phase_when_ascending_at_moderate_altitude():
    """GIVEN aircraft is climbing steadily at moderate altitude WHEN evaluated THEN returns CLIMB"""
    # GIVEN
    input_data = FlightData(
        altitude_m=2000,
        airspeed_kmh=300,
        vertical_speed_mps=8.0,
        pitch_deg=5.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.CLIMB


def test_cruise_phase_when_level_flight_at_high_altitude():
    """GIVEN aircraft is in level flight at cruise altitude WHEN evaluated THEN returns CRUISE"""
    # GIVEN
    input_data = FlightData(
        altitude_m=10000,
        airspeed_kmh=850,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.CRUISE


def test_cruise_phase_with_slight_vertical_movement():
    """GIVEN aircraft has minimal vertical speed at cruise altitude WHEN evaluated THEN returns CRUISE"""
    # GIVEN
    input_data = FlightData(
        altitude_m=12000,
        airspeed_kmh=800,
        vertical_speed_mps=0.5,
        pitch_deg=0.5,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.CRUISE


def test_descent_phase_when_descending_at_high_altitude():
    """GIVEN aircraft is descending at high altitude WHEN evaluated THEN returns DESCENT"""
    # GIVEN
    input_data = FlightData(
        altitude_m=8000,
        airspeed_kmh=600,
        vertical_speed_mps=-5.0,
        pitch_deg=-3.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.DESCENT


def test_approach_phase_when_descending_at_low_altitude():
    """GIVEN aircraft is descending below approach threshold WHEN evaluated THEN returns APPROACH"""
    # GIVEN
    input_data = FlightData(
        altitude_m=500,
        airspeed_kmh=250,
        vertical_speed_mps=-3.0,
        pitch_deg=-2.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    result = evaluate_flight_phase(input_data)

    # THEN
    assert result == FlightPhase.APPROACH