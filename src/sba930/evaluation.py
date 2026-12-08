"""A simple baseline; learners implement and justify additional metrics."""
import math
from .data import Observation


def naive_forecast(history: list[Observation]) -> float:
    """Persistence baseline: forecast the last observed value."""
    if not history:
        raise ValueError("History cannot be empty")
    return history[-1].value


def absolute_error(actual: float, forecast: float) -> float:
    if not all(math.isfinite(x) for x in (actual, forecast)):
        raise ValueError("Actual and forecast must be finite")
    return abs(actual - forecast)


def mean_absolute_error(actuals: list[float], forecasts: list[float]) -> float:
    if len(actuals) != len(forecasts):
        raise ValueError("actuals and forecasts must have the same length")
    if not actuals:
        raise ValueError("actuals and forecasts must not be empty")
    errors = [absolute_error(a, f) for a, f in zip(actuals, forecasts)]
    return sum(errors) / len(errors)


def root_mean_squared_error(actuals: list[float], forecasts: list[float]) -> float:
    if len(actuals) != len(forecasts):
        raise ValueError("actuals and forecasts must have the same length")
    if not actuals:
        raise ValueError("actuals and forecasts must not be empty")
    squared_errors = [absolute_error(
        a, f) ** 2 for a, f in zip(actuals, forecasts)]
    return math.sqrt(sum(squared_errors) / len(squared_errors))
