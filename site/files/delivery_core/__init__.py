"""Pure, deterministic challenge engine shared by browser and server."""

from .baseline import solve as baseline
from .browser import evaluate_source
from .scoring import evaluate_routes, mean_score, scenario_score
from .simulator import distance, simulate
from .validation import ValidationError, validate_data, validate_routes

__all__ = ["ValidationError", "baseline", "distance", "evaluate_routes",
           "evaluate_source", "mean_score", "scenario_score", "simulate",
           "validate_data", "validate_routes"]
__version__ = "2.0.0"
