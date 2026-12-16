from fractions import Fraction as Q
def mean(a,b,m,n):
    t=Q(1,m)+Q(1,n)
    s=Q(a,m)+Q(b,n)
    return t*s,s/t
for z in [(3,3,4,4),(30,30,400,400),(2,7,2,5),(9,14,2,5),(3,3,2,2)]:
    print(z,*(str(x) for x in mean(*z)))
assert mean(30,30,400,400)[1]==10*mean(3,3,4,4)[1]
assert mean(9,14,2,5)[1]-mean(2,7,2,5)[1]==7
def inv(x,y):return ((2*x-y)/Q(7),(4*y-x)/Q(7))
def cov(x,y):return (4*x+y,x+2*y)
x=(3,5)
assert cov(*inv(*x))==x
print('matrix identical',x,'printed',*[str(4*z) for z in inv(*inv(*x))],'normalized',*cov(*inv(*x)))
assert mean(3,3,4,4)==(Q(3,4),3)
assert mean(3,3,2,2)==(3,3)
assert tuple(4*z for z in inv(*inv(*x)))!=x
