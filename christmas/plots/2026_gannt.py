"""

Gantt chart for the Herzmann family's 2026 activities.
"""

from calendar import month_abbr
from datetime import date
from itertools import cycle
from pathlib import Path
from textwrap import fill
from typing import Any

from matplotlib.figure import Figure

ACTIVITIES: dict[str, list[list[Any]]] = {
    "Charlotte": [
        [date(2026, 4, 1), date(2026, 6, 1), "Soccer"],
        [date(2026, 8, 1), date(2026, 10, 31), "Soccer"],
        [date(2026, 12, 1), date(2026, 12, 31), "Soccer"],
        [date(2026, 1, 1), date(2026, 2, 14), "Soccer"],
        [date(2026, 12, 1), date(2026, 12, 31), "Volleyball"],
        [date(2026, 1, 1), date(2026, 5, 15), "Volleyball"],
        [date(2026, 10, 15), date(2026, 12, 31), "Basketball"],
        [date(2026, 1, 1), date(2026, 2, 10), "Basketball"],
    ],
    "Robert": [
        [date(2026, 1, 1), date(2026, 12, 31), "Bickering"],
        [date(2026, 1, 1), date(2026, 5, 31), "Piano"],
        [date(2026, 9, 1), date(2026, 12, 31), "Piano"],
        [date(2026, 1, 1), date(2026, 2, 10), "Basketball"],
        [date(2026, 10, 15), date(2026, 12, 31), "Basketball"],
        [date(2026, 9, 25), date(2026, 12, 8), "Robotics"],
        [date(2026, 9, 10), date(2026, 11, 20), "Mock Trial"],
        [date(2026, 1, 1), date(2026, 5, 1), "Band"],
        [date(2026, 9, 1), date(2026, 12, 31), "Band"],
    ],
    "Maggie": [
        [date(2026, 1, 1), date(2026, 5, 12), "Dance"],
        [date(2026, 10, 1), date(2026, 12, 31), "Dance"],
        [date(2026, 1, 1), date(2026, 4, 8), "Volleyball"],
        [date(2026, 8, 21), date(2026, 9, 26), "Volleyball"],
        [date(2026, 10, 4), date(2026, 12, 31), "Volleyball"],
        [date(2026, 6, 1), date(2026, 8, 10), "Lifting"],
        [date(2026, 1, 1), date(2026, 5, 1), "Band"],
        [date(2026, 9, 1), date(2026, 12, 31), "Band"],
    ],
    "Mom": [
        [date(2026, 1, 1), date(2026, 12, 31), "Ordering Life for Four Kids"],
    ],
    "Dad": [
        [date(2026, 1, 1), date(2026, 12, 31), "Chauffeur Children"],
    ],
}


def main():
    """Go Main Go..."""
    background = "#183956"
    grid = "#2879ad"
    colors = ["#ffc45c", "#c5d766", "#ff9470", "#4bc0dc", "#ff6d7f"]
    year_start = date(2026, 1, 1)
    year_end = date(2027, 1, 1)
    month_starts = [date(2026, month, 1) for month in range(1, 13)]
    month_edges = [(day - year_start).days for day in month_starts]
    month_edges.append((year_end - year_start).days)

    fig = Figure(figsize=(6, 5.5), facecolor=background)
    ax = fig.add_axes((0.25, 0.03, 0.73, 0.89), facecolor=background)
    fig.text(
        0.07,
        0.988,
        "Gannt Stop\nWon't Stop",
        ha="left",
        va="top",
        color="white",
        fontsize=10,
        weight="bold",
    )

    for edge in month_edges:
        ax.axvline(edge, color=grid, linewidth=0.7, zorder=0)
    ax.set_xticks(
        [
            (start + end) / 2
            for start, end in zip(month_edges, month_edges[1:])
        ],
        labels=month_abbr[1:],
    )
    ax.xaxis.tick_top()
    ax.tick_params(axis="x", colors="white", labelsize=10, length=0, pad=4)
    ax.set_yticks([])
    ax.set_xlim(0, month_edges[-1])

    row = 0.0
    for (person, activities), color in zip(ACTIVITIES.items(), cycle(colors)):
        group_start = row
        ax.plot(
            [-0.24, 1],
            [row, row],
            transform=ax.get_yaxis_transform(),
            color=grid,
            linewidth=0.7,
            clip_on=False,
            zorder=0,
        )
        row += 0.15
        for activity in dict.fromkeys(item[2] for item in activities):
            label = fill(activity, width=16)
            height = 0.8 + label.count("\n") * 0.5
            center = row + height / 2
            ax.text(
                -0.02,
                center,
                label,
                transform=ax.get_yaxis_transform(),
                ha="right",
                va="center",
                color="white",
                fontsize=10 if "\n" in label else 11,
            )
            for start, end, name in activities:
                if name == activity:
                    ax.plot(
                        [(start - year_start).days, (end - year_start).days],
                        [center, center],
                        color=color,
                        linewidth=8,
                        solid_capstyle="round",
                    )
            row += height
        row += 0.15
        ax.text(
            -0.29,
            (group_start + row) / 2,
            person,
            transform=ax.get_yaxis_transform(),
            rotation=90,
            ha="center",
            va="center",
            color="white",
            fontsize=10,
            weight="bold",
        )

    ax.plot(
        [-0.24, 0],
        [row, row],
        transform=ax.get_yaxis_transform(),
        color=grid,
        linewidth=0.7,
        clip_on=False,
        zorder=0,
    )
    ax.plot(
        [-0.24, -0.24],
        [0, row],
        transform=ax.get_yaxis_transform(),
        color=grid,
        linewidth=0.7,
        clip_on=False,
        zorder=0,
    )
    ax.set_ylim(row, 0)
    for spine in ax.spines.values():
        spine.set_color(grid)

    output = Path(__file__).with_suffix("")
    fig.savefig(output.with_suffix(".png"), dpi=160, facecolor=background)
    fig.savefig(output.with_suffix(".eps"), facecolor=background)


if __name__ == "__main__":
    main()
