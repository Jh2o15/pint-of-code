"""MLP 2 -> 4 -> 1 as an nn.Module — 12 Dec 2026 (Week 2)

Goal: write a tiny MLP in PyTorch FROM SCRATCH and train it on 4 made-up points.
Everything between the two marker lines below is yours to write (no skeleton).

Spec:
- A class MLP(nn.Module) with two layers: Linear(2, 4) and Linear(4, 1).
- forward: linear -> tanh -> linear -> tanh. Input (N, 2) -> output (N, 1).
- Create `model = MLP()`.
- Loss: MSE · Optimizer: SGD over model.parameters(), lr = 0.1.
- Train for 100 steps: forward -> loss -> zero_grad -> backward -> step.
- Append loss.item() to a list called `losses` every step; print it every 20 steps.

The checks at the bottom only need two names from you: `model` and `losses`.

Exit check (answer before moving on):
- Does the loss go down? By roughly how much between step 0 and step 100?
- How many parameters does the model have? (You said 17 by hand.)
- Why do we call optimizer.zero_grad() every step?

Error log:
- self.layer1 @ x : a layer is called as a function eg self.layer1(x)
where self.layer = nn.Linear(n_input, n_output)  the Linear layer is the stack of neurons  X@ W_T +b 

- losses.add: list uses append and sets use add 

Run: conda activate qdl && python day-2026-12-12_mlp_nn_module.py
"""
import torch
import torch.nn as nn

torch.manual_seed(0)

#training data
# 4 made-up points: inputs (4, 2) and targets (4, 1), targets in [-1, 1] because of the final tanh.
X = torch.tensor([[2.0, 3.0], [3.0, -1.0], [0.5, 1.0], [1.0, 1.0]])
Y = torch.tensor([[1.0], [-1.0], [-1.0], [1.0]])

# ==================== YOUR CODE STARTS HERE ====================

class MLP(nn.Module):
    def __init__(self):
        super().__init__()
        self.layer1 = nn.Linear(2,4)
        self.layer2 = nn.Linear(4,1)

    def forward(self, x):
        t = torch.tanh( self.layer1(x) )
        t = torch.tanh(self.layer2(t) ) 

        return t

model = MLP()
loss_fn = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(),lr = 0.1)

#####Training#######

losses = [] 

for step in range(500):
    pred = model(X)
    loss = loss_fn(pred,Y)

    optimizer.zero_grad() # set zero the grad in each step 
    loss.backward()       # compute my grad to check in which direction to move
    optimizer.step()      # move one step in that direction

    losses.append(loss.item())

    if step % 20 ==0:
        print(f"step {step}: loss {loss.item():.4f}")

# ===================== YOUR CODE ENDS HERE =====================

# ---------- Checks (don't edit) ----------
n_params = sum(p.numel() for p in model.parameters())
print(f"\nparameters: {n_params} (expected 17)")
assert n_params == 17, "Wrong number of parameters: check the two nn.Linear sizes."

out = model(X)
assert out.shape == (4, 1), f"Output shape is {tuple(out.shape)}, expected (4, 1)."
assert out.abs().max() <= 1, "Outputs must be in [-1, 1]: is the final tanh there?"

assert len(losses) == 500, f"Expected 100 losses, got {len(losses)}."
print(f"loss: step 0 = {losses[0]:.4f} -> step 99 = {losses[-1]:.4f}")
assert losses[-1] < losses[0], "Loss did not go down: check zero_grad / backward / step order."

print("\nprediction vs target:")
with torch.no_grad():
    for pred, y in zip(model(X), Y):
        print(f"  {pred.item():+.3f}  vs  {y.item():+.0f}")
print("\nAll checks passed ✅")
