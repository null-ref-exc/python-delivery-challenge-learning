"""In-process evaluator for Pyodide public checks. Never use for private data."""

from copy import deepcopy

from .scoring import evaluate_routes, mean_score


def classify_error(error):
    if isinstance(error, SyntaxError):
        return "syntax"
    if isinstance(error, (ValueError, TypeError, KeyError)):
        return "invalid result"
    return "runtime"


def load_solver(source):
    namespace = {"__builtins__": __builtins__, "__name__": "participant_solution"}
    exec(compile(source, "solution.py", "exec"), namespace, namespace)
    solve = namespace.get("solve")
    if not callable(solve):
        raise ValueError("solution.py должен определять функцию solve(couriers, tasks)")
    return solve


def evaluate_source(source, scenarios):
    rows = []
    try:
        solve = load_solver(source)
    except Exception as error:
        return {"score": 0.0, "scenarios": [{"ok": False, "score": 0.0,
                "error_category": classify_error(error)} for _ in scenarios]}
    for scenario in scenarios:
        couriers, tasks = deepcopy(scenario["couriers"]), deepcopy(scenario["tasks"])
        original = deepcopy((couriers, tasks))
        try:
            routes = solve(couriers, tasks)
            if (couriers, tasks) != original:
                raise ValueError("Решение изменило входные данные")
            rows.append({"ok": True, **evaluate_routes(scenario, routes)})
        except Exception as error:
            rows.append({"ok": False, "score": 0.0,
                         "error_category": classify_error(error)})
    return {"score": mean_score(rows), "scenarios": rows}
