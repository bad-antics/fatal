from fatal.core import FatalEngine
f=FatalEngine()
for s in ["ecstasy","obesity","obscenity","fascination","vertigo"]:
    info=f.analyze_strategy(s)
    print(f"{s}: {info['principle']}")
print(f"\nDiagnosis: {f.diagnose_system({'growth_rate':90,'speed':95,'transparency':80})}")
print(f"Aphorism: {f.generate_fatal_aphorism()}")
