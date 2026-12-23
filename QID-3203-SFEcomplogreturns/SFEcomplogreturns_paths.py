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


def paths(fig, values):
    dates, r = values
    ticks = np.array(["2004-05-07","2008-01-01","2011-01-01","2014-05-07"],dtype="datetime64[D]")
    for j,name in enumerate(NAMES):
        a = fig.add_axes([.071+.494*(j%2), .582-.46*(j//2), .408, .38])
        a.plot(dates,r[:,j],color=BLUE if j==0 else RED,lw=.82)
        a.set(ylim=(-24,24),xlim=(ticks[0],ticks[-1]),yticks=[-20,0,20])
        a.text(.02,.76,name,transform=a.transAxes,fontsize=17)
        a.set_xticks(ticks,["2004","2008","2011","2014"])
        a.tick_params(labelsize=15,bottom=j>=2,labelbottom=j>=2)
        a.set_ylabel("%",rotation=0,labelpad=9,fontsize=16)
        print(name,dates[np.argmax(abs(r[:,j]))],np.max(abs(r[:,j])))


if __name__=="__main__":
    save(paths,sample(sys.argv[1] if len(sys.argv)>1 else None),Path(__file__).stem)
