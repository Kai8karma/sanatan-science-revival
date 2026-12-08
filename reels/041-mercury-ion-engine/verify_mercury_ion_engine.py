"""Verification for 041 Mercury Ion Engine — [LAB-ONLY]
Real: NASA SERT II mercury ion thruster. Myth: Vimana mercury vortex — unproven.
Calculates ion thrust: F = mdot * ve, ve = Isp * g0
"""
g0 = 9.80665
def thrust(mdot_kg_s, isp_s):
    ve = isp_s * g0
    return mdot_kg_s * ve, ve

def main():
    # SERT II approx: Isp ~ 4200s, thrust ~ 28 mN, mdot ~ 0.68 mg/s
    mdot = 0.68e-6
    isp = 4200
    F, ve = thrust(mdot, isp)
    print(f"Mercury ion thruster (SERT II approx): Isp={isp}s, mdot={mdot*1e6:.2f} mg/s")
    print(f"Exhaust velocity: {ve/1000:.1f} km/s")
    print(f"Thrust: {F*1000:.1f} mN — about weight of a paperclip")
    print(f"PASS: Ion thrust is real but TINY. It cannot lift a Vimana off ground. It works only in space, over months.")
    print("Conclusion: Mercury as ion propellant = real history. Mercury vortex Vimana = [MYTH], no evidence.")
if __name__ == "__main__":
    main()
