"""
Flight Phase Monitoring Component - Constants

This module defines all thresholds, ranges, and tolerance values used
in flight phase determination logic.
"""

# ============================================================================
# Input Validation Ranges
# ============================================================================

ALTITUDE_MIN_M = 0
ALTITUDE_MAX_M = 45000

AIRSPEED_MIN_KMH = 0
AIRSPEED_MAX_KMH = 1000

VERTICAL_SPEED_MIN_MPS = -50.0
VERTICAL_SPEED_MAX_MPS = 50.0

PITCH_MIN_DEG = -90.0
PITCH_MAX_DEG = 90.0

# ============================================================================
# Flight Phase Determination Thresholds
# ============================================================================

# GROUND phase thresholds
GROUND_ALTITUDE_THRESHOLD_M = 50
GROUND_AIRSPEED_THRESHOLD_KMH = 60

# TAKEOFF phase thresholds
TAKEOFF_ALTITUDE_THRESHOLD_M = 500
TAKEOFF_VERTICAL_SPEED_THRESHOLD_MPS = 3.0
TAKEOFF_PITCH_THRESHOLD_DEG = 8.0

# CLIMB phase threshold
CLIMB_VERTICAL_SPEED_THRESHOLD_MPS = 2.0

# CRUISE phase thresholds
CRUISE_VERTICAL_SPEED_MIN_MPS = -1.0
CRUISE_VERTICAL_SPEED_MAX_MPS = 1.0
CRUISE_ALTITUDE_THRESHOLD_M = 3000

# DESCENT phase thresholds
DESCENT_VERTICAL_SPEED_THRESHOLD_MPS = -2.0
DESCENT_ALTITUDE_THRESHOLD_M = 1000

# APPROACH phase thresholds
APPROACH_ALTITUDE_THRESHOLD_M = 1000
APPROACH_VERTICAL_SPEED_THRESHOLD_MPS = -1.0

# ============================================================================
# Floating-Point Comparison Tolerance
# ============================================================================

# Tolerance for floating-point comparisons to handle precision issues
FLOAT_TOLERANCE = 1e-6