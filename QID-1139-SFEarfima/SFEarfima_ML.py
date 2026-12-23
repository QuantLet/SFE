"""Statistics of Financial Markets, sixth edition, Chapter 14. ARFIMA, 2026-12-23."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

BLUE, RED = "#0B4574", "#D9374C"
FONT = (
    "Helvetica Neue"
    if any(f.name == "Helvetica Neue" for f in font_manager.fontManager.ttflist)
    else "DejaVu Sans"
)
plt.rcParams.update(
    {
        "font.family": FONT,
        "font.size": 18,
        "mathtext.fontset": "stix",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)
from scipy.linalg import toeplitz, cholesky, solve_triangular
from scipy.optimize import minimize_scalar


def rho(d, n):
    k = np.arange(1, n)
    return np.r_[1., np.cumprod((k-1+d)/(k-d))]


def domains(fig):
    k = np.arange(1, 41)
    w = np.linspace(.035, np.pi, 400)
    a = fig.add_axes([.095,.24,.374,.69])
    b = fig.add_axes([.602,.24,.374,.69])
    for d, c in [(.15, BLUE), (.4, RED)]:
        a.plot(k, rho(d, 41)[1:], color=c, lw=3.4)
        b.plot(w, (2*np.sin(w/2))**(-2*d)/(2*np.pi), color=c, lw=3.4)
        a.text(22, .44 if d>.2 else .072, rf"$d={d}$", color=c, fontsize=21)
        x = .38 if d>.2 else 2
        b.text(x, .49 if d>.2 else .175, rf"$d={d}$", color=c, fontsize=21)
    a.set(xlabel=r"Lag  $k$", ylabel=r"$\rho(k)$", xticks=[1,10,20,30,40], ylim=(0,.73))
    b.set(xlabel=r"Frequency  $\lambda$", ylabel=r"$f(\lambda)$", yscale="log",
          xticks=[0,np.pi/2,np.pi],xticklabels=["0",r"$\pi/2$",r"$\pi$"],
          yticks=[.1,.3,1,3], yticklabels=["0.1","0.3","1","3"])
    b.minorticks_off()


def likelihood(fig):
    """Zero mean, unknown scale. Profile the marginal variance analytically."""
    n, truth = 256, .35
    z = cholesky(toeplitz(rho(truth, n)), lower=True) @ np.random.default_rng(20261223).normal(size=n)

    def loss(d):
        L = cholesky(toeplitz(rho(d, n)), lower=True)
        v = solve_triangular(L, z, lower=True)
        return np.log(np.diag(L)).sum() + n/2 * np.log(v @ v / n)

    result = minimize_scalar(loss, bounds=(-.49,.49), method="bounded")
    assert result.success
    d = result.x
    R = toeplitz(rho(d, n))
    cov = R * (z @ np.linalg.solve(R,z) / n)
    full = (np.linalg.slogdet(cov)[1] + z @ np.linalg.solve(cov,z)) / 2
    np.testing.assert_allclose(full, loss(d) + n/2)
    print("Exact Gaussian ML", d)
    grid = np.linspace(-.1, .49, 160)
    ax = fig.add_axes([.12,.23,.84,.71])
    ax.plot(grid, [loss(d)-loss(t) for t in grid], lw=3.4, color=BLUE)
    ax.axvline(truth, ls="--", color="black", lw=1.6)
    ax.plot(d, 0, "o", ms=12, color=RED)
    ax.text(.05, -2, rf"$\widehat{{d}}={d:.3f}$", color=RED, fontsize=22)
    ax.text(.375, -24, r"$d=0.35$", fontsize=20)
    ax.set(xlabel=r"Memory parameter  $d$", ylabel=r"$\ell_p(d)-\ell_p(\widehat{d})$", ylim=(None,9))


if __name__ == "__main__":
    for draw in (domains, likelihood):
        fig = plt.figure(figsize=(12.5, 5.25))
        draw(fig)
        for ext in (".pdf", ".png"):
            fig.savefig(Path(__file__).with_name("SFEarfima_" + draw.__name__ + ext),
                        transparent=True, dpi=180)
        plt.close(fig)
