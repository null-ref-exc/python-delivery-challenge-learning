from .validation import validate_routes


def distance(a, b):
    return abs(a["x"] - b["x"]) + abs(a["y"] - b["y"])


def simulate(couriers, tasks, routes):
    validate_routes(couriers, tasks, routes)
    by_id = {t["id"]: t for t in tasks}
    times, counts = {}, {}
    for courier in couriers:
        position, elapsed = courier, 0
        for task_id in routes[courier["id"]]:
            target = by_id[task_id]
            elapsed += distance(position, target)
            position = target
        times[courier["id"]] = elapsed
        counts[courier["id"]] = len(routes[courier["id"]])
    return {"route_times": times, "task_counts": counts,
            "makespan": max(times.values()), "total_distance": sum(times.values())}
