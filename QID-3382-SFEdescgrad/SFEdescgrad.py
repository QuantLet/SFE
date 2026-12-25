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
from scipy.special import expit
X=np.array([[0,0],[1,0],[0,1],[1,1]],float)
def loss(w,target,hard=False):
    a=w@X.T-.5
    output=(np.round(a,12)>0) if hard else expit(5*a)
    return ((output-target)**2).sum(axis=-1)
grid=np.linspace(-1,2,121)
U,V=np.meshgrid(grid,grid)
W=np.stack([U,V],axis=-1)
def surface(fig,x,Z,color,title,levels):
    ax=fig.add_axes([x,.07,.45,.855],projection='3d',computed_zorder=False)
    ax.set_proj_type('ortho')
    ax.set_box_aspect((1,1,.75),zoom=.89)
    ax.view_init(elev=27,azim=39)
    cmap=LinearSegmentedColormap.from_list('sfe',['#f7f9fc',color])
    ax.plot_surface(U,V,Z,cmap=cmap,edgecolor=(*matplotlib.colors.to_rgb(color),.52),
                    rstride=3,cstride=3,linewidth=.48,antialiased=True,vmin=0,vmax=levels*1.1)
    ax.set(xlim=(-1,2),ylim=(-1,2),zlim=(0,levels),xticks=[-1,0,1,2],
           yticks=[-1,0,1,2],zticks=range(levels+1))
    for axis in (ax.xaxis,ax.yaxis,ax.zaxis):
        axis.pane.set_visible(False)
        axis.set_rotate_label(False)
    ax.tick_params(pad=0,labelsize=14)
    ax.set_xlabel(r'$w_1$',labelpad=3)
    ax.set_ylabel(r'$w_2$',labelpad=3)
    ax.grid(False)
    fig.text(x+.016,.745,r'$Q(w)$',ha='center',fontsize=20)
    fig.text(x+.225,.92,title,ha='center',color=color,fontsize=22)
    return ax
target=np.array([0,1,0,1])
w=np.array([-.7,.7])
path=[]
for k in range(8):
    path.append(w.copy())
    f=expit(5*(X@w-.5))
    grad=10*X.T@((f-target)*f*(1-f))
    w-=.2*grad
path=np.array(path)
values=loss(path,target)
print(np.column_stack((path,values)))
fig=plt.figure(figsize=(12,6.35))
Z=loss(W,target)
ax=surface(fig,.03,Z,blue,r'$Q(w)=\sum_i(y_i-\widehat y_i)^2$',3)
ax.plot(*path.T,values,color=red,lw=3,marker='o',ms=5,zorder=20)
ax=fig.add_axes([.593,.185,.365,.625])
ax.plot(np.arange(8),values,lw=3,color=red,marker='o',ms=8)
ax.set(xlabel=r'$\mathrm{Iteration}\ k$',ylabel=r'$Q(w^{(k)})$',xticks=[0,1,2,3,4,5,6,7],ylim=(0,values.max()*1.14))
fig.text(.775,.92,r'$w^{(0)}=(-0.7,\,0.7)^\top$',ha='center',color=red,fontsize=22)
save(fig)

from hashlib import sha256
from PIL import Image
output=root/'SFEdescgrad_PY.png'
assert Image.open(output).getchannel('A').getextrema()==(0,255)
if sha256(output.read_bytes()).hexdigest()!='834c5a08704614b2be9bde586221a17ac7e11d0fa577216ca4ce96aea7967e09':
    raise ValueError('Rendering differs from the slides. Check the pinned environment.')
