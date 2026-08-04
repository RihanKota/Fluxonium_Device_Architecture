from src.fluxonium import FluxoniumQubit
from src.hamiltonian import FluxoniumHamiltonian

qubit = FluxoniumQubit()

H = FluxoniumHamiltonian(qubit)

energies = H.eigenvalues()

print()

print("Lowest 10 Energy Levels")

for i in range(10):

    print(i, energies[i])