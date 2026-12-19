"""One-loop tilt curvature in lattice units. Run with Python 3.11+ and NumPy.
t=0 implements Appendix A. The alternative uses a half-centered gradient mixture.
"""
import numpy as np


def coefficient(n, t):
    """Shell sum using permutation symmetry. Exclude exactly one zero mode."""
    k = 2*np.pi*np.arange(n)/n
    link = 4*np.sin(k/2)**2
    central = np.sin(k)**2
    q = np.add.outer(link, link).ravel()
    c = np.add.outer(central, central).ravel()
    total = 0.
    for i in range(len(q)):
        h = q[i]+q
        r = c[i]+c
        if i == 0:
            h, r = h[1:], r[1:]
        total += np.sum((r+2*((1-t)*h+t*r))/h**2)
    return total/n**4


def check_position_space(n, t):
    """Coordinate-space Hessian via finite differences of the field action.
    Assemble the full matrix from quadratic forms using polarization. Project
    away the constant mode by pinning one site (determinant ratio is invariant).
    """
    size = n**4
    def action(field, v):
        lap = np.zeros_like(field)
        g = np.zeros_like(field)
        for mu in range(4):
            slope = v if mu == 0 else 0.
            dp = np.roll(field,-1,axis=mu)-field+slope
            dm = field-np.roll(field,1,axis=mu)+slope
            lap += dp-dm
            g += (1-t)*(dp**2+dm**2)/2 + t*((dp+dm)/2)**2
        return 0.5*np.sum((lap+g)**2,axis=(0,1,2,3))

    # lambda=1. A five-point stencil differentiates the quartic polynomial exactly.
    basis = np.eye(size)[:,1:]
    def matrix(v):
        def quadratic(x):
            x = x.reshape((n,)*4+(-1,))
            return (-action(2*x,v)+16*action(x,v)-30*action(0*x,v)
                    +16*action(-x,v)-action(-2*x,v))/12
        d = quadratic(basis)
        h = np.diag(d)
        i,j = np.triu_indices(size-1,1)
        for a in range(0,len(i),128):
            p,q = i[a:a+128],j[a:a+128]
            h[p,q] = h[q,p] = (quadratic(basis[:,p]+basis[:,q])-d[p]-d[q])/2
        return h
    h0, hp, hm = matrix(0.), matrix(1.), matrix(-1.)
    assert np.allclose(hp,hm,atol=1.e-10)
    return np.trace(np.linalg.solve(h0,(hp+hm)/2-h0))/size


if __name__ == '__main__':
    print('N     t=0            t=0.5')
    for n in (3,4,8,12,16,24,32,48,64):
        results = [coefficient(n,t) for t in (0.,0.5)]
        if n==3:
            for t, result in zip((0.,0.5),results):
                check = check_position_space(n,t)
                assert abs(check-result)<1.e-10, (check,result)
                print(f'Coordinate check N={n}, t={t}: {check:.12f}')
        print(f'{n:2}    {results[0]:.10f}   {results[1]:.10f}')
