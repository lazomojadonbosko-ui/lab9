# B_notat_cmimet.py

# Notat
pike = int(input("Pike: "))

if 90 <= pike <= 100:
    print("Niveli: Shkëlqyeshëm")
elif 80 <= pike < 90:
    print("Niveli: Shumë mirë")
elif 70 <= pike < 80:
    print("Niveli: Mirë")
elif 60 <= pike < 70:
    print("Niveli: Mjaftueshëm")
elif 0 <= pike < 60:
    print("Niveli: Dobët")
else:
    print("Niveli: Vlerë e pavlefshme")

# Çmimet
cmimi = float(input("Cmimi: "))

if cmimi < 100:
    print("Etiketa: I lirë")
elif 100 <= cmimi < 500:
    print("Etiketa: Mesatar")
else:
    print("Etiketa: I shtrenjtë")
