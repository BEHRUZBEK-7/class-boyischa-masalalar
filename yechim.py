# class Talaba:
#     def __init__(self, nomi, yoshi, kursi):
#         self.nomi = nomi
#         self.yoshi = yoshi
#         self.kursi = kursi
#
#
# talabalar = [
#     Talaba("Ali", 20, 2),
#     Talaba("Vali", 21, 3),
#     Talaba("Hasan", 19, 1),
#     Talaba("Husan", 22, 4),
#     Talaba("Olim", 20, 2)
# ]
#
# print("=== TALABALAR RO'YXATI ===")
# for t in talabalar:
#     print(f"{t.nomi} - {t.yoshi} yosh, {t.kursi}-kurs")
#
# class Kitob:
#     def __init__(self, nomi, muallifi, narxi):
#         self.nomi = nomi
#         self.muallifi = muallifi
#         self.narxi = narxi
#
#
# kitoblar = [
#     Kitob("Python dasturlash", "Ali", 50000),
#     Kitob("Algoritmlar", "Vali", 75000),
#     Kitob("Ma'lumotlar strukturalari", "Olim", 60000),
#     Kitob("Web dasturlash", "Hasan", 80000),
#     Kitob("Ma'shuniyat", "Husan", 45000)
# ]
#
# print("\n=== KITOBLAR RO'YXATI ===")
# for k in kitoblar:
#     print(f"{k.nomi} - {k.narxi} so'm")
#
# eng_qimmat = kitoblar[0]
# for k in kitoblar:
#     if k.narxi > eng_qimmat.narxi:
#         eng_qimmat = k
#
# print("\n=== ENG QIMMAT KITOB ===")
# print(f"Kitob nomi: {eng_qimmat.nomi}")
# print(f"Muallifi: {eng_qimmat.muallifi}")
# print(f"Narxi: {eng_qimmat.narxi} so'm")
#
# class Telefon:
#     def __init__(self, modeli, xotirasi, rangi):
#         self.modeli = modeli
#         self.xotirasi = xotirasi
#         self.rangi = rangi
#
#
# telefonlar = [
#     Telefon("iPhone 14", 128, "Qora"),
#     Telefon("Samsung S23", 256, "Oq"),
#     Telefon("Xiaomi 13", 128, "Ko'k"),
#     Telefon("Huawei P50", 512, "Kumush"),
#     Telefon("OnePlus 11", 256, "Yashil")
# ]
#
# print("\n=== TELEFONLAR RO'YXATI ===")
# jami_xotira = 0
# for t in telefonlar:
#     print(f"{t.modeli} ({t.rangi}): {t.xotirasi} GB")
#     jami_xotira += t.xotirasi
#
# print(f"\nJami xotira: {jami_xotira} GB")
#
#
# class Meva:
#     def __init__(self, nomi, vazni, narxi):
#         self.nomi = nomi
#         self.vazni = vazni
#         self.narxi = narxi
#
#
# mevalar = [
#     Meva("Olma", 1, 15000),
#     Meva("Banan", 1.5, 20000),
#     Meva("Uzum", 0.5, 12000),
#     Meva("Anor", 2, 30000),
#     Meva("Nok", 1, 10000)
# ]
#
# print("\n=== MEVALAR RO'YXATI ===")
# for m in mevalar:
#     print(f"{m.nomi} - {m.vazni} kg, {m.narxi} so'm")
#
# eng_arzon = mevalar[0]
# for m in mevalar:
#     if m.narxi < eng_arzon.narxi:
#         eng_arzon = m
#
# print("\n=== ENG ARZON MEVA ===")
# print(f"Meva nomi: {eng_arzon.nomi}")
# print(f"Vazni: {eng_arzon.vazni} kg")
# print(f"Narxi: {eng_arzon.narxi} so'm")
#
#
# class Sportchi:
#     def __init__(self, ismi, yoshi, sport_turi):
#         self.ismi = ismi
#         self.yoshi = yoshi
#         self.sport_turi = sport_turi
#
#
# sportchilar = [
#     Sportchi("Ali", 25, "Futbol"),
#     Sportchi("Vali", 22, "Basketbol"),
#     Sportchi("Hasan", 28, "Tennis"),
#     Sportchi("Husan", 20, "Suzish"),
#     Sportchi("Olim", 24, "Voleybol")
# ]
#
# print("\n=== SPORTCHILAR RO'YXATI ===")
# for s in sportchilar:
#     print(f"{s.ismi} - {s.yoshi} yosh, {s.sport_turi}")
#
# eng_yosh = sportchilar[0]
# for s in sportchilar:
#     if s.yoshi < eng_yosh.yoshi:
#         eng_yosh = s
#
# print("\n=== ENG YOSH SPORTCHI ===")
# print(f"Ismi: {eng_yosh.ismi}")
# print(f"Yoshi: {eng_yosh.yoshi} yosh")
# print(f"Sport turi: {eng_yosh.sport_turi}")
#
# class Xodim:
#     def __init__(self, ismi, lavozimi, maoshi):
#         self.ismi = ismi
#         self.lavozimi = lavozimi
#         self.maoshi = maoshi
#
#
# xodimlar = [
#     Xodim("Ali", "Dasturchi", 5000000),
#     Xodim("Vali", "Dizayner", 4000000),
#     Xodim("Hasan", "Menejer", 7000000),
#     Xodim("Husan", "Tester", 3500000),
#     Xodim("Olim", "DevOps", 6000000)
# ]
#
# print("\n=== XODIMLAR RO'YXATI ===")
# for x in xodimlar:
#     print(f"{x.ismi} - {x.lavozimi}, {x.maoshi} so'm")
#
# eng_katta = xodimlar[0]
# for x in xodimlar:
#     if x.maoshi > eng_katta.maoshi:
#         eng_katta = x
#
# print("\n=== ENG KATTA MAOSHLI XODIM ===")
# print(f"Ismi: {eng_katta.ismi}")
# print(f"Lavozimi: {eng_katta.lavozimi}")
# print(f"Maoshi: {eng_katta.maoshi} so'm")
# class Xodim:
#     def __init__(self, ismi, lavozimi, maoshi):
#         self.ismi = ismi
#         self.lavozimi = lavozimi
#         self.maoshi = maoshi
#
#
# xodimlar = [
#     Xodim("Ali", "Dasturchi", 5000000),
#     Xodim("Vali", "Dizayner", 4000000),
#     Xodim("Hasan", "Menejer", 7000000),
#     Xodim("Husan", "Tester", 3500000),
#     Xodim("Olim", "DevOps", 6000000)
# ]
#
# print("\n=== XODIMLAR RO'YXATI ===")
# for x in xodimlar:
#     print(f"{x.ismi} - {x.lavozimi}, {x.maoshi} so'm")
#
# eng_katta = xodimlar[0]
# for x in xodimlar:
#     if x.maoshi > eng_katta.maoshi:
#         eng_katta = x
#
# print("\n=== ENG KATTA MAOSHLI XODIM ===")
# print(f"Ismi: {eng_katta.ismi}")
# print(f"Lavozimi: {eng_katta.lavozimi}")
# print(f"Maoshi: {eng_katta.maoshi} so'm")
