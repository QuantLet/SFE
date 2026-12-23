"""Statistics of Financial Markets, sixth edition, Chapter 14. Returns, 2026-12-23."""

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
import sys
import csv
from urllib.request import urlopen
from io import StringIO

URL = "https://raw.githubusercontent.com/QuantLet/SFE/bb766616df6f794a197532813199bae79a61fa0c/QID-2196-SFEclose/2004-2014_dax_ftse.csv"


def sample(path=None):
    raw = Path(path).read_text() if path else urlopen(URL,timeout=40).read().decode()
    data = list(csv.DictReader(StringIO(raw)))
    dates = np.array([row["Date"] for row in data],dtype="datetime64[D]")
    names = ["FTSE 100","BAYER","SIEMENS","VOLKSWAGEN"]
    levels = np.array([[float(row[name]) for name in names] for row in data])
    assert len(data)==2609 and np.all(dates[1:]>dates[:-1]) and np.all(levels>0)
    assert str(dates[0])=="2004-05-07" and str(dates[-1])=="2014-05-07"
    returns = 100*np.diff(np.log(levels),axis=0)
    np.testing.assert_allclose(returns.sum(axis=0),100*np.log(levels[-1]/levels[0]))
    return dates[1:], returns


NAMES = ["FTSE 100","Bayer","Siemens","Volkswagen"]


def save(draw, values, stem):
    fig = plt.figure(figsize=(12.5, 5.25))
    draw(fig, values)
    for ext in (".pdf",".png"):
        fig.savefig(Path(__file__).with_name(stem+ext),transparent=True,dpi=180)
    plt.close(fig)


def table(fig, rows, columns, data, colours, size=19):
    ax = fig.add_axes([.012,.025,.97,.95])
    ax.set(xlim=(0,1),ylim=(-.6,len(rows)+.75))
    ax.axis("off")
    positions = np.linspace(.225,.99,len(columns),endpoint=False)+.3825/len(columns)
    for x,label in zip(positions,columns):
        ax.text(x,len(rows)+.24,label,ha="center",va="center",fontsize=size,color=BLUE)
    ax.axhline(len(rows)-.34,lw=1,color=BLUE)
    for j,(label,line) in enumerate(zip(rows,data)):
        y = len(rows)-1-j
        ax.text(.005,y,label,va="center",fontsize=size)
        for i,(x,value) in enumerate(zip(positions,line)):
            ax.text(x,y,value,ha="center",va="center",fontsize=size,color=colours(j,i))
def estimate(z, m):
    """Profile out C and solve the first-order condition by bisection."""
    n = len(z)
    lam = 2*np.pi*np.arange(1, m+1)/n
    x = np.log(lam)
    I = abs(np.fft.rfft(z-z.mean())[1:m+1])**2/(2*np.pi*n)
    u = x-x.mean()

    def slope(d):
        return u @ (I*np.exp(2*d*u))

    lo, hi = -1., 1.
    assert slope(lo) < 0 < slope(hi)
    for _ in range(60):
        d = (lo+hi)/2
        if slope(d) < 0:
            lo = d
        else:
            hi = d
    C = np.mean(I*lam**(2*d))

    def objective(t):
        return np.log(np.mean(I*lam**(2*t))) - 2*t*x.mean()

    assert objective(d) < min(objective(d-1e-5), objective(d+1e-5))
    return lam, I, d, C, objective




def results(r):
    from math import erfc
    rows = []
    n = len(r)
    for method,ms in [("GPH",[int(n**a) for a in (.5,.6,.8)]),("GSP",[n//k for k in (64,16,4)])]:
        for m in ms:
            se = (np.pi/np.sqrt(24) if method=="GPH" else .5)/np.sqrt(m)
            for transform,y in [("absolute",abs(r)),("squared",r**2)]:
                for name,z in zip(NAMES,y.T):
                    lam,I,d,_,_ = estimate(z,m)
                    if method=="GPH":
                        x = np.log(4*np.sin(lam/2)**2)
                        d = -np.polyfit(x,np.log(I),1)[0]
                        xc = x-x.mean()
                        np.testing.assert_allclose(d,-(xc@np.log(I))/(xc@xc))
                    stat = d/se
                    rows.append((method,m,transform,name,d,se,stat,erfc(abs(stat)/np.sqrt(2))))
    return rows


def estimates(fig, rows):
    data = np.array([row[4] for row in rows]).reshape(6,8)
    labels = [f"{row[0]}    {row[1]}" for row in rows[::8]]
    names = ["FTSE","Bayer","Siemens","VW"]
    table(fig,labels,names*2,[[f"{x:.3f}" for x in row] for row in data],
          lambda j,i: RED if data[j,i]>=.5 else "black",16)
    ax = fig.axes[0]
    ax.set_ylim(-.6,7.65)
    ax.text(.416,7.14,r"Absolute returns   $|r_t|$",ha="center",va="center",fontsize=19)
    ax.text(.80,7.14,r"Squared returns   $r_t^2$",ha="center",va="center",fontsize=19)
    ax.text(.005,6.24,"Method    $m$",va="center",color=BLUE,fontsize=16)
    ax.axvline(.6075,ymax=.95,lw=.7,color=BLUE)
    ax.axhline(2.5,lw=.6,color=BLUE)


def project(fig, rows):
    # Smallest GSP bandwidth, two-sided asymptotic tests of d = 0.
    group = [v for v in rows if v[0]=="GSP" and v[1]==40]
    ax = fig.add_axes([.19,.24,.77,.71])
    for j,colour in enumerate([BLUE,RED]):
        x = np.array([v[6] for v in group[j*4:j*4+4]])
        ax.plot(x,np.arange(4)+(.12 if j else -.12),"o",ms=11,color=colour)
    ax.text(.07,.19,r"$|r_t|$",color=BLUE,fontsize=19,transform=ax.transAxes)
    ax.text(.07,.05,r"$r_t^2$",color=RED,fontsize=19,transform=ax.transAxes)
    for x,lab in [(1.96,"5%"),(2.576,"1%")]:
        ax.axvline(x,ymin=.14,color="black",ls="--",lw=1.3)
        ax.text(x,.02,lab,ha="center",va="bottom",transform=ax.get_xaxis_transform(),
                fontsize=16,bbox=dict(facecolor="none",edgecolor="none"))
    ax.set(yticks=range(4),yticklabels=NAMES,ylim=(3.75,-.55),xlim=(0,6.4),
           xlabel=r"Local Whittle test statistic  $z$",xticks=[0,1,2,3,4,5,6])
    print("Project",[(a[3],a[6],a[7]) for a in group])


if __name__=="__main__":
    rows = results(sample(sys.argv[1] if len(sys.argv)>1 else None)[1])
    with Path(__file__).with_suffix(".csv").open("w",newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["method","m","series","asset","d","asymptotic_se","z","two_sided_p"])
        writer.writerows(rows)
    for draw in (estimates,project):
        save(draw,rows,"SFEPer_"+draw.__name__)
