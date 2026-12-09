import sys, time, math, resource
import numpy as np
sys.path.insert(0, '/home/user/quantumalgorithms')
from experiments.exp050_first_kind_search_numpy import Problem

n = int(sys.argv[1])
cases = [(1, 4, 0.9239311655124351), (1, 8, 1.005249746937428), (2, 5, 0.7233), (3, 4, 1.3)]
prob = Problem(n); N1 = prob.N1
dist = np.array([min((j - i) % N1, (i - j) % N1) for (i, j) in prob.pairs])
worst = 0.0
for (a, b, w) in cases:
    if b > N1 // 2: continue
    rho = np.full(len(prob.pairs), 1e-12); rho[dist == a] = 1.0; rho[dist == b] = w
    x = np.log(rho)
    t0 = time.time(); fv = prob.value(x); t1 = time.time()
    if len(sys.argv) > 2:
        fg = prob.value_grad(x)[0]; t2 = time.time()
        d = abs(fv - fg); worst = max(worst, d)
        print(f"n={n} (a,b,w)=({a},{b},{w:.4f}): value {fv:.15f}  value_grad {fg:.15f}  diff {d:.2e}   time value {t1-t0:.1f}s  value_grad {t2-t1:.1f}s")
    else:
        print(f"n={n} (a,b,w)=({a},{b},{w:.4f}): value {fv:.15f}  time {t1-t0:.1f}s")
print("max diff", worst, " peak RSS MB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
