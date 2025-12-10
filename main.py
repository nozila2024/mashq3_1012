#1-misol
n = int(input())

if n % 5 == 0 and n % 2 == 0:
    print("5 ga ham, 2 ga ham bo‘linadi")
elif n % 5 == 0:
    print("Faqat 5 ga bo‘linadi")
elif n % 2 == 0:
    print("Faqat 2 ga bo‘linadi")
else:
    print("Ikkalasiga ham bo‘linmaydi")

#2-misol
yosh = int(input())

if yosh < 7:
    print("Bog‘cha")
elif yosh < 18:
    print("Maktab")
elif yosh < 23:
    print("Talaba")
else:
    print("Katta yosh")

#3-misol
a = int(input())
b = int(input())
c = int(input())

if a == b == c:
    print("Uchala son teng")
elif a == b or b == c or a == c:
    print("Ikki son teng")
else:
    print("Hech biri teng emas")

#4-misol
n = int(input())

if n > 100:
    print("100 dan katta")
elif n == 100:
    print("100 ga teng")
else:
    print("100 dan kichik")

#5-misol
n = int(input())

if n % 2 == 0 and n < 10:
    print("Juft va 10 dan kichik")
elif n % 2 == 0:
    print("Juft, lekin 10 dan katta")
else:
    print("Toq son")
