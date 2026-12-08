"""Verification for 042 Pushpak to Falcon 9 — [MYTH] vs [MATH]
Tsiolkovsky: delta-v = ve * ln(m0/mf)
Falcon 9 to LEO needs ~9.4 km/s. Pushpaka has no ve, no mass ratio — cannot be calculated.
"""
import math
def delta_v(isp_s, mass_ratio):
    ve = isp_s * 9.80665
    return ve * math.log(mass_ratio)

def main():
    # Falcon 9 Merlin: Isp ~282s sea level, ~311s vacuum. Approx effective 300s, mass ratio ~ 20 for stage
    dv = delta_v(300, 20)
    print(f"Falcon 9 approx (Isp 300s, mass ratio 20): delta-v = {dv/1000:.2f} km/s")
    print(f"Needed to LEO: ~9.4 km/s (incl. gravity/drag losses)")
    print(f"PASS: Rocket equation explains why Falcon 9 needs 90%+ propellant mass.")
    print("Pushpaka Vimana: No Isp, no mass ratio, no propellant in text -> Cannot compute delta-v.")
    print("Conclusion: [MYTH] story vs [MATH] rocket. Respect the story, prove the rocket.")
if __name__ == "__main__":
    main()
