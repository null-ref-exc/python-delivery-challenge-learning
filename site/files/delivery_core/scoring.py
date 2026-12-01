import math

from .simulator import simulate


def scenario_score(reference_time, solution_time):
    if any(not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0
           for value in (reference_time, solution_time)):
        raise ValueError("Время должно быть конечным и неотрицательным.")
    return 100.0 * max(1, reference_time) / max(1, solution_time)


def mean_score(results):
    return sum(row["score"] for row in results) / len(results) if results else 0.0


def evaluate_routes(scenario, routes):
    couriers, tasks = scenario["couriers"], scenario["tasks"]
    reference = scenario.get("reference_makespan")
    if reference is None:
        raise ValueError("В сценарии отсутствует эталонное время.")
    stats = simulate(couriers, tasks, routes)
    return {**stats, "reference_makespan": reference,
            "score": scenario_score(reference, stats["makespan"])}
