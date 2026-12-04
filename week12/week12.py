# etkinlik1
def birlestir(liste1, liste2):
    yeni_liste = liste1 + liste2
    print(yeni_liste)


# etkinlik2
def ortak_elemanlar(a_listesi, b_listesi):
    for eleman in a_listesi:
        if eleman in b_listesi:
            print(eleman)


# etkinlik3
def palindrom_kontrol(liste):
    if liste == liste[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")


# etkinlik4
def second_largest(lst):
    en_buyuk = max(lst)
    ikinci = None
    for sayi in lst:
        if sayi != en_buyuk:
            if ikinci is None or sayi > ikinci:
                ikinci = sayi
    return ikinci


# etkinlik5
def filter_range(lst):
    aralik_listesi = []
    for sayi in lst:
        if 10 <= sayi <= 50:
            aralik_listesi.append(sayi)
    return aralik_listesi


#test
list1 = [1, 2, 3, 4]
list2 = ["Red", "Green", "Black"]
birlestir(list1, list2)

list_a = [1, 2, 3, 4, 5]
list_b = [3, 4, 5, 6, 7]
ortak_elemanlar(list_a, list_b)

palindrom_kontrol([1, 2, 3, 2, 1])
palindrom_kontrol([1, 2, 3, 4])

print(second_largest([10, 3, 8, 10, 2]))
print(filter_range([5, 10, 23, 50, 75, 12]))