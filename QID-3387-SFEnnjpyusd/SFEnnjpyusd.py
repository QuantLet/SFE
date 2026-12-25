from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
root=Path(__file__).resolve().parent
blue,red='#0B4574','#D9374C'
plt.rcParams.update({'font.size':17,'mathtext.fontset':'stix','font.family':'DejaVu Sans',
                     'axes.spines.right':False,'axes.spines.top':False,'axes.grid':False,
                     'axes.labelsize':22,'xtick.labelsize':16,'ytick.labelsize':16})
def save(fig):
    file=root/(Path(__file__).stem+'_PY.png')
    fig.savefig(file,dpi=220,transparent=True)
    plt.close(fig)
import pandas as pd
import matplotlib.dates as md
from numpy.lib.stride_tricks import sliding_window_view

def hidden(X,n):
    """Standardise and fit three Gaussian centres on the first n rows."""
    Z=(X-X[:n].mean(0))/X[:n].std(0)
    train=Z[:n]
    centres=train[train[:,0].argsort()[[n//6,n//2,5*n//6]]]
    for _ in range(100):
        labels=((train[:,None]-centres)**2).sum(2).argmin(1)
        new=np.array([train[labels==j].mean(0) for j in range(3)])
        if np.array_equal(new,centres):
            break
        centres=new
    return np.exp(-((Z[:,None]-centres)**2).sum(2)/(2*X.shape[1]))

fig,axes=plt.subplots(2,1,figsize=(12,6.35))
fig.subplots_adjust(left=.12,right=.975,bottom=.18,top=.975,hspace=.43)
for ax in axes:
    ax.margins(x=.015,y=.10)
    ax.xaxis.set_major_formatter(md.DateFormatter('%Y'))
data=pd.read_csv(root/'XFGTHBbasket1.dat',sep=r'\s+')
date=pd.to_datetime(data.date,format='%m/%d/%y').to_numpy()[3:]
price=data.jpy_SJP.to_numpy()
X=sliding_window_view(price,3)[:-1]
n=int(.8*len(price))-3
H=np.column_stack([np.ones(len(X)),hidden(X,n)])
# Predict the change from the last observed close with a linear output.
coef=np.linalg.lstsq(H[:n],np.diff(price)[2:2+n],rcond=None)[0]
prediction=X[:,-1]+H@coef
for ax,part in zip(axes,[slice(None,n),slice(n,None)]):
    ax.plot(date[part],price[3:][part],color=red,lw=2.8,label=r'$S_t$')
    ax.plot(date[part],prediction[part],color=blue,lw=1.55,label=r'$\widehat S_{t\mid t-1}$')
    ax.set_ylabel(r'$\mathrm{JPY}/\mathrm{USD}$')
axes[1].xaxis.set_major_formatter(md.DateFormatter('%b %Y'))
axes[1].xaxis.set_major_locator(md.MonthLocator(interval=3))
axes[0].xaxis.set_major_locator(md.YearLocator())
fig.legend(*axes[0].get_legend_handles_labels(),loc='lower center',frameon=False,ncol=2)
save(fig)

from hashlib import sha256
from PIL import Image
output=root/'SFEnnjpyusd_PY.png'
assert Image.open(output).getchannel('A').getextrema()==(0,255)
if sha256(output.read_bytes()).hexdigest()!='c12b3ae6afc924ffb38f842fef84d2d6c06a22af50b31269530ca20b4921cb2b':
    raise ValueError('Rendering differs from the slides. Check the pinned environment.')
