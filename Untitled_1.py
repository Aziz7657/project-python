#(1, 26.11) Проверить утверждение, что распределение частот
# встречаемости пар символов (“аа”, “аб”, “ав” и т.д.) уникально для автора.
# Адекватно утверждение видно только на очень больших текстах. м=макс с
#plan: чиатем 1 книгу автора и ищем эти частоты потом читаем 2 сравнием с 1 и потом книга 2 автора сбиндекс м
kniga1=open("book1.txt").read().lower()
kniga2=open("book2.txt").read().lower()
kniga3=open("book3.txt").read().lower()
slov = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
pari = [x+y for x in slov for y in slov]
c1 = [kniga1.count(x)/(len(kniga1)-1)for x in pari]
c2 = [kniga2.count(x)/(len(kniga2)-1) for x in pari]
c3 = [kniga3.count(x)/(len(kniga3)-1) for x in pari]
#for i in range(len(pari)):
 #   print(pari[i], c1[i], c2[i],c3[i])
d = [sum(abs(c1[i] - c2[i]) for i in range(len(pari)))]
print(d)
g = [sum(abs(c1[i] - c3[i]) for i in range(len(pari)))]
print(g)
