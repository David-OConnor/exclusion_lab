from dataclasses import dataclass
from enum import Enum, auto
from typing import Tuple
import matplotlib.pyplot as plt

import numpy as np

type Points = list[Tuple[int, int]]

colors = [
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
    (255, 255, 0),
]

class Spin(Enum):
    Up = auto()
    Down = auto()

@dataclass
class Pattern:
    color: int
    spin: Spin
    points: Points

def make_pattern_a() -> Pattern:
    # A simplish plus-shaped pattern
    return Pattern(0, Spin.Up, [
        # Inner layer
        (0, 0),
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1),

        # Next layer
        (3, 0),
        (0, 3),
        (-3, 0),
        (0, -3),
        (2, 2),
        (2, -1),
        (-2, 2),
        (-2, -2)
    ])


def plot(patterns: list[Pattern]) -> None:
    fig, ax = plt.subplots()
    ax.set_title("Exclusion patterns")
    ax.set_xlabel("x")
    ax.set_ylabel("y")

    all_x: list[int] = []
    all_y: list[int] = []

    for i, pattern in enumerate(patterns):
        if not pattern.points:
            continue

        xs = [p[0] for p in pattern.points]
        ys = [p[1] for p in pattern.points]
        rgb = tuple(np.array(colors[pattern.color], dtype=float) / 255.0)

        marker = "^" if pattern.spin is Spin.Up else "v"
        ax.scatter(
            xs,
            ys,
            c=[rgb],
            marker=marker,
            s=70,
            alpha=0.9,
            label=f"{pattern.spin.name} #{i} (color {pattern.color})",
        )

        all_x.extend(xs)
        all_y.extend(ys)

    if all_x:
        pad = 1
        ax.set_xlim(min(all_x) - pad, max(all_x) + pad)
        ax.set_ylim(min(all_y) - pad, max(all_y) + pad)

    ax.axhline(0, color=(0.75, 0.75, 0.75), linewidth=1)
    ax.axvline(0, color=(0.75, 0.75, 0.75), linewidth=1)
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True, linestyle=":", linewidth=0.7)

    if len(patterns) > 1:
        ax.legend(loc="best")

    plt.show()


def deconflict(pattern: Pattern, existing: list[Pattern]) -> Points:
    """A core part of this experiment; defines the deconfliction/exclusion rules."""
    # todo: Do we want existing patterns to be fixed, or can we move them to deconflict?
    # todo: Maybe return new versions of existing too if they move, or mutate

    result = []

    points_existing = []
    for pat in existing:
        for point in pat.points:
            points_existing.append(point)
    points_existing = set(points_existing)

    for pt in pattern.points:
        if pt in points_existing:
            spot_found = False
            # Our simple rule
            while not spot_found:
                # Can't mutate tuples; convert to/from list
                pt = list(pt)
                pt[0] += 1
                pt = tuple(pt)

                if pt not in points_existing:
                    spot_found = True
                    result.append(pt)

        else:
            result.append(pt)

    return result



def main():
    patterns = [make_pattern_a()]

    pattern_to_add = make_pattern_a()
    pattern_to_add.color = 1

    deconflicted = deconflict(pattern_to_add, patterns)
    pattern_to_add.points = deconflicted

    patterns_to_plot = patterns
    patterns_to_plot.append(pattern_to_add)

    plot(patterns_to_plot)



if __name__ == "__main__":
    main()
