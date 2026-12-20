"""Three-dot + reservoir: constant-interaction reference and QArray demo.

Modes
-----
python code/qarray_3qd_reference.py --reference-only
python code/qarray_3qd_reference.py

The numerical CI parameters and QArray capacitances are two *different*
demonstration parametrizations. Their outputs are NOT point-by-point
identical without first fitting an equivalent capacitance matrix.
"""
from __future__ import annotations

import argparse
from itertools import product
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Energies in meV. Gates move onsite energies through an effective lever arm.
U = np.array([5.0, 5.0, 5.0])
UINTER = np.array([[0.0, 0.5, 0.1],
                   [0.5, 0.0, 0.5],
                   [0.1, 0.5, 0.0]])
EPS0 = np.array([-1.1, -1.5, -6.0])
A = np.array([[1.0, 0.08], [0.08, 1.0], [0.04, 0.03]])
TARGET_STATES = ((1, 0, 1), (0, 1, 1), (0, 0, 2))


def candidate_states(max_per_dot=4):
    return np.asarray(list(product(range(max_per_dot + 1), repeat=3)),
                      dtype=int)


def ci_energy(n, delta_v):
    """Return energies for all n candidates and voltage points.

    n: (n_states,3), delta_v: (..., 2), result: (..., n_states)
    """
    eps = EPS0 - np.einsum("ij,...j->...i", A, delta_v)
    local = .5 * np.sum(U * n * (n - 1), axis=-1)
    coulomb = .5 * np.einsum("...i,ij,...j->...", n, UINTER, n)
    return np.einsum("...i,si->...s", eps, n) + local + coulomb


def reference_ground_states(delta_v, closed=False, total=2):
    states = candidate_states(4)
    if closed:
        states = states[np.sum(states, axis=1) == total]
    energy = ci_energy(states, delta_v)
    idx = np.argmin(energy, axis=-1)
    return states[idx]


def count_selected(n):
    return {s: int(np.sum(np.all(n == s, axis=-1))) for s in TARGET_STATES}


def state_code(n):
    return 25 * n[..., 0] + 5 * n[..., 1] + n[..., 2]


def show_maps(n1, n2, bounds, filename, titles):
    fig, axes = plt.subplots(1, 2, figsize=(10.6, 4.5), constrained_layout=True)
    for ax, n, title in zip(axes, (n1, n2), titles):
        image = ax.imshow(state_code(n), origin="lower", interpolation="nearest",
                          extent=bounds, aspect="auto", cmap="viridis")
        ax.set_title(title)
        ax.set_xlabel("Gate axis 1 (arb. units)")
        ax.set_ylabel("Gate axis 2 (arb. units)")
        fig.colorbar(image, ax=ax, label="25 n1 + 5 n2 + n3")
    Path(filename).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(filename, dpi=170)
    plt.close(fig)


def run_reference(outdir):
    x = np.linspace(-3.0, 3.0, 151)
    y = np.linspace(-3.0, 3.0, 151)
    xx, yy = np.meshgrid(x, y, indexing="xy")
    vg = np.stack((xx, yy), axis=-1)
    opened = reference_ground_states(vg, closed=False)
    closed = reference_ground_states(vg, closed=True, total=2)
    assert closed.shape == (151, 151, 3)
    assert np.all(closed.sum(axis=-1) == 2)
    assert set(TARGET_STATES).issubset(set(map(tuple, closed.reshape(-1, 3))))
    show_maps(opened, closed, (-3, 3, -3, 3),
              outdir / "3qd_reference_open_closed.png",
              ("Open (reference CI)", "Closed, N=2 (reference CI)"))
    print("Reference target state pixels:", count_selected(closed))
    return opened, closed


def run_qarray(outdir):
    try:
        from qarray import DotArray
    except ImportError as exc:
        raise SystemExit("Install QArray using: python -m pip install qarray") from exc
    # Non-Maxwell capacitance convention, deliberately illustrative only.
    model = DotArray(
        Cdd=[[0., .15, .04], [.15, 0., .15], [.04, .15, 0.]],
        Cgd=[[1., .12, .04], [.08, 1., .12], [.04, .12, 1.]],
        charge_carrier="electron", implementation="python", T=0,
    )
    # Center the sweep at a chosen two-charge region; QArray chooses its own
    # energy normalization, distinct from the reference above.
    center = np.asarray(model.optimal_Vg([0, 1, 1]), dtype=float)
    x = np.linspace(-1.2, 1.2, 121)
    y = np.linspace(-1.2, 1.2, 121)
    xx, yy = np.meshgrid(x, y, indexing="xy")
    vg = center + np.stack((xx, yy, np.zeros_like(xx)), axis=-1)
    opened = model.ground_state_open(vg)
    closed = model.ground_state_closed(vg, n_charges=2)
    assert np.all(closed.sum(axis=-1) == 2)
    show_maps(opened, closed, (-1.2, 1.2, -1.2, 1.2),
              outdir / "3qd_qarray_open_closed.png",
              ("Open (QArray)", "Closed, N=2 (QArray)"))
    print("QArray target state pixels:", count_selected(closed))
    print("QArray API shape:", opened.shape, closed.shape)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reference-only", action="store_true")
    parser.add_argument("--outdir", default="figs/new")
    args = parser.parse_args()
    outdir = Path(args.outdir)
    run_reference(outdir)
    if not args.reference_only:
        run_qarray(outdir)


if __name__ == "__main__":
    main()
