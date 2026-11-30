from .validation import validate_data


def solve(couriers, tasks):
    validate_data(couriers, tasks)
    routes = {c["id"]: [] for c in couriers}
    for index, task in enumerate(tasks):
        routes[couriers[index % len(couriers)]["id"]].append(task["id"])
    return routes
