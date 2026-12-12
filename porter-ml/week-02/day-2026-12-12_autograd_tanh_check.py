"""Autograd · check dy/dw of a tanh neuron — Dec 12, 2026 (Week 2)

By hand: z = w*x + b, y = tanh(z)
  dy/dz = 1 - tanh(z)^2 = 1 - y^2
  dz/dw = x            (b and x are constants with respect to w)
  => dy/dw = (1 - y^2) * x ;  dy/db = (1 - y^2)
Result: w.grad = 1.2695 = hand-derived formula. ✅  (conda env: qdl)

Error log:
- dz/dw = x, not x + b: differentiating with respect to w, the +b vanishes.
- np.tanh breaks the graph: inside the graph use only torch ops (torch.tanh).
- print(a) * b multiplies the None that print returns -> close the parenthesis at the end.
- 1 - y**2 * x = 1 - (y**2 * x): multiplication goes first; write (1 - y**2) * x.
"""
import torch

x = torch.tensor(2.0)
w = torch.tensor(-0.5, requires_grad=True)
b = torch.tensor(0.3, requires_grad=True)

y = torch.tanh(w * x + b)
y.backward()

print(w.grad)                         # tensor(1.2695)
print((1 - y.item() ** 2) * x.item())  # 1.2695...
