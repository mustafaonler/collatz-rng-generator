# 🎲 Collatz Random Number Generator (RNG)

> "Matematik henüz bu tür problemler için hazır değil." - Paul Erdős

Bu proje, matematik dünyasının en ünlü çözülememiş problemlerinden biri olan **Collatz Sanrısı'nı (3n+1 Problemi)** kullanarak rastgele sayılar üreten bir algoritma tasarımıdır.

## 🎯 Projenin Amacı ve Nedeni
Standart rastgele sayı üreteçlerinden farklı olarak, matematiksel bir kaos teoremini **siber güvenlik ve şifreleme** mantığıyla birleştirerek benzersiz "anahtar dizileri" (key generation) oluşturmaktır. Algoritma, Collatz yörüngesindeki belirsizliği bir entropi kaynağına dönüştürür.

## 🚀 Teknik Özellikler
* **Dinamik Tohum (Seed):** Kullanıcı girişine göre değişen başlangıç değerleri.
* **Entropi Çıkarımı:** Sayıların 3n+1 yörüngesindeki hareketinden `Mod 256` (1 Byte) veriler üretir.
* **Trap Handler (Döngü Kırıcı):** Algoritma meşhur 4-2-1 döngüsüne girdiğinde, sistem bunu algılar ve tohumu değiştirerek yeni sayılar üretmeye devam eder.

## 👥 Proje Ekibi
* **Mustafa Önler** - (Algoritma & Geliştirme)
  

## 🛠️ Nasıl Çalıştırılır?
Dosyalar `collatz` klasörü içerisindedir. Terminal veya komut satırını açıp şu komutları girin:

```bash
cd collatz
python main.py
