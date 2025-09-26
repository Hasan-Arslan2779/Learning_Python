
# Dosya modları:
# "r" - Okuma modu (varsayılan)
# "r+" - Okuma ve yazma modu (dosya varsa açılır, yoksa hata verir)
# "w+" - Okuma ve yazma modu (varsa dosyayı siler
# "w" - Yazma modu (varsa dosyayı siler)
# "a+" - Ekleme ve okuma modu (varsa dosyayı silmez, dosya yoksa oluşturur)
# "a" - Ekleme modu (varsa dosyayı silmez)
# "b+" - İkili okuma ve yazma modu (binary read/write)
# "b" - İkili mod (binary)
# "x" - Oluşturma modu (varsa dosya oluşturulamaz)
# with open("day16/journal.txt", "w") as file:
#     file.write("I am learning Python")

# with open("day16/journal.txt", "a") as file:
#     file.write("I am learning Python today again")

# try:
#     with open("day16/journall.txt", "r") as file:
#         content = file.read()
#         print(content)
# except PermissionError:
#     print("You do not have permission to access this file.")


#! Günlük Uygulaması


# * 1.adım :Günlük Dosyası Oluşturma
JOURNAL_FİLE = "day16/journal.txt"

# * 2.Adım :Günlüğe Giriş Ekleme


def add_entry():
    entry = input("Günlük girişinizi yazın: ")
    with open(JOURNAL_FİLE, "a", encoding="utf8()") as file:
        file.write(entry + "\n")
    print("Günlük girişiniz kaydedildi.")


# * 3.Adım :Günlük Girişlerini Görüntüleme
def view_entries():
    try:
        with open(JOURNAL_FİLE, "r", encoding="utf-8") as file:
            content = file.readlines()
            if content:
                print("Günlük Girişleri:")
                for i, entry in enumerate(content, 1):
                    print(f"{i}. {entry.strip()}")
            else:
                print("Günlük boş.Bu günlük yazmaya başlayın")

    except FileNotFoundError:
        print("Günlük dosyası bulunamadı. Lütfen önce bir giriş ekleyin.")


# * Adım 4: Anahtar kelime ile giriş arama

def search_entries():
    keyword = input("Aramak istediğiniz anahtar kelimeyi girin: ").lower()
    try:
        with open(JOURNAL_FİLE, "r") as file:
            content = file.readlines()
            found_entries = False
            for entry in content:
                if keyword in entry.lower():
                    print(entry.strip())
                    found_entries = True
                if not found_entries:
                    print("Anahtar kelime ile eşleşen giriş bulunamadı.")
    except FileNotFoundError:
        print("Günlük dosyası bulunamadı. Lütfen önce bir giriş ekleyin.")

# * adım 6: giriş silme


def delete_entry():
    view_entries()
    entry_number = int(input("Silmek istediğiniz girişin numarasını girin: "))
    try:
        with open(JOURNAL_FİLE, "r") as file:
            content = file.readlines()
            if 0 < entry_number <= len(content):
                del content[entry_number - 1]
                with open(JOURNAL_FİLE, "w") as file:
                    file.writelines(content)
                    print("Günlük girişi silindi.")
            else:
                print("Geçersiz giriş numarası.")
    except FileNotFoundError:
        print("Günlük dosyası bulunamadı. Lütfen önce bir giriş ekleyin.")


# * Adım 5: Ana Menü Oluşturma
def show_menu():
    while True:
        print("\nGünlük Uygulaması")
        print("1. Günlük Girişi Ekle")
        print("2. Günlük Girişlerini Görüntüle")
        print("3. Anahtar Kelime ile Giriş Ara")
        print("4. Günlük Girişi Sil")
        print("5. Çıkış ")

        choice = input("Seçiminizi yapın (1-5): ")

        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            search_entries()
        elif choice == "4":
            delete_entry()
        elif choice == "5":
            print("Günlük uygulamasından çıkılıyor.")
            break

        else:
            print("Geçersiz seçim. Lütfen tekrar deneyin.")


# * 6.Adım: Uygulamayı Başlatma
show_menu()
