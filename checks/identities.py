"""Symbolic consistency of the radial formulas. Uses SymPy."""
from sympy import symbols, exp, diff, simplify, sqrt, Rational as Q
x,t,u,d,s = symbols('x t u d s', real=True)
a = Q(3,4)

def check(expr):
    if simplify(expr) != 0:
        raise ValueError(simplify(expr))

def radial(h,L,l):
    return a*(-(1-x*x)*diff(h,x,2)+3*x*diff(h,x)+l*(l+1)*h/(1-x*x))+L*(1-x)*h

# At the optimal tilt the nonconstant remainder is a nonnegative square.
g = exp(u*x)
check(radial(g,a*(2*u*u+3*u),0)/g-a*(3*u+u*u*(1-x)**2))
g = sqrt(1-x*x)*exp(t*x)
check(radial(g,a*(2*t*t+5*t),1)/g-a*(3+5*t+t*t*(1-x)**2))
g = (x-d)*exp(t*x)
res = radial(g,a*(2*t*t+5*t),0) - a*(3+5*t+2*t*d+t*t*(1-x)**2)*g
check(res/exp(t*x)-a*(3*d-2*t*(1-d*d)))
check(3*d-2*t*(1-d*d)-(2*t*d*d+3*d-2*t))
root = 4*t/(3+sqrt(9+16*t*t))
check(3*root-2*t*(1-root*root))
check(2*t*root-(sqrt(9+16*t*t)-3)/2)
check((2*u*u+3*u)-(2*t*t+5*t)-((u-t)*(2*u+2*t+3)-2*t))
weight = (1-x*x)**Q(3,2)*exp(2*s*x)
check(diff(weight,x)/weight*(1-x*x) - (2*s*(1-x*x)-3*x))
print('Symbolic radial, node, comparison and integration identities checked.')
