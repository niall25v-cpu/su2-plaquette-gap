"""Exact polynomial check of the odd electric mode and the density ratio identity."""
import sympy as S

def product(x,y):
    a,b,c,d=x
    p,q,r,s=y
    return [a*p-b*q-c*r-d*s, a*q+b*p+c*s-d*r,
            a*r-b*s+c*p+d*q, a*s+b*r-c*q+d*p]

def verify():
    U = [S.symbols(' '.join(f'x{i}{j}' for j in range(4))) for i in range(3)]
    tau = S.Matrix([u[1:] for u in U]).det()
    D = S.zeros(3,12)
    for i,u in enumerate(U):
        for axis in range(3):
            e = [0,0,0,0]
            e[axis+1]=S.Rational(1,2)
            for j,z in enumerate(product(u,e)):
                D[axis,i*4+j]=z
    def X(poly,axis,slots):
        return S.expand(sum(D[axis,4*i+j]*poly.diff(U[i][j])
                            for i in slots for j in range(4)))
    def C(poly,slots):
        return -sum(X(X(poly,k,slots),k,slots) for k in range(3))
    H=3*sum(C(tau,[i]) for i in range(3))+C(tau,range(3))
    if S.expand(H-S.Rational(15,2)*tau)!=0:
        raise ValueError("Wrong free energy")
    a,b=S.symbols('a b',positive=True)
    f=(a-b)/(a+b)
    if S.simplify((a+b)*(1-f*f)/2-2*a*b/(a+b))!=0:
        raise ValueError("Mixture identity failed")
    print('Electric operator verified on the triple product. Energy = 15/2.')
    print('Two-branch posterior variance identity verified.')

if __name__ == '__main__':
    verify()
