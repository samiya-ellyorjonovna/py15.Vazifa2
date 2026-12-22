print("Oddiy kalkulator")

amal = input("Tanlov (+,-,/,*): ")
son1 = float(input("Birinchi raqam: "))
son2 = float(input("Ikkinchi raqam: "))

if amal == "+":
    print("Natija:", son1 + son2)
elif amal == "-":
    print("Natija:", son1 - son2)
elif amal == "*":
    print("Natija:", son1 * son2)
elif amal == "/":
    if son2 != 0:
        print("Natija:", son1 / son2)
    else:
        print("Xatolik: 0  mumkin emas!")
else:
    print("Noto'g'r!")
