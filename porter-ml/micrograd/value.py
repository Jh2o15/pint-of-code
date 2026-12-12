"""micrograd/Value — a scalar that remembers how it was computed.

My own autograd engine, built from scratch (originally in toGoog/cositas_mias/value.py).
Each Value stores its data, its gradient, the Values it came from (_prev),
and a _backward function that pushes out.grad to its children (chain rule).

Status:
- [x] __add__, __mul__, backward (topological sort), checked against a numerical gradient.
- Included exp, pow, tanh,  truediv. 
"""
import math


class Value:
    def __init__(self, data, _children=(), _op=""):
        self.data = data
        self.grad = 0.0
        self._prev = set(_children)
        self._op = _op
        self._backward = lambda: None

    def __repr__(self):
        return f"Value(data={self.data}, grad={self.grad})"

    def __add__(self, other):
        out = Value(self.data + other.data, (self, other), "+")

        def _backward():
            self.grad += out.grad
            other.grad += out.grad

        out._backward = _backward
        return out

    def __mul__(self, other):
        out = Value(self.data * other.data, (self, other), "*")

        def _backward():
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad

        out._backward = _backward
        return out

    def tanh(self):

        t = math.tanh(self.data) 
        out = Value(t,(self,),"tanh")

        def _backward():
            self.grad += (1-out.data**2) * out.grad 

        out._backward = _backward 
        return out

    def __sub__(self,other):
        out = Value(self.data - other.data, (self,other),'-')

        def _backward():
            self.grad +=  out.grad 
            other.grad += - out.grad

        out._backward = _backward 
        return out 

    def __pow__(self,n):
        out = Value(self.data ** n, (self,),'**') 

        def _backward(): 
            self.grad += n * (self.data **(n -1) ) * out.grad

        out._backward = _backward 

        return out

    def exp(self):
        out = Value(math.exp(self.data),(self,),'exp')

        def _backward():
            self.grad += out.grad * out.data

        out._backward = _backward 

        return  out 

    def __truediv__(self, other):
        out = Value( self.data/other.data, (self,other),'/')

        def _backward():
            self.grad += out.grad / other.data 
            other.grad += -out.grad * self.data / other.data **2 

        out._backward = _backward 

        return out

    def backward(self):
        topo = []
        visited = set()

        def build(v):
            if v not in visited:
                visited.add(v)
                for child in v._prev:
                    build(child)
                topo.append(v)

        build(self)
        self.grad = 1.0
        for node in reversed(topo):
            node._backward()



if __name__ == "__main__":
    # Sanity check: L = a*b + c, compare dL/da with a central-difference estimate.
    a, b, c = Value(2.0), Value(3.0), Value(4.0)
    L = a * b + c
    L.backward()

    def f(a, b, c):
        return a * b + c

    h = 1e-5
    num_grad_a = (f(2.0 + h, 3.0, 4.0) - f(2.0 - h, 3.0, 4.0)) / (2 * h)
    print(f"numerical: {num_grad_a:.6f} vs backprop: {a.grad}")
