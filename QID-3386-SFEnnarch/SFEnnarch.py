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
data=pd.read_csv(root/'SFM02.dat',sep=r'\s+',header=None)
dates=pd.to_datetime(data[0].str.replace('.','/',regex=False),format='%d/%m/%y').to_numpy()[4:]
r=100*np.diff(np.log(data[1]))
gold=100*np.diff(np.log(data[3]))
X=np.column_stack([sliding_window_view(r,3)[:-1],data[2].to_numpy()[3:-1],gold[2:-1]])
y=r[3:]
H=hidden(X,len(y))
A=np.column_stack([np.ones(len(y)),H])
residual=y-A@np.linalg.lstsq(A,y,rcond=None)[0]
# Gaussian quasi-likelihood with a log link for the variance.
from scipy.optimize import minimize
def objective(b):
    logvar=A@b
    q=residual**2*np.exp(-logvar)
    return (logvar+q).mean(), A.T@(1-q)/len(q)
fit=minimize(objective,np.zeros(4),jac=True,method='BFGS')
assert fit.success
variance=np.exp(A@fit.x)
for ax,series,label,color in zip(axes,[y,np.sqrt(variance)],
        [r'$r_t\ (\%)$',r'$\widehat\sigma_t\ (\%)$'],[blue,red]):
    ax.plot(dates,series,color=color,lw=1.6)
    ax.set_ylabel(label)
    ax.xaxis.set_major_locator(md.YearLocator())
fig.subplots_adjust(bottom=.095)
save(fig)

from hashlib import sha256
from PIL import Image
output=root/'SFEnnarch_PY.png'
assert Image.open(output).getchannel('A').getextrema()==(0,255)
if sha256(output.read_bytes()).hexdigest()!='7cb400d551bfd71624c1b3b6dd9d202437d04653792c4bf2465e587c4847a369':
    raise ValueError('Rendering differs from the slides. Check the pinned environment.')
