alf = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
text = open("shifr.txt").read().lower()
key = "здарова"
result = " "
y=len(text)//len(key)+1
key1=key*y
for num, simb in enumerate(text):
    if simb in alf:
        a = alf.find(simb)
        b = alf.find(key1[num])
        result += alf[(a + b) % len(alf)]

print(result)
for x in alf:
    print(x,(result.count(x) / len(result)))
