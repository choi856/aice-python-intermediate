raw_names = [
        " aMARA Okafor ",
        "bRAIN MWANGI",
        " JEAN-CLAUDE niyonZIMA ",
        "Aline UWIMANA ",
        " FATIMA Bello"
]

cleaned_names = [name.strip().title() for name in raw_names]
kilometres = [1, 2, 5, 10, 15]

metres = [km * 1000 for km in kilometres]

print("Cleaned names:", cleaned_names)
print("Converted distances in metres:", metres)
