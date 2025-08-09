import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from PIL import Image

img = Image.open("Image20250721144730.png").convert("L")
img_array = np.array(img)

r, c = img_array.shape
assert r == c and ((r & (r - 1)) == 0), "Image must be 2^n x 2^n"

q = int(np.log2(r))      
Q = 2 * q + 1            
def initAmps(qc: QuantumCircuit, img):
    flat = img.flatten().astype(float)
    norm = np.linalg.norm(flat)
    qc.initialize((flat / norm), list(range(1, Q)))

def qhed(qc: QuantumCircuit):
    qc.h(0)
    D = np.roll(np.eye(2**Q), 1, axis=1)
    qc.unitary(D, range(Q))
    qc.h(0)

def make_edge_image(sv, rows, cols):
    edge = np.zeros(rows * cols, dtype=float)
    for i in range(rows * cols):
        if (i + 1) % cols == 0:
            continue
        edge[i] = abs(sv[i*2 + 1])
    edge.resize(rows, cols)
    edge /= edge.max()
    return edge

# 1) Horizontal edges
qc_h = QuantumCircuit(Q)
initAmps(qc_h, img_array)
qhed(qc_h)
qc_h.save_statevector()

sim = AerSimulator(method="statevector")
tqc = transpile(qc_h, sim)
sv_h = sim.run(tqc).result().get_statevector()

e_h = make_edge_image(sv_h, r, c)
Image.fromarray((e_h * 255).astype(np.uint8)).save("horizontal.png")

# 2) Vertical edges (by transposing input)
qc_v = QuantumCircuit(Q)
initAmps(qc_v, img_array.T)
qhed(qc_v)
qc_v.save_statevector()

tqc = transpile(qc_v, sim)
sv_v = sim.run(tqc).result().get_statevector()

e_v = make_edge_image(sv_v, r, c).T
Image.fromarray((e_v * 255).astype(np.uint8)).save("vertical.png")

# 3) Combined edges via Euclidean norm
combined = np.sqrt(e_h**2 + e_v**2)
Image.fromarray((combined * 255).astype(np.uint8)).save("combined.png")
