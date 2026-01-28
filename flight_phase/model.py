from dataclasses import dataclass
from enum import Enum, auto


class FlightPhase(Enum):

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

    altitude_m: int
    airspeed_kmh: int
    vertical_speed_mps: float
    pitch_deg: float
    autopilot_enabled: bool
    sensor_health_ok: bool