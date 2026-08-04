from src.operators import Operators

ops = Operators(
    cutoff=151,
    phi_max=8 * 3.14159265,
)

ops.summary()

print("Identity:", ops.I.shape)
print("Phase:", ops.phi_operator.shape)
print("Charge:", ops.charge_operator.shape)
print("Charge²:", ops.charge_squared.shape)
print("Cos(phi):", ops.cos_phi.shape)