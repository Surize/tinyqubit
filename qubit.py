import random
import math
import cmath


class Qubit:
    """Simple simulation of a single qubit with complex amplitudes."""

    def __init__(self, alpha=1 + 0j, beta=0 + 0j):
        """Initialize a qubit with amplitudes for |0> and |1>."""
        self.alpha = complex(alpha)
        self.beta = complex(beta)
        self.normalize()

    def normalize(self):
        """Normalize the qubit so that the total probability is 1."""
        norm = math.hypot(abs(self.alpha), abs(self.beta))

        if norm == 0:
            raise ValueError("A qubit cannot have zero amplitudes only.")

        self.alpha /= norm
        self.beta /= norm

    def probabilities(self):
        """Return the measurement probabilities for |0> and |1>."""
        return {
            "|0>": abs(self.alpha) ** 2,
            "|1>": abs(self.beta) ** 2,
        }

    def measure(self, rng=random.random):
        """Measure the qubit and collapse it to |0> or |1>."""
        result = 0 if rng() < abs(self.alpha) ** 2 else 1

        if result == 0:
            self.alpha = 1 + 0j
            self.beta = 0 + 0j
        else:
            self.alpha = 0 + 0j
            self.beta = 1 + 0j

        return result

    def x_gate(self):
        """Apply the Pauli-X gate, similar to a classical NOT operation."""
        self.alpha, self.beta = self.beta, self.alpha

    def y_gate(self):
        """Apply the Pauli-Y gate."""
        self.alpha, self.beta = -1j * self.beta, 1j * self.alpha

    def z_gate(self):
        """Apply the Pauli-Z gate by flipping the phase of |1>."""
        self.beta = -self.beta

    def hadamard_gate(self):
        """Apply the Hadamard gate to create or change superposition."""
        self.alpha, self.beta = (
            (self.alpha + self.beta) / math.sqrt(2),
            (self.alpha - self.beta) / math.sqrt(2),
        )

    def phase_gate(self, phase):
        """Apply a phase rotation to the |1> amplitude."""
        self.beta *= cmath.exp(1j * phase)

    def s_gate(self):
        """Apply the S gate, a phase shift of pi / 2."""
        self.phase_gate(math.pi / 2)

    def t_gate(self):
        """Apply the T gate, a phase shift of pi / 4."""
        self.phase_gate(math.pi / 4)

    def _format_complex(self, value):
        """Format complex numbers in a compact readable way."""
        if abs(value.imag) < 1e-10:
            return f"{value.real:.2f}"
        if abs(value.real) < 1e-10:
            return f"{value.imag:.2f}j"
        return f"{value.real:.2f}{value.imag:+.2f}j"

    def __str__(self):
        """Return a readable string representation of the qubit state."""
        return (
            f"({self._format_complex(self.alpha)})|0> + "
            f"({self._format_complex(self.beta)})|1>"
        )

    def __repr__(self):
        """Return an unambiguous representation useful for debugging."""
        return f"Qubit(alpha={self.alpha!r}, beta={self.beta!r})"
