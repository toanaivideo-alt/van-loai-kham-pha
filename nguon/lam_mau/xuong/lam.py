from nguoi import *
import nguoi2,nguoi3
import importlib,traceback
sys.path.insert(0,'/tmp/p')
def lam(ds,ra='/tmp/p/',nhanh=0):
    ok=[]
    for i in ds:
        f,nu,cao=NV[i]
        try:
            V,dac,toc=f();xuat(str(i),dac,toc,V,nu,cao,ra=ra,xem=dict(ao=not nhanh));ok.append(i)
        except Exception as e:print('LỖI',i);traceback.print_exc(limit=-4)
    return ok
if __name__=='__main__':
    ds=[int(x) for x in sys.argv[1].split(',')];ok=lam(ds)
    from xemng import xem
    xem([(str(i),[(330,660,0,0,-.6,1.42,6.9),(330,660,0,0,2.55,1.42,6.9),(420,660,0,0,-.4,2.5,2.2)]) for i in ok],'/tmp/p/zz.jpg',6)
