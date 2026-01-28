"""
Flight Phase Monitoring Component - Data Models

This module defines the core data structures for the flight phase monitoring system.
"""

from dataclasses import dataclass
from enum import Enum, auto


class FlightPhase(Enum):
    """Enumeration of all possible flight phases and states."""
    GROUND = auto()
    TAKEOFF = auto()
    CLIMB = auto()
    CRUISE = auto()
    DESCENT = auto()
    APPROACH = auto()
    FAULT = auto()
    INVALID_INPUT = auto()


@dataclass(frozen=True)
class FlightData:
    """
    Immutable data structure representing flight sensor inputs.

    All fields must be within their valid physical ranges for processing.
    """
    altitude_m: int
    airspeed_kmh: int
    vertical_speed_mps: float
    pitch_deg: float
    autopilot_enabled: bool
    sensor_health_ok: bool