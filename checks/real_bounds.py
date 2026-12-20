"""Modular real-arithmetic checks of the envelope inequalities.
The large branch uses the rational supports in the note.
The operator argument that produces these expressions is external to Z3.
"""
import z3 as z


def unsat(label, premise, violation):
    s = z.SolverFor('QF_NRA')
    s.set(timeout=12000)
    s.add(*premise, violation)
    result = s.check()
    print(label, result, flush=True)
    if result != z.unsat:
        raise RuntimeError(s.model() if result == z.sat else s.reason_unknown())


# y = sqrt(lambda/2).  w removes the node denominator.
y, t, u, w = z.Reals('y t u w')
base = [y >= 0, t >= 0, u >= 0, w >= 0,
        3*(2*t*t+5*t)==8*y*y, 3*(2*u*u+3*u)==8*y*y, w*w==9+16*t*t]
A = 9*u/4
B = 3*(3+5*t)/4
R = B + 3*(w-3)/8
print('Z3',z.get_version_string())
unsat('ordering B > A',base,B<=A)
unsat('ordering 2B > R+A',base,2*B<=R+A)
small = [y>=0,4*y<=3]
unsat('small t',small+[t>=0,3*(2*t*t+5*t)==8*y*y],9*t<4*y*y)
unsat('small u',small+[u>=0,3*(2*u*u+3*u)==8*y*y],3*u<2*y*y)
unsat('node factor', [t>=0,w>=0,w*w==9+16*t*t],w<3)
X, W, V, root = z.Reals('X W V root')
for p, physical, odd, coeff, ocoeff in [
  (3,z.Q(11,10),z.Q(6,1),(714,700,620,784,435,900),(720,693,0,0)),
  (4,z.Q(3,10),z.Q(11,2),(600,800,557,830,361,932),(638,770,638,770))]:
    for isodd,threshold in [(False, physical),(True,odd)]:
        label = f'{p} '+('odd' if isodd else 'physical')
        energy = 3*B+(p-3)*A if isodd else R+(p-1)*A
        unsat(label+' small',small+[w>=3,9*t>=4*y*y,3*u>=2*y*y],
              energy-p*2*y*y <= threshold)
        v = (0,0,*ocoeff) if isodd else coeff
        a,b,c,r,e,f = [z.Q(x,1000) for x in v]
        supports = []
        for name,h,k,x,q,i,j in [('D',w,3,4*t,t,a,b),
                                ('S5',W,5,X,X,c,r),('S3',V,3,X,X,e,f)]:
            support = h>=k*i+x*j
            unsat(label+' support '+name,[h>=0,q>=0,h*h==k*k+x*x],z.Not(support))
            supports.append(support)
        # X = sqrt(32 lambda/3). root bounds sqrt(3) from above.
        hi = z.Q(17321,10000)
        unsat(label+' root upper',[root*root==3],root>hi)
        unsat(label+' large', supports+[X>=0,4*t==W-5,4*u==V-3],
              energy-p*(3*hi*X/8-z.Q(9,8))<=threshold)
