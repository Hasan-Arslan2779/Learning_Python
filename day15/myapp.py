# Pythonda Dosya Okuma İşlmei
# with open("day15/sample.txt", "r") as file:
#     content = file.read()
#     print(content)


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
# "x+" - Oluşturma ve okuma modu (varsa dosya oluşturulamaz)
# Dosyanın içeriğini satır satır okumak için
# with open("day15/sample.txt", "r") as file:
#     for line in file:
#         print(line.strip())  # strip() ile satır sonu karakterlerini kaldırıyoruz

# try:
#     with open("day15/samples.txt", "r") as file:
#         content = file.read()
#         print(content)
# except FileNotFoundError:
#     print("Dosya bulunamadı. Lütfen dosya yolunu kontrol edin.")

# ? Tarif Görüntüleme Uygulaması
# 1. Adım Tarfileri Dosyadan yükleme
def load_recipes(file_path):
    try:
        with open(file_path, "r", encoding="utf8()") as file:
            content = file.read()
            recipes = content.split("\n\n")
        recipes_dict = {}
        for recipe in recipes:
            lines = recipe.split("\n")
            if len(lines) >= 3:
                name = lines[0].strip()
                ingredients = lines[1].replace("Ingredients:", "").strip()
                instructions = lines[2].replace("Instructions:", "").strip()
                recipes_dict[name] = {
                    "ingredients": ingredients,
                    "instructions": instructions
                }
        return recipes_dict
    except FileNotFoundError:
        print("Tarif dosyası bulunamadı.")
        return {}


# 2. Adım Tarifleri Listeleme


def show_menu():
    print("\n--- Tarif  Görüntülüme Menüsü ---")
    print("1. Tarifi Görüntüle")
    print("2.Tüm Tarifleri Listele")
    print("3.çıkış")

# 3. Adım Tarif Detaylarını Görüntüleme


def view_recipe(recipes):
    name = input("Görüntülemek istediğiniz tarifin adını girin: ").strip()
    if name in recipes:
        print(f"\n--- Recipe {name} Details ---")
        print(f"Ingredients: {recipes[name]['ingredients']}")
        print(f"Instructions: {recipes[name]['instructions']}")
    else:
        print("Tarif bulunamadı.")


# 4. Ana Programa
recipe_file = "day15/recepies.txt"
recipes = load_recipes(recipe_file)

while True:
    show_menu()
    choice = input("Seçiminizi yapın (1-3): ").strip()
    if choice == "1":
        view_recipe(recipes)
    elif choice == "2":
        print("\n--- Tüm Tarifler ---")
        for recipe_name in recipes:
            print(recipe_name)
    elif choice == "3":
        print("Uygulamadan çıkılıyor...")
        break
    else:
        print("Geçersiz seçim. Lütfen tekrar deneyin.")
