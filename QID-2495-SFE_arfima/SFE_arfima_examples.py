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


def weights(d, n, phi=.5, theta=.2):
    k = np.arange(1,n)
    b = np.r_[1., np.cumprod((k-1+d)/k)]
    a = np.r_[1., (phi+theta)*phi**(k-1)]
    return np.convolve(a,b)[:n]


def scales(fig):
    k = np.arange(1,101)
    ax = fig.add_axes([.11,.24,.85,.7])
    for phi,c,y in [(0,BLUE,.032),(.6,RED,.26)]:
        ax.loglog(k,weights(.3,101,phi,0)[1:],lw=3.4,color=c)
        ax.text(12,y,rf"$\phi={phi}$",color=c,fontsize=21)
    ax.set(xlabel=r"Horizon  $k$",ylabel=r"Response  $\psi_k$",
           xticks=[1,2,5,10,20,50,100],xticklabels=[1,2,5,10,20,50,100],
           yticks=[.01,.03,.1,.3,1],yticklabels=["0.01","0.03","0.1","0.3","1"])
    ax.minorticks_off()


def paths(fig):
    """Same 1000 observations of noise after a shared 5000-step burn-in."""
    u = np.random.default_rng(20261223).standard_normal(6000)
    for i,(d,c) in enumerate([(.4,RED),(-.4,BLUE)]):
        w = weights(d,len(u))
        x = np.convolve(u,w)[:len(u)][-1000:]
        np.testing.assert_allclose(x[-1],u[::-1]@w)
        ax = fig.add_axes([.10,.59-.39*i,.865,.34])
        ax.plot(np.arange(1,1001),x,color=c,lw=1.35)
        ax.set(xlim=(1,1000),ylim=(-10,10),yticks=[-8,0,8],xticks=[1,250,500,750,1000])
        print(d,x.min(),x.max())
        ax.text(.02,.76,rf"$d={d}$",transform=ax.transAxes,color=c,fontsize=18)
        if i==0:
            ax.tick_params(bottom=False,labelbottom=False)
        else:
            ax.set_xlabel(r"Time  $t$")


if __name__ == "__main__":
    for draw in (scales,paths):
        fig = plt.figure(figsize=(12.5,5.25))
        draw(fig)
        for ext in (".pdf",".png"):
            fig.savefig(Path(__file__).with_name("SFE_arfima_"+draw.__name__+ext),
                        transparent=True,dpi=180)
        plt.close(fig)
