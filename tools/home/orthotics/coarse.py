import model,armrig,pickle
real=model.mesh
def co(k):
    def f(fn,lo,hi,h):return real(fn,lo,hi,h*k)
    return f
C={}
for m in(model,armrig):m.mesh=co(3.2)
C['head']=model.head()
for m in(model,armrig):m.mesh=co(2.2)
C['fore']=armrig.fore();C['upper']=armrig.upper();C['neck']=model.neck()
for m in(model,armrig):m.mesh=co(1.9)
C['jeans']=model.jeans();print({k:len(v[2]) for k,v in C.items()});pickle.dump(C,open('coarse.pkl','wb'))
