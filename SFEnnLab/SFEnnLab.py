"""Neural networks for DAX tail events, cross-market timing and option payoffs."""
import numpy as np
import pandas as pd
from scipy.special import expit
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as md
root=Path(__file__).resolve().parent
def returns(name):
    x=pd.read_csv(root/(name+'.csv'),names=['date','level'],parse_dates=['date'],index_col=0).level
    assert x.index.is_unique and x.index.is_monotonic_increasing and x.min()>0
    return 100*np.log(x/x.shift()).dropna()
r=returns('GDAXI')
j=returns('RUT')
# Four tanh units. Standardisation and all parameters use pre-2026 data.
def model(X,Y,binary=False):
    tr=X.index.year<2026
    x=X.values
    x=(x-x[tr].mean(0))/x[tr].std(0)
    y=Y.loc[X.index[tr]].values[:,None].astype(float)
    rng=np.random.default_rng(20)
    W=rng.normal(0,.3,(x.shape[1],4));b=np.zeros(4)
    v=rng.normal(0,.3,(4,1))
    c=np.log(y.mean()/(1-y.mean())) if binary else y.mean()
    for _ in range(1500):
        h=np.tanh(x[tr]@W+b)
        z=h@v+c
        err=((expit(z) if binary else z)-y)/len(y)
        d=err@v.T*(1-h*h)
        W-=.04*x[tr].T@d
        b-=.04*d.sum(0)
        v-=.04*h.T@err
        c-=.04*err.sum()
    z=(np.tanh(x@W+b)@v+c).ravel()
    return pd.Series(expit(z) if binary else z,index=X.index)
a=r.abs()
X=pd.DataFrame({'return':r,'size':a,'week':a.rolling(5).mean(),'month':a.rolling(22).mean()}).shift().dropna()
event=(r<=-2).astype(int)
p=model(X,event,True)
cut=p.loc[:'2025'].quantile(.90)
p0=event.loc[p.loc[:'2025'].index].mean()
p=p.loc['2026']
alert=p>=cut
y=event.loc[p.index]
print('risk',cut,p0,'alarms',alert.sum(),'hits',y[alert].sum(),'events',y.sum(),'Brier',((p-y)**2).mean(),((p0-y)**2).mean())
print(pd.DataFrame(dict(ret=r[p.index],p=p,alert=alert))[y==1])
# Compare on the same DAX dates. Match the latest Russell 2000 return strictly before
# the target date versus the same-day New York close, which arrives after the DAX target close.
base=X.copy()
lag=base.assign(us=j.reindex(base.index-pd.Timedelta(days=1),method='ffill').values)
late=base.assign(us=j.reindex(base.index,method='ffill'))
df=pd.DataFrame(dict(DAX=r[p.index],risk=p,alarm=alert,event=y))
for name,features in [('DAXonly',base),('priorUS',lag),('sameDateUS',late)]:
    f=model(features,r).loc['2026']
    df[name]=f
    print(name, np.sqrt(np.mean((f-df.DAX)**2)), (f*df.DAX>0).mean(),(f*df.DAX>0).sum())
print('zero',np.sqrt(np.mean(df.DAX**2)))
df.to_csv(root/'test.csv')
blue,red,green='#0b4574','#d9374c','#2b6519'
plt.rcParams.update({'font.size':17,'axes.spines.right':False,'axes.spines.top':False,'axes.grid':False,'mathtext.fontset':'stix'})
def chart():
    fig,ax=plt.subplots(figsize=(11,5.3))
    fig.subplots_adjust(left=.12,right=.96,bottom=.245,top=.93)
    return fig,ax
def save(fig,name):
    fig.savefig(root/(name+'.png'),transparent=True,dpi=200)
    plt.close(fig)
def months(ax):
    ax.xaxis.set_major_locator(md.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(md.DateFormatter('%b'))
    ax.set_xlim(pd.Timestamp('2026-01-01'),pd.Timestamp('2026-12-31'))
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.14),frameon=False,ncol=3,fontsize=15)
fig,ax=chart()
ax.plot(p.index,100*p,color=blue,lw=2.3,label='Forecast')
ax.axhline(100*cut,color=green,lw=2,ls='--',label='Alarm threshold')
ax.scatter(p[y==1].index,100*p[y==1],s=90,color=red,zorder=4,label='Log return ≤ −2%')
ax.set_ylabel('Estimated probability (%)')
months(ax)
save(fig,'alarm')
fig,ax=chart()
for name,color,label in [('DAXonly',blue,'DAX only'),('priorUS',green,'Prior US close'),('sameDateUS',red,'Late US close')]:
    ax.plot(df.index,((df[name]-df.DAX)**2-df.DAX**2).cumsum(),color=color,lw=2.6,label=label)
ax.axhline(0,color='black',lw=1)
ax.set_ylabel('Cumulative gap (pp²)')
months(ax)
save(fig,'clock')
fig,ax=chart()
fig.subplots_adjust(bottom=.29)
S=np.linspace(75,125,501)
H=np.maximum(S[:,None]-np.array([90,100,110]),0)
pay=H@np.array([1,-2,1])
assert np.allclose(pay,np.maximum(10-abs(S-100),0))
ax.plot(S,pay,color=blue,lw=3.5,label='Gross payoff')
ax.plot(S,pay-3,color=red,lw=3.5,label='Profit after a premium of 3')
ax.axhline(0,color='black',lw=1)
ax.scatter([93,107],[0,0],color=red,s=85,zorder=4)
ax.set(xlabel='Terminal underlying price',ylabel='Payoff or profit',xticks=[80,90,93,100,107,110,120],yticks=[-3,0,3,7,10])
ax.legend(loc='upper center',bbox_to_anchor=(.5,-.23),frameon=False,ncol=2,fontsize=15)
save(fig,'butterfly')

# Verify against the original transparent images embedded in Chapter 20.
from PIL import Image
import hashlib
for line in (root/'SHA256SUMS').read_text().splitlines():
    digest, filename = line.split()
    if not filename.endswith('.png'):
        continue
    path = root / filename
    with Image.open(path) as im:
        if im.mode != 'RGBA' or im.getchannel('A').getextrema() != (0, 255):
            raise ValueError(f'{filename} has lost transparency')
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f'{filename} differs from Keynote. Check dependencies, fonts and FreeType.')
    print(filename, 'matches Keynote byte for byte')
