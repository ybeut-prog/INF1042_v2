notes = [78, 85, 92, 67, 85, 74]
print(notes)
print(f"premier {notes[0]}, dernier {notes[5]}")
notes.append(88)
notes.remove(85)

#nouveau notes
print(f"nouveau{notes}")


low = notes[0]
high = 0
total = 0
#trouve totale, haut et bas
for index in range(len(notes)):
    if high < notes[index]:
        high = notes[index]
    if low > notes[index]:
        low = notes[index]
    total += notes[index]

print("haut",high,"bas", low)
print("totale", total)
moyenne = total / len(notes)
print("moyenne", moyenne)