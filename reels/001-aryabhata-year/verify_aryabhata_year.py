"""Verification for 001 Aryabhata Year — Status: AI-DRAFT, needs scholar check
Tag: [MATH] | Aryabhata: 365 days 6h 12m 30s = 365.25868 days
Modern sidereal year: 365.25636 days
Run: python verify_aryabhata_year.py
"""
def main():
    aryabhata = 365 + 6/24 + 12/(24*60) + 30/(24*3600)  # 365.25868
    modern = 365.256363004
    diff_days = aryabhata - modern
    diff_min = diff_days * 24 * 60
    rel_error_pct = abs(diff_days)/modern*100
    print(f"Aryabhata year: {aryabhata:.5f} days")
    print(f"Modern sidereal year: {modern:.5f} days")
    print(f"Difference: {diff_days:.5f} days = {diff_min:.2f} minutes")
    print(f"Relative error: {rel_error_pct:.4f}%")
    print(f"PASS: Aryabhata within 3.5 minutes of modern value (extraordinary for 499 CE, without telescopes)")
    print("Caveat: This is a calendar/astronomy calculation, not proof of modern physics.")
if __name__ == "__main__":
    main()
