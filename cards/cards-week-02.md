# Review cards · Week 2 (12 Dec 2026)

1. **How do I read a dict value with a default if the key doesn't exist?**
   `d.get(key, default)`, e.g. `count[c] = count.get(c, 0) + 1`

2. **`sorted("eat")` returns a list. How do I get back a string?**
   `"".join(sorted(s))`, with no space between the quotes (`" ".join` gives `"a e t"`).

3. **How are the two pointers placed and moved?**
   `i = 0`, `j = len(arr) - 1`, `while i < j`. `i` moves right, `j` moves left, until they meet in the middle.

4. **In `1 - y**2 * x`, what does Python compute first?**
   Order: `**` → `*` → `-`, i.e. `1 - ((y**2) * x)`. For `(1 - y²)·x` write `(1 - y**2) * x`.

5. **Why does `np.tanh(z)` break `backward()` if `z` has `requires_grad=True`?**
   NumPy returns an array that doesn't remember which operations produced it (no graph), so gradients can't flow back. Inside the graph use only torch ops: `torch.tanh(z)`.
