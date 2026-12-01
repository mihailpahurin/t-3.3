print("*** Arvu numbrid ***")#ma kirjutan siin "
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))#ma sisesta siin )
        break
    except ValueError: #ma lisatun siin :
        print("See ei ole täisarv")
if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0 
    summa = 0 #ma kustutan =
    b = arv
    while b > 0:
        number = b % 10
        summa += number #vahetatud + ja =
        kogus += 1
        b = b // 10
    print("Arvus on", kogus ,"numbrit")#ma lisatun siin , 
    print("Numbrite summa:", summa)
