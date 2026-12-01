"""Optional matplotlib visualization used by JupyterLite public checks."""

import matplotlib.pyplot as plt

from .simulator import simulate


def visualize(couriers, tasks=None, routes=None):
    if isinstance(couriers, dict) and tasks is None:
        result = couriers
        row = result["scenarios"][0] if "scenarios" in result else result
        if not row.get("ok", True):
            raise ValueError(row.get("error", "Некорректное решение."))
        couriers, tasks, routes = row["couriers"], row["tasks"], row["routes"]
    stats = simulate(couriers, tasks, routes)
    by_id = {task["id"]: task for task in tasks}
    fig, (ax, panel) = plt.subplots(1, 2, figsize=(12, 6), gridspec_kw={"width_ratios": [2, 1]})
    ax.scatter([task["x"] for task in tasks], [task["y"] for task in tasks], c="#64748b", s=28)
    colors = plt.get_cmap("tab20")
    rows = []
    for index, courier in enumerate(couriers):
        cid, color = courier["id"], colors(index % 20)
        ax.scatter(courier["x"], courier["y"], c=[color], marker="*", s=220, edgecolor="black")
        position = courier
        for task_id in routes[cid]:
            target = by_id[task_id]
            ax.plot([position["x"], target["x"], target["x"]],
                    [position["y"], position["y"], target["y"]], color=color, alpha=.75)
            position = target
        rows.append([cid, stats["task_counts"][cid], stats["route_times"][cid]])
    ax.set(title="Python Delivery Challenge", xlabel="X", ylabel="Y")
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(alpha=.2)
    panel.axis("off")
    panel.set_title(f'Makespan: {stats["makespan"]}', loc="left")
    panel.table(cellText=rows, colLabels=["Курьер", "Заказов", "Время"], loc="center")
    fig.tight_layout()
    return fig
