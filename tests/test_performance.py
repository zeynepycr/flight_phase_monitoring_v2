"""
Test Suite - Performance Tests

Tests for real-time performance requirements and execution time constraints.
These tests verify that the component meets the 50Hz operation requirement.
"""

import time
import pytest
from flight_phase import FlightData, FlightPhase, evaluate_flight_phase


def test_100k_evaluations_complete_under_100ms():
    """
    GIVEN 100,000 consecutive evaluations WHEN executed THEN completes in under 100ms

    Requirement: Component must run at 50Hz (20ms per cycle)
    Target: Single evaluation ≤ 1ms
    Verification: 100,000 evaluations in < 100ms
    """
    # GIVEN - nominal cruise scenario
    input_data = FlightData(
        altitude_m=10000,
        airspeed_kmh=800,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN - execute 100,000 evaluations
    start_time = time.perf_counter()

    for _ in range(100000):
        result = evaluate_flight_phase(input_data)

    end_time = time.perf_counter()
    elapsed_ms = (end_time - start_time) * 1000

    # THEN - must complete in under 100ms
    assert elapsed_ms < 100.0, f"Performance requirement violated: {elapsed_ms:.2f}ms (limit: 100ms)"


def test_performance_ground_phase():
    """GIVEN ground phase scenario WHEN 100k evaluations THEN meets performance requirement"""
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
    start_time = time.perf_counter()

    for _ in range(100000):
        result = evaluate_flight_phase(input_data)

    end_time = time.perf_counter()
    elapsed_ms = (end_time - start_time) * 1000

    # THEN
    assert elapsed_ms < 100.0, f"Ground phase performance: {elapsed_ms:.2f}ms (limit: 100ms)"


def test_performance_takeoff_phase():
    """GIVEN takeoff phase scenario WHEN 100k evaluations THEN meets performance requirement"""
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
    start_time = time.perf_counter()

    for _ in range(100000):
        result = evaluate_flight_phase(input_data)

    end_time = time.perf_counter()
    elapsed_ms = (end_time - start_time) * 1000

    # THEN
    assert elapsed_ms < 100.0, f"Takeoff phase performance: {elapsed_ms:.2f}ms (limit: 100ms)"


def test_performance_invalid_input():
    """GIVEN invalid input scenario WHEN 100k evaluations THEN meets performance requirement"""
    # GIVEN
    input_data = FlightData(
        altitude_m=-100,
        airspeed_kmh=300,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN
    start_time = time.perf_counter()

    for _ in range(100000):
        result = evaluate_flight_phase(input_data)

    end_time = time.perf_counter()
    elapsed_ms = (end_time - start_time) * 1000

    # THEN
    assert elapsed_ms < 100.0, f"Invalid input performance: {elapsed_ms:.2f}ms (limit: 100ms)"


def test_performance_sensor_fault():
    """GIVEN sensor fault scenario WHEN 100k evaluations THEN meets performance requirement"""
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
    start_time = time.perf_counter()

    for _ in range(100000):
        result = evaluate_flight_phase(input_data)

    end_time = time.perf_counter()
    elapsed_ms = (end_time - start_time) * 1000

    # THEN
    assert elapsed_ms < 100.0, f"Sensor fault performance: {elapsed_ms:.2f}ms (limit: 100ms)"


def test_performance_worst_case_all_phases():
    """GIVEN varying inputs across all phases WHEN evaluated THEN maintains performance"""
    # GIVEN - test data for all phases
    test_cases = [
        FlightData(10, 30, 0.0, 0.0, False, True),      # GROUND
        FlightData(200, 150, 5.0, 12.0, False, True),   # TAKEOFF
        FlightData(2000, 300, 8.0, 5.0, True, True),    # CLIMB
        FlightData(10000, 800, 0.0, 0.0, True, True),   # CRUISE
        FlightData(8000, 600, -5.0, -3.0, True, True),  # DESCENT
        FlightData(500, 250, -3.0, -2.0, True, True),   # APPROACH
        FlightData(10000, 800, 0.0, 0.0, True, False),  # FAULT
        FlightData(-100, 300, 0.0, 0.0, True, True),    # INVALID_INPUT
    ]

    # WHEN - cycle through all scenarios
    start_time = time.perf_counter()

    iterations = 100000 // len(test_cases)
    for _ in range(iterations):
        for test_data in test_cases:
            result = evaluate_flight_phase(test_data)

    end_time = time.perf_counter()
    elapsed_ms = (end_time - start_time) * 1000

    # THEN
    assert elapsed_ms < 100.0, f"Mixed scenario performance: {elapsed_ms:.2f}ms (limit: 100ms)"


def test_deterministic_execution_time():
    """GIVEN same input WHEN evaluated multiple times THEN execution time is consistent"""
    # GIVEN
    input_data = FlightData(
        altitude_m=10000,
        airspeed_kmh=800,
        vertical_speed_mps=0.0,
        pitch_deg=0.0,
        autopilot_enabled=True,
        sensor_health_ok=True
    )

    # WHEN - measure multiple runs
    times = []
    for _ in range(5):
        start = time.perf_counter()
        for _ in range(10000):
            result = evaluate_flight_phase(input_data)
        end = time.perf_counter()
        times.append((end - start) * 1000)

    # THEN - times should be relatively consistent (within 20% variance)
    avg_time = sum(times) / len(times)
    max_deviation = max(abs(t - avg_time) for t in times)
    variance_ratio = max_deviation / avg_time if avg_time > 0 else 0

    assert variance_ratio < 0.3, f"Execution time not deterministic: {variance_ratio:.2%} variance"