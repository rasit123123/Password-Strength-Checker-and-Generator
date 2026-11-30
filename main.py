import os
import secrets
import string
import getpass

# Renk kodları
YESIL = "\033[92m"
KIRMIZI = "\033[91m"
SARI = "\033[93m"
MAVI = "\033[94m"
SIFIRLA = "\033[0m"


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
COMMON_PASSWORDS = os.path.join(
    BASE_DIR, "100k-most-used-passwords-NCSC.txt"
)


def load_most_common_passwords(path):
    passwords = set()

    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                password = line.strip().lower()
                if password:
                    passwords.add(password)

    except FileNotFoundError:
        print(f"{SARI}Uyari: Sifre listesi bulunamadi.{SIFIRLA}")
        print("Yaygin sifre kontrolu yapilamayacak.")

    except OSError:
        print(f"{KIRMIZI}Sifre listesi okunamadi.{SIFIRLA}")
        print("Yaygin sifre kontrolu yapilamayacak.")

    return passwords




most_common_passwords = load_most_common_passwords(COMMON_PASSWORDS)


def generate_password(length=12):
    if length < 12:
        raise ValueError("Sifre en az 12 karakter olmalidir.")

    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]

    pool = string.ascii_letters + string.digits + string.punctuation

    for _ in range(length - 4):
        password.append(secrets.choice(pool))

    secrets.SystemRandom().shuffle(password)

    return "".join(password)



def check_strength(user_password):
    if user_password.lower() in most_common_passwords:
        return 'common_password'

    if len(user_password) >= 12:
        long_enough = True
    else:
        long_enough = False

    has_lowercase_letters = has_uppercase_letters = has_digits = has_special_characters = False
    for i in user_password:
        if i.islower():
            has_lowercase_letters = True
        elif i.isupper():
            has_uppercase_letters = True
        elif i.isdigit():
            has_digits = True
        elif i in string.punctuation:
            has_special_characters = True

    return [has_lowercase_letters, has_uppercase_letters, has_digits, has_special_characters, long_enough]

def calculate_score(checked_strength):
    score = sum(checked_strength) * 20

    if score <= 40:
        level = "Zayif"
    elif score <= 60:
        level = "Orta"
    elif score <= 80:
        level = "Guclu"
    else:
        level = "Cok Guclu"

    return score, level
    
def get_suggestions(checked_strength):
    suggestions = []

    if not checked_strength[0]:
        suggestions.append("Kucuk harf ekleyin.")

    if not checked_strength[1]:
        suggestions.append("Buyuk harf ekleyin.")

    if not checked_strength[2]:
        suggestions.append("Rakam ekleyin.")

    if not checked_strength[3]:
        suggestions.append("Ozel karakter ekleyin.")

    if not checked_strength[4]:
        suggestions.append("Sifrenizi en az 12 karakter yapin.")

    return suggestions

def main():
    while 1:
        print(f'{KIRMIZI}Menuye Hosgeldiniz! Lutfen Isleminizi Seciniz:{SIFIRLA} \n 1-Sifre Kontrolu \n 2-Rasgele Sifre Uret \n 3-Cikis')
        Islem = input()
        if Islem == '1':
            print(f'{KIRMIZI}Sifre Kontrolu Secildi Lutfen Sifreyi Giriniz{SIFIRLA}: ')
            user_password = getpass.getpass("Sifre: ")
            checked_strength = check_strength(user_password)
            if checked_strength == 'common_password':
                print(f'{SARI}Bu sifre en cok kullanilanlar listesinde.{SIFIRLA}')
                continue

            has_lowercase_letters, has_uppercase_letters, has_digits, has_special_characters, long_enough = checked_strength

            print(f"\nKüçük Harf:        {'✅' if has_lowercase_letters else '❌'}")
            print(f"Büyük Harf:        {'✅' if has_uppercase_letters else '❌'}")
            print(f"Rakam:             {'✅' if has_digits else '❌'}")
            print(f"Özel Karakter:     {'✅' if has_special_characters else '❌'}")
            print(f"Yeterince uzun mu?:{'✅' if long_enough else '❌'}\n")
            score, level = calculate_score(checked_strength)
            print(f"Sifre Puani: {score}/100")
            print(f"Sifre Seviyesi: {level}\n")
            suggestions = get_suggestions(checked_strength)

            if suggestions:
                print(f"{SARI}Sifre Iyilestirme Onerileri:{SIFIRLA}")

                for suggestion in suggestions:
                    print(f"- {suggestion}")
            else:
                print(f"{YESIL}Sifreniz tum kriterleri karsiliyor.{SIFIRLA}")

            print()


        elif Islem == '2':
            try:
                password_length = int(input(
                    'Sifrenin Uzunlugu Kac Olsun?: '
                ))

                if not 12 <= password_length <= 128:
                    raise ValueError

                generated_password = generate_password(password_length)

                print(f'Rasgele Sifreniz: {MAVI}{generated_password}{SIFIRLA}')

            except ValueError:
                print(f'{SARI}Lutfen 12 ile 128 arasinda bir tam sayi giriniz!{SIFIRLA}')

        elif Islem == '3':
            print('Cikis Yapiliyor...')
            break

        else:
            print("Gecersiz secim!")


if __name__ == "__main__":
    main()
