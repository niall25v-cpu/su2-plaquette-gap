"""Exact arithmetic behind the four lower bounds. Python standard library only."""
from fractions import Fraction as F
from itertools import combinations, product


def require(test, msg):
    if not test:
        raise ValueError(msg)


def interval(p, odd):
    # For 0 <= lambda <= 9/8, t >= 2 lambda/9 and u >= lambda/3.
    h = F(9, 8)
    for k, r in [(5, F(2, 9)), (3, F(1, 3))]:
        require(2*r*r*h+k*r <= F(4, 3), 'small parameter bound')
    if odd:
        return F(27, 4)+F(1-p, 4)*h
    return F(9, 4)+F(1-3*p, 12)*h


def certify(p, odd, nums, target):
    a, b, c, r, e, f = [F(k, 1000) for k in nums]
    for v, w in [(a,b),(c,r),(e,f)]:
        require(v >= 0 and w >= 0 and v**2+w**2 <= 1, 'support outside disk')
    # In the large parameter branch, replace each norm by its supporting line.
    # Evaluate the affine bound apart from -2*p*sqrt(3)*X in units of 3/16.
    def affine(x):
        t = (5*c+r*x-5)/4
        u = (3*e+f*x-3)/4
        w = 3*a+4*b*t
        A, B = 12*u, 12+20*t
        R = B+2*(w-3)
        return (3*B+(p-3)*A if odd else R+(p-1)*A)+6*p
    slope = affine(1)-affine(0)
    intercept = F(3,16)*affine(0)
    small = interval(p, odd)
    require(slope > 0 and slope**2 > 12*p*p, 'slope')
    require(min(intercept, small) > target, 'intercept or small branch')
    print(f'p={p} {"odd" if odd else "physical"}  small >= {small}  large >= {intercept}'
          f'  squared slope margin = {slope**2-12*p*p}  target > {target}')


def geometry():
    # Fine positive links are (tail, direction). A lower corner owns a face.
    def step(x, i, k=1):
        return tuple(t+k*(i==j) for j,t in enumerate(x))
    def links(x, i, j):
        return {(x,i),(x,j),(step(x,i),j),(step(x,j),i)}
    center = (1,1,1)
    chosen = [(x,i,2) for i in (0,1) for x in (center,step(center,i,-1))]
    spine = (center,2)
    pages = [links(*p) for p in chosen]
    require(all(a & b == {spine} for a,b in combinations(pages,2)), 'spine')
    owned = {(x,i) for x in product(range(3),repeat=3) for i in range(3)}
    require(len(owned)==81 and len(set.union(*pages))==13 and
            set.union(*pages) <= owned, 'cell decomposition')
    faces = [(x,i,j) for x in product(range(3),repeat=3)
             for i,j in combinations(range(3),2) if (x,i,j) not in chosen]
    require(len(faces)==77, 'perturbing faces')
    require(all(all(t//3 in (0,1) for t in y)
                for face in faces for y,_ in links(*face)), 'coarse support')
    print('Geometry of 3 x 3 x 3 cell checked. 81 links, 13 in the book, 77 other faces.')


def main():
    certify(3,False,(714,700,620,784,435,900),F(11,10))
    certify(4,False,(600,800,557,830,361,932),F(3,10))
    certify(3,True,(0,0,720,693,0,0),F(6))
    certify(4,True,(0,0,638,770,638,770),F(11,2))
    geometry()


if __name__ == "__main__":
    main()
