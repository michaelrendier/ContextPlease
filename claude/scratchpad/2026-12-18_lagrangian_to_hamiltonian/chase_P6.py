import sys, numpy as np
sys.path.insert(0, "/home/rendier/Projects/ThePlace")
from ValaQuenta.engines.physics.witches_hat import maths as WH
mod = WH.lagrangian_sm(mu2=1.0, lam=1.0); V2, _ = WH.model_plane(mod); top = WH.hilltop(mod); R = mod["brim_radius"]
print("dt_scale  steps  W_code  W_jacobi  rel_diff   (aim 0.2)")
for dts in (0.01, 0.005, 0.0025, 0.00125):
    path = WH.trace_plane(mod, (R, 0.0), top, 0.2, None, steps=int(4000*0.01/dts), dt_scale=dts)
    x, y = path["x"], path["y"]; E = float(V2(*top)); z = np.array([float(V2(a, b)) for a, b in zip(x, y)])
    c = np.sqrt(np.maximum(2*(E - z), 0)); seg = np.hypot(np.diff(x), np.diff(y)); Wq = float(np.sum(0.5*(c[:-1] + c[1:])*seg)); Wc = float(path["W"][-1])
    print(f"{dts:<9} {len(x)-1:<6} {Wc:.6f} {Wq:.6f} {abs(Wc-Wq)/Wc:.2e}")
# which side is off: energy conservation along the leapfrog path (speed from E-V vs speed from step)?
path = WH.trace_plane(mod, (R, 0.0), top, 0.2, None); x, y = path["x"], path["y"]
z = np.array([float(V2(a, b)) for a, b in zip(x, y)]); dW = np.diff(path["W"]); seg = np.hypot(np.diff(x), np.diff(y))
speed_step = seg/ (dW/ np.maximum(seg, 1e-30))   # dW = v^2 dt, seg = |v| dt  => dt = seg/|v|; cannot separate without dt: use dW/seg = |v|
v_from_W = dW/np.maximum(seg, 1e-30); v_from_E = np.sqrt(np.maximum(-2*z, 0))
print("max |v_from_W - v_from_E| =", float(np.max(np.abs(v_from_W[1:-1] - 0.5*(v_from_E[1:-2]+v_from_E[2:-1])))), " last point:", len(x))
