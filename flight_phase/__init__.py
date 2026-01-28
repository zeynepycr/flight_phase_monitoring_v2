"""
Flight Phase Monitoring Component

A deterministic, safety-critical avionics component for real-time
flight phase determination based on sensor data.
"""

from flight_phase.model import FlightData, FlightPhase
from flight_phase.evaluator import evaluate_flight_phase

__all__ = ['FlightData', 'FlightPhase', 'evaluate_flight_phase']