"""
Autors: Alise Lipska
Datums: 02.12.2026
Speles merkis: Iziet cauri visiem līmeņiem un uzvarēt spēli.

"""
vārds = input("Ievadi varoņa vārdu: ")
spēks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

rezultats = (spēks ** 2) * veiksme // 2 # Aprēķina varoņa kopējos punktus duelī

print(f"{vārds} duelī iegūst: {rezultats:.1f} punktus!")