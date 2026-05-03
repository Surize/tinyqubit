# tinyqubit

A single-qubit simulator in pure Python. Written from scratch to actually understand how amplitudes, gates and measurement fit together, instead of just reading the matrix definitions in a textbook.

No dependencies beyond the standard library (`random`, `math`, `cmath`).

## Usage

```python
from qubit import Qubit

q = Qubit()                 # starts in |0>
q.hadamard_gate()           # superposition

print(q)                    # (0.71)|0> + (0.71)|1>
print(q.probabilities())    # {'|0>': 0.5, '|1>': 0.5}

print(q.measure())          # 0 or 1
print(q)                    # collapsed to whichever side won
```

## Reproducible measurements

`measure()` takes an optional callable that returns a float in `[0, 1)`. Pass a seeded source to make tests deterministic:

```python
import random
rng = random.Random(42).random
q.measure(rng=rng)
```

## What's missing

- **Multi-qubit registers.** No entanglement, no CNOT, no Bell states. Doing this properly means a state vector of length 2^n with gates as matrices acting on selected qubits.
- **Noise and decoherence.** Pure unitary evolution only.
- **Performance.** Written for clarity, not speed.

## Why

Writing the Hadamard gate as three lines of arithmetic makes it click in a way that staring at the matrix never quite did.
