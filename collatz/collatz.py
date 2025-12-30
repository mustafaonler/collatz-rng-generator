"""
Proje: Collatz Sanrısı ile Rastgele Sayı Üreteci
Yazar: Mustafa Önler ve Ekibi
Dil: Python 3
Açıklama: 
    Bu program, Collatz Sanrısı (3n+1) algoritmasını bir entropi kaynağı 
    olarak kullanarak sözde rastgele sayılar (Pseudo-Random Numbers) üretir.
    Üretilen sayılar 0-255 arasına (1 byte) indirgenir.
"""

def collatz_random_generator(seed, count):
    """
    seed: Başlangıç sayısı (Tohum)
    count: Üretilecek sayı adedi
    """
    generated_numbers = []
    current_val = seed
    
    # İstenilen sayı adedine ulaşana kadar döngü
    while len(generated_numbers) < count:
        
        # --- Collatz Algoritması ---
        if current_val % 2 == 0:
            current_val = current_val // 2
        else:
            current_val = (3 * current_val) + 1
            
        # --- Rastgelelik Üretimi ---
        # Sayıyı 0-255 arasına sıkıştır (Byte değeri)
        # Bu işlem sayının son bitlerine odaklanarak rastgelelik sağlar.
        random_byte = current_val % 256
        generated_numbers.append(random_byte)
        
        # --- Döngü Kırıcı (Trap Handler) ---
        # Collatz dizisi 1'e ulaştığında 4-2-1 döngüsüne girer.
        # Bu sonsuz döngüden kaçmak ve yeni sayılar üretmek için:
        if current_val == 1:
            # Tohum değerini ve mevcut liste uzunluğunu kullanarak yeni bir sıçrama yap
            current_val = seed + len(generated_numbers) + 137 # 137 asal bir sayı, karmaşa katsayısı olsun

    return generated_numbers

def main():
    print("-" * 40)
    print("Collatz Sanrısı - Rastgele Sayı Üreteci")
    print("-" * 40)
    
    try:
        # Kullanıcıdan veri alma
        seed_input = int(input("Başlangıç (Seed) sayısını girin: "))
        count_input = int(input("Kaç adet sayı üretilsin?: "))
        
        if seed_input <= 0 or count_input <= 0:
            print("Hata: Lütfen pozitif tam sayılar girin.")
            return

        # Fonksiyonu çağırma
        keys = collatz_random_generator(seed_input, count_input)
        
        print("\n--- Sonuçlar (Anahtar Dizisi) ---")
        print(keys)
        
        print("\n--- Hexadecimal (16'lık) Format ---")
        # Anahtar üreteci olduğu için hex formatı havalı durur
        hex_output = [hex(x) for x in keys] 
        print(hex_output)
        
        print("\nİşlem başarıyla tamamlandı.")
        
    except ValueError:
        print("Hata: Lütfen geçerli bir sayı giriniz!")

if __name__ == "__main__":
    main()