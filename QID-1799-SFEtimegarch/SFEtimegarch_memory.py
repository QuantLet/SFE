"""Statistics of Financial Markets, sixth edition, Chapter 14. GARCH, 2026-12-23."""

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


def clusters(fig):
    """GARCH(1,1) with unit unconditional variance."""
    z = np.random.default_rng(20261223).standard_normal(1500)
    h = np.ones_like(z)
    for t in range(1,len(h)):
        h[t] = .02 + (.12*z[t-1]**2+.86)*h[t-1]
    eps = np.sqrt(h)*z
    np.testing.assert_allclose(h[1:],.02+.12*eps[:-1]**2+.86*h[:-1])
    ax = fig.add_axes([.1,.23,.87,.72])
    t = np.arange(1,1001)
    ax.plot(t,eps[-1000:],color=BLUE,lw=1.3)
    for sign in (-1,1):
        ax.plot(t,sign*2*np.sqrt(h[-1000:]),color=RED,lw=2.5)
    ax.set(xlim=(1,1000),xticks=[1,250,500,750,1000],xlabel=r"Time  $t$",ylabel=r"Shock  $\varepsilon_t$")


def persistence(fig):
    """Difference in variance forecasts following a unit change in h at horizon zero."""
    ax = fig.add_axes([.11,.23,.86,.69])
    k = np.arange(151)
    for p,c,y in [(.98,BLUE,.34),(1.,RED,.83)]:
        ax.plot(k,p**k,color=c,lw=3.4)
        ax.text(78,y,rf"$\alpha+\beta={p:g}$",color=c,fontsize=21)
    ax.set(xlabel=r"Forecast horizon  $k$",ylabel="Variance gap",xlim=(0,150),ylim=(0,1.08))


def tail(fig):
    """ARCH weights of FIGARCH(0,d,0) and GARCH(1,1), matched at lag 1."""
    k = np.arange(1,101)
    d = .4
    w = np.r_[d,d*np.cumprod((k[1:]-1-d)/k[1:])]
    assert np.all(w>0) and w.sum()<1
    np.testing.assert_allclose(1-w.sum(),np.prod(1-d/k))
    ax = fig.add_axes([.115,.23,.855,.71])
    ax.loglog(k,w,color=RED,lw=3.4)
    ax.loglog(k,d*.55**(k-1),color=BLUE,lw=3.4)
    ax.text(15,.012,r"FIGARCH$(0,0.4,0)$",color=RED,fontsize=20)
    ax.text(1.7,.00045,r"GARCH$(1,1)$",color=BLUE,fontsize=20)
    ax.set(xlabel=r"Lag  $k$",ylabel=r"ARCH weight  $\lambda_k$",ylim=(1e-5,1),xlim=(1,100),
           xticks=[1,2,5,10,20,50,100],xticklabels=[1,2,5,10,20,50,100],yticks=[1,.01,.0001])
    ax.minorticks_off()


if __name__ == "__main__":
    for draw in (clusters,persistence,tail):
        fig = plt.figure(figsize=(12.5,5.25))
        draw(fig)
        for ext in (".pdf",".png"):
            fig.savefig(Path(__file__).with_name("SFEtimegarch_"+draw.__name__+ext),
                        transparent=True,dpi=180)
        plt.close(fig)
