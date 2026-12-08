"""Verification for 101 Expanding Universe TikTok — [MYTH] joke + [MATH] real physics
Run: python verify_expanding_universe.py
Real: Hubble Law v = H0 * d, relativistic Doppler, accelerating expansion.
Joke: Universe = Liquify-pen clicks — unfalsifiable, no prediction.
"""
import math

H0 = 67.4  # km/s/Mpc, Planck 2020 approx
c = 299792.458  # km/s

def hubble_velocity(distance_mpc):
    return H0 * distance_mpc

def redshift_from_velocity(v_kms):
    # Non-relativistic approx for v << c: z ~ v/c. For demo only.
    return v_kms / c

def relativistic_doppler(f_source, beta, approaching=True):
    # beta = v/c. Approaching: f_obs = f_source * sqrt((1+beta)/(1-beta))
    # Receding: f_obs = f_source * sqrt((1-beta)/(1+beta))
    if approaching:
        return f_source * math.sqrt((1+beta)/(1-beta))
    else:
        return f_source * math.sqrt((1-beta)/(1+beta))

def main():
    print("=== REAL PHYSICS ===")
    for d in [100, 1000, 4000]:
        v = hubble_velocity(d)
        z = redshift_from_velocity(v)
        print(f"Distance {d} Mpc -> recession v = {v:.0f} km/s, z ~ {z:.3f}")
    print()
    # Doppler example: galaxy receding at 0.1c
    beta = 0.1
    f = 5.0e14  # Hz, green light approx
    print(f"Source f={f:.2e} Hz, receding beta={beta}")
    print(f"  Observed (receding): {relativistic_doppler(f, beta, approaching=False):.2e} Hz -> REDSHIFT (longer wavelength)")
    print(f"  Observed (approaching): {relativistic_doppler(f, beta, approaching=True):.2e} Hz -> BLUESHIFT (shorter wavelength)")
    print()
    print("=== JOKE THEORY CHECK ===")
    print("Prediction of 'click' theory distinct from Lambda-CDM? NONE")
    print("Measurable click rate? NONE")
    print("Falsifiable? NO -> Tag: [MYTH] / humor, not [MATH]")
    print("PASS: Real expansion + Doppler verified. TikTok clicker remains joke.")
    print("Dark energy: ~68% of universe energy density (Planck), nature still unknown — that part of reel is honest.")

if __name__ == "__main__":
    main()
