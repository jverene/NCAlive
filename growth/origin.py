"""The tag that says what made a run, and the files a run is written to.

A run goes to results/growth/<setting>/<layout>/<run>/. Its tag, origin.json, says that the network is
simulated, and names the rule, the setting, the lattice and its layout, the start and its seed, the code and
the date. Simulated networks are never mixed with real data, as DATASETS.md requires. Beside the tag go the
summary, the segments, the junctions and the trace. The tag is written last, and a folder without one is
refused, on writing and on reading.
"""
import csv
import json
import os
import subprocess
import time

from growth import lattice, measure, rule

SIMULATED = "simulated: a network grown by the designed rule of Notes 04, Proposition 13"
FILES = ("edges.csv", "junctions.csv", "trace.csv", "summary.json", "origin.json")


def code():
    """The last commit that changed the growth package, and whether it has changes that are not committed.
    The head of the repository is not taken: it moves whenever a note is committed, which can happen while
    runs are being made, and it is the package that made them."""
    here = os.path.dirname(os.path.abspath(__file__))

    def git(*args):
        return subprocess.run(["git", *args], cwd=here, capture_output=True, text=True, check=True).stdout

    try:
        return dict(commit=git("log", "-1", "--format=%H", "--", ".").strip() or None,
                    uncommitted=bool(git("status", "--porcelain", "--", ".").strip()))
    except (OSError, subprocess.CalledProcessError):
        return dict(commit=None, uncommitted=None)


def tag(name, setting, layout_name, seed, low=0.3, high=0.7, step=0.5, rise_tol=1e-12, pressure_tol=1e-14,
        curve_tol=1e-8, max_steps=5000, diagonals=False):
    """What a run has to state about itself: its origin, the setting, the rule and how it was taken forward,
    the lattice and its layout, the start and its seed, the code and the date."""
    if layout_name not in lattice.LAYOUTS:
        raise ValueError("no layout named " + layout_name)
    spec = lattice.LAYOUTS[layout_name]
    return {
        "origin": SIMULATED,
        "setting": {"name": name, "conductance exponent": setting.gamma, "cost exponent": setting.beta,
                    "cost coefficient": setting.lam, "predicted exponent": setting.alpha,
                    "predicted kappa": setting.kappa, "floor": setting.floor, "cap": setting.cap},
        "rule": {"step": step, "step halved while it would raise the cost by more than": rise_tol,
                 "pressures solved until no flow changes by more than": pressure_tol,
                 "run stopped when": "every segment inside the box is on the curve to %g relative, "
                                     "or no segment moves, or %d steps are taken" % (curve_tol, max_steps),
                 "rest state nudged": "in these settings, count times by size up or down at random on every segment, "
                                      "and the rule taken on from there: %s" % {n: dict(p) for n, p in sorted(rule.NUDGES.items())}},
        "lattice": {"rows": spec["rows"], "cols": spec["cols"], "shape": lattice.layout(layout_name, diagonals).describe()},
        "layout": {"name": layout_name, "feed": list(spec["feed"]),
                   "drains": [[cell[0], cell[1], share] for cell, share in spec["drains"]]},
        "start": {"widths": "drawn uniformly between low and high", "low": low, "high": high, "seed": seed},
        "code": code(),
        "date": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }


def place(root, name, layout_name, run):
    """The folder of a run: results/growth/<setting>/<layout>/<run>. A folder that already holds a run is
    refused, so that no result is written over."""
    path = os.path.join(root, "results", "growth", name, layout_name, run)
    if os.path.exists(os.path.join(path, "origin.json")):
        raise ValueError("a run is already in " + os.path.relpath(path, root))
    return path


def write(path, origin, growth, rows, seconds, nudges=()):
    """Write the segments, the junctions, the trace and the summary of a run, and last its tag. Returns the
    summary. A run is not written without a tag that says it is simulated. The nudges are what the rule came
    to from the rest state of the run after it was nudged; nudge_fell is the greatest fall of their costs
    below the cost at rest, and naught when they did not fall."""
    if origin.get("origin") != SIMULATED:
        raise ValueError("a run is not written without a tag that says it is simulated")
    if rows[-1][0] != growth.steps:
        rows = rows + [growth.row()]                    # the state the run stopped in
    lat, setting, w, q = growth.lattice, growth.setting, growth.widths, growth.flows
    os.makedirs(path, exist_ok=True)

    def state(u):
        return "floor" if u <= setting.floor else "cap" if u >= setting.cap else "inside"

    with open(os.path.join(path, "edges.csv"), "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["segment", "ax", "ay", "bx", "by", "width", "state", "flow", "kappa"])
        for k, (a, b) in enumerate(lat.edges):
            (ax, ay), (bx, by) = (lat.xy(a), lat.xy(b)) if lat.rows is not None else (("", ""), ("", ""))
            out.writerow([k, ax, ay, bx, by, w[k], state(w[k]), q[k], abs(q[k]) / w[k] ** setting.alpha if state(w[k]) == "inside" else ""])
    with open(os.path.join(path, "junctions.csv"), "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["node", "trunk", "children", "x", "y", "residual", "tie", "wrong_trunk"])
        for j in measure.junctions(lat, setting, w, q):
            out.writerow([j["node"], j["trunk"], " ".join(map(str, j["children"])), j["x"], j["y"], j["residual"], int(j["tie"]), int(j["wrong_trunk"])])

    summary = dict(measure.measure(growth), steps=growth.steps, stopped_because=growth.stopped,
                   halvings=growth.halvings, rises_within_tolerance=growth.rises, largest_rise=growth.largest_rise,
                   sweeps=growth.sweeps, step_least=growth.step_least, step_final=growth.step_size,
                   nudges=list(nudges), nudge_fell=max([0.0] + [growth.cost - n["cost"] for n in nudges]),
                   cost_at_start=rows[0][1], seconds=round(seconds, 3))
    with open(os.path.join(path, "trace.csv"), "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["step", "cost", "inside", "at_floor", "at_cap", "off_curve"])
        out.writerows(rows)
    with open(os.path.join(path, "summary.json"), "w") as f:
        json.dump(summary, f, indent=1, sort_keys=True)
        f.write("\n")
    with open(os.path.join(path, "origin.json"), "w") as f:
        json.dump(origin, f, indent=1, sort_keys=True)
        f.write("\n")
    return summary


def read(path):
    """The tag and the summary of a run. A folder without a tag is not a run."""
    try:
        with open(os.path.join(path, "origin.json")) as f:
            origin = json.load(f)
        with open(os.path.join(path, "summary.json")) as f:
            summary = json.load(f)
    except FileNotFoundError:
        raise ValueError("not a run, it has no tag: " + os.path.basename(path)) from None
    if origin.get("origin") != SIMULATED:
        raise ValueError("the tag does not say that the run is simulated")
    return origin, summary


def table(path, name):
    """One of the tables of a run, each row a dict of strings."""
    with open(os.path.join(path, name), newline="") as f:
        return list(csv.DictReader(f))
