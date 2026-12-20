"""Small, dependency-light quantum-algorithm examples for the C109 book.

Deutsch's 1-bit promise problem, and Grover's search for 11 among 4 choices.
No quantum SDK required: just NumPy, optionally Matplotlib to save a figure.
"""
from pathlib import Path
import numpy as np

I = np.eye(2, dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
e0 = np.array([1, 0], dtype=complex)
e1 = np.array([0, 1], dtype=complex)


def deutsch(f):
    """f is tuple (f(0), f(1)); returns x-measurement probabilities."""
    assert len(f) == 2 and set(f).issubset({0, 1})
    oracle = np.zeros((4, 4), dtype=complex)
    for x in (0, 1):
        for y in (0, 1):
            oracle[2 * x + (y ^ f[x]), 2 * x + y] = 1
    psi = np.kron(H, H) @ np.kron(e0, e1)
    psi = np.kron(H, I) @ oracle @ psi
    return np.array([np.sum(np.abs(psi[:2])**2),
                     np.sum(np.abs(psi[2:])**2)])


def grover(n=4, answer=3):
    """Single Grover iteration from a uniform state; return all amplitudes."""
    assert n >= 2 and 0 <= answer < n
    s = np.ones(n, dtype=complex) / np.sqrt(n)
    O = np.eye(n, dtype=complex)
    O[answer, answer] = -1
    D = 2 * np.outer(s, s.conj()) - np.eye(n)
    return s, O @ s, D @ O @ s


def main():
    print("Deutsch constant f(0)=f(1)=0 =>", deutsch((0, 0)))
    print("Deutsch balanced f(0)=0 f(1)=1 =>", deutsch((0, 1)))
    start, marked, final = grover()
    print("Grover amplitudes:")
    for label, amps in zip(("start", "oracle", "diffusion"),
                           (start, marked, final)):
        print(label, np.around(amps.real, 6))
    assert np.allclose(deutsch((0, 0)), [1, 0])
    assert np.allclose(deutsch((0, 1)), [0, 1])
    assert np.allclose(np.abs(final)**2, [0, 0, 0, 1])
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib unavailable; figure skipped")
        return
    labels = ["start", "oracle", "diffusion"]
    states = ("00", "01", "10", "11")
    fig, ax = plt.subplots(figsize=(7.2, 4))
    x = np.arange(3)
    width = 0.19
    amplitudes = np.stack([start.real, marked.real, final.real])
    for state_i, state in enumerate(states):
        ax.bar(x + (state_i - 1.5) * width,
               amplitudes[:, state_i], width=width, label="state " + state)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.axhline(0, linewidth=.7, color="gray")
    ax.set_ylim(-.65, 1.13)
    ax.set_ylabel("Probability amplitude")
    ax.set_title("One Grover iteration (N = 4, target = 11)")
    ax.legend(ncol=2)
    fig.tight_layout()
    out = Path(__file__).resolve().parents[1] / "figs/new/grover_amplitudes.png"
    out.parent.mkdir(exist_ok=True, parents=True)
    fig.savefig(out, dpi=185)
    print("Saved:", out)
    plt.close(fig)


if __name__ == "__main__":
    main()
