"""Statistics of Financial Markets, sixth edition, Chapter 14. Volatility, 2026-12-23."""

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


def fractional(d, n):
    """Coefficients of 1 - (1-L)^d starting at lag 1."""
    k = np.arange(2,n+1)
    w = np.r_[d, d*np.cumprod((k-1-d)/k)]
    np.testing.assert_allclose(w.sum(), 1-np.prod(1-d/np.arange(1,n+1)))
    return w


def filters(n, d=.4, phi=.4, beta=.2):
    """GARCH and FIGARCH filters with common ARMA polynomials."""
    g = (phi-beta)*beta**np.arange(n)
    b = fractional(d,n)
    f = g + b - np.r_[0.,np.convolve(g,b)[:n-1]]
    assert np.all(f>0) and f.sum()<1
    np.testing.assert_allclose(f[1:]-beta*f[:-1],b[1:]-phi*b[:-1],atol=1e-14)
    return g, f


def mass(fig):
    k = np.arange(1,1001)
    ax = fig.add_axes([.1,.235,.86,.7])
    for d,c,y in [(.2,BLUE,.49),(.4,RED,.92)]:
        w = filters(len(k),d)[1]
        print(d,w[:2],w[99],w[:100].sum())
        ax.semilogx(k,w.cumsum(),lw=3.4,color=c)
        ax.text(8,y,rf"$d={d}$",color=c,fontsize=21)
    ax.axhline(1,ls="--",color="black",lw=1)
    ax.set(xlim=(1,1000),ylim=(.3,1.08),xticks=[1,10,100,1000],xticklabels=[1,10,100,1000],
           xlabel=r"Number of lags  $K$",ylabel="Cumulative weight")
    ax.minorticks_off()


def news(fig):
    ax = fig.add_axes([.1,.235,.86,.72])
    gamma = 1/3
    for s,c in [(-1,RED),(1,BLUE)]:
        e = s*np.linspace(0,3,200)
        y = (abs(e)-gamma*e)**2
        ax.plot(e,y,color=c,lw=3.4)
        ax.plot(e[-1],y[-1],"o",ms=11,color=c)
        ax.text(2.65*s,y[-1]+(1.3 if s>0 else 0),str(round(y[-1])),va="center",color=c,fontsize=21)
    ax.set(xlabel=r"Shock  $\varepsilon$",ylabel=r"News term  $g(\varepsilon)$",
           xticks=np.arange(-3,4),yticks=[0,4,8,12,16],ylim=(-.6,18))


def asymmetry(fig):
    k = np.arange(1,101)
    ax = fig.add_axes([.11,.24,.85,.7])
    w = fractional(.4,len(k))
    for e,c,y in [(-3,RED,.68),(3,BLUE,.014)]:
        effect = w*(abs(e)-e/3)**2
        ax.loglog(k,effect,lw=3.4,color=c)
        ax.text(5,y,rf"$\varepsilon={e:+d}$",color=c,fontsize=21)
    ax.set(xlim=(1,100),xticks=[1,2,5,10,20,50,100],xticklabels=[1,2,5,10,20,50,100],
           xlabel=r"Lag  $k$",ylabel="Variance contribution",ylim=(.001,10))
    ax.minorticks_off()


def mixture(fig):
    k = np.arange(1,101)
    g,f = filters(len(k))
    ax = fig.add_axes([.1,.24,.86,.72])
    for a,c,lab,y in [(1,RED,"FIGARCH",.735),(.5,BLUE,"HYGARCH",.445),(0,"black","GARCH",.30)]:
        w = (1-a)*g+a*f
        ax.semilogx(k,w.cumsum(),color=c,lw=3 if a else 2,ls="-" if a else "--")
        ax.text(24,y,lab,color=c,fontsize=18)
    ax.set(xlim=(1,100),ylim=(.12,1.02),xticks=[1,2,5,10,20,50,100],
           xticklabels=[1,2,5,10,20,50,100],xlabel=r"Number of lags  $K$",ylabel="Cumulative weight")
    ax.minorticks_off()


if __name__ == "__main__":
    for draw in (mass,news,asymmetry,mixture):
        fig = plt.figure(figsize=(12.5,5.25))
        draw(fig)
        for ext in (".pdf",".png"):
            fig.savefig(Path(__file__).with_name("SFEtimegarch_"+draw.__name__+ext),
                        transparent=True,dpi=180)
        plt.close(fig)
