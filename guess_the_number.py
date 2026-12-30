import random

hemligt = random.randint(1, 10)
gissningar = 0

print("Gissa talet! Det ligger mellan 1 och 10.")

while True:
    try:
        gissning = int(input("Din gissning: "))
    except ValueError:
        print("Skriv ett heltal.")
        continue

    gissningar += 1

    if gissning < hemligt:
        print("För lågt!")
    elif gissning > hemligt:
        print("För högt!")
    else:
        print(f"Rätt! Du klarade det på {gissningar} gissningar.")
        break