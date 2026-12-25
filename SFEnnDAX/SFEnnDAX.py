"""Chapter 20. Run python SFEnnDAX.py from any directory."""
from pathlib import Path
import numpy as np
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as md
root=Path(__file__).resolve().parent
price=pd.read_csv(root/'GDAXI.csv',names=['date','close'],parse_dates=['date'],index_col=0).close
a=abs(100*np.log(price/price.shift()).dropna())
train=a.loc[:'2025'].values
dates=a.loc['2026'].index
assert len(train)==2029 and len(dates)==249
# Predict today's magnitude with yesterday's, the last five and last 22 days.
X=pd.concat([a,a.rolling(5).mean(),a.rolling(22).mean()],axis=1).shift().dropna()
x=X.loc[:'2025'].values
y=train[22:,None]
mu=x.mean(0)
sd=x.std(0)
x=(x-mu)/sd
test=(X.loc['2026'].values-mu)/sd
actual=a.loc['2026'].values
# One hidden layer with four tanh units. Fixed seed and full-batch gradient descent.
rng=np.random.default_rng(20)
W=rng.normal(0,.3,(3,4))
b=np.zeros(4)
v=rng.normal(0,.3,(4,1))
c=float(y.mean())
for epoch in range(1000):
    h=np.tanh(x@W+b)
    error=(h@v+c-y)/len(y)
    delta=error@v.T*(1-h*h)
    W-=.02*x.T@delta
    b-=.02*delta.sum(0)
    v-=.02*h.T@error
    c-=.02*error.sum()
pred=(np.tanh(test@W+b)@v+c).ravel()
arma=ARIMA(train,order=(1,0,2)).fit(method_kwargs={'maxiter':1000}).extend(actual).get_prediction().predicted_mean
print(len(x),dates[0],dates[-1],pred.min(),pred.max())
results=pd.DataFrame(dict(actual=actual,network=pred,ARMA=arma,mean=train.mean()),index=dates)
results.to_csv(root/'forecasts.csv')
for name in ['network','ARMA','mean']:
    err=results[name].values-actual
    print(name,'RMSE',np.mean(err**2)**.5,'MAE',abs(err).mean(),'April 8',results.loc['2026-04-08',name])
blue,red,green='#0b4574','#d9374c','#2b6519'
plt.rcParams.update({'font.size':17,'axes.spines.right':False,'axes.spines.top':False,'axes.grid':False,'mathtext.fontset':'stix'})
def save(fig,name):
    fig.savefig(root/(name+'.png'),transparent=True,dpi=200)
    plt.close(fig)
for loss in [False,True]:
    fig,ax=plt.subplots(figsize=(11,5.3))
    fig.subplots_adjust(left=.11,right=.965,bottom=.245,top=.95)
    if loss:
        for values,color,name in [(arma,blue,'ARMA(1,2)'),(pred,red,'Neural network')]:
            gap=np.cumsum((actual-values)**2-(actual-train.mean())**2)
            ax.plot(dates,gap,lw=2.8,color=color,label=name)
            print(name,'final gap',gap[-1])
        ax.axhline(0,color='black',lw=1)
        ax.set_ylabel('Cumulative gap (pp²)')
    else:
        ax.plot(dates,actual,color=blue,lw=1.6,label='Absolute return')
        ax.plot(dates,pred,color=red,lw=2.6,label='Neural network')
        ax.axhline(train.mean(),color=green,ls='--',label='Training mean')
        ax.set_ylabel('Absolute return (%)')
    ax.set_xlim(pd.Timestamp('2026-01-01'),pd.Timestamp('2026-12-31'))
    ax.xaxis.set_major_locator(md.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(md.DateFormatter('%b'))
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.13),frameon=False,ncol=3,fontsize=15)
    save(fig,'loss' if loss else 'forecast')
fig,axes=plt.subplots(1,2,figsize=(11,5.3))
fig.subplots_adjust(left=.07,right=.97,bottom=.17,top=.88,wspace=.25)
for ax,title,labels in zip(axes,['OR','XOR'],[[0,1,1,1],[0,1,1,0]]):
    for (u,w),lab in zip([(0,0),(1,0),(0,1),(1,1)],labels):
        ax.scatter(u,w,s=230,color=red if lab else blue,marker='o' if lab else 's')
        ax.text(u+.065,w,str(lab),va='center')
    ax.set(xlim=(-.2,1.25),ylim=(-.2,1.2),xticks=[0,1],yticks=[0,1],xlabel=r'$x_1$',ylabel=r'$x_2$',title=title)
    ax.plot([-.2,.7],[.7,-.2],lw=3,color=green)
    if title=='XOR':ax.plot([.3,1.25],[1.2,.25],lw=3,color=green)
save(fig,'xor')
from scipy.stats import norm
import statsmodels.api as sm
from statsmodels.stats.sandwich_covariance import cov_hac
for benchmark in [arma,train.mean()]:
    gap=(actual-pred)**2-(actual-benchmark)**2
    se=np.sqrt(cov_hac(sm.OLS(gap,np.ones(len(gap))).fit(),nlags=5)[0,0])
    print('MSE difference, HAC standard error and two-sided p',gap.mean(),se,2*norm.sf(abs(gap.mean()/se)))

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
