# Proje: Music Playlist Analysis System
# Bu program, liste içindeki sözlüklerde tutulan şarkı verilerini analiz eder.

def get_total_duration(songs):
    """Tüm şarkıların toplam süresini hesaplar."""
    toplam_sure = 0
    for song in songs:
        toplam_sure += song["sure"]
    return toplam_sure

def get_most_played_song(songs):
    """En çok dinlenen şarkıyı bulur."""
    en_cok_dinlenen = songs[0] # İlk şarkıyı varsayılan olarak en çok dinlenen kabul ediyoruz
    for song in songs:
        if song["dinlenme_sayisi"] > en_cok_dinlenen["dinlenme_sayisi"]:
            en_cok_dinlenen = song # Eğer mevcut şarkı daha fazla dinlenmişse onu değişkene ata
    return en_cok_dinlenen

def get_average_duration(songs):
    """Ortalama şarkı süresini hesaplar."""
    # Hiç şarkı yoksa 0 döndür (Sıfıra bölünme hatasını önlemek için)
    if len(songs) == 0:
        return 0
    toplam = get_total_duration(songs)
    ortalama = toplam / len(songs)
    return ortalama

def print_playlist(songs):
    """Playlisti düzenli şekilde ekrana yazdırır."""
    print("\n=== MÜZİK LİSTESİ ===")
    for song in songs:
        print(f"Şarkı: {song['sarki_adi']} | Sanatçı: {song['sanatci_adi']} | Süre: {song['sure']} sn | Dinlenme: {song['dinlenme_sayisi']}")
    print("=====================\n")

# --- BONUS METOTLAR ---

def get_longest_song(songs):
    """En uzun şarkıyı bulur."""
    en_uzun = songs[0]
    for song in songs:
        if song["sure"] > en_uzun["sure"]:
            en_uzun = song
    return en_uzun

def filter_by_artist(songs, artist_name):
    """Belirli bir sanatçıya ait şarkıları filtreler."""
    filtered_songs = []
    for song in songs:
        if song["sanatci_adi"].lower() == artist_name.lower():
            filtered_songs.append(song)
    return filtered_songs

def sort_by_plays(songs):
    """Şarkıları dinlenme sayısına göre çoktan aza sıralar."""
    # sorted fonksiyonu, belirli bir anahtara (dinlenme_sayisi) göre listeyi sıralar
    return sorted(songs, key=lambda x: x["dinlenme_sayisi"], reverse=True)

def main():
    """En az 5 şarkı oluşturur ve tüm metotları çalıştırır."""
    
    # Veriler liste içinde sözlük olarak tutulmaktadır
    playlist = [
        {"sarki_adi": "Bir Derdim Var", "sanatci_adi": "Mor ve Ötesi", "sure": 285, "dinlenme_sayisi": 1500000},
        {"sarki_adi": "Seni Kendime Sakladım", "sanatci_adi": "Duman", "sure": 240, "dinlenme_sayisi": 2000000},
        {"sarki_adi": "Dursun Zaman", "sanatci_adi": "Manga", "sure": 270, "dinlenme_sayisi": 1200000},
        {"sarki_adi": "Sil Baştan", "sanatci_adi": "Şebnem Ferah", "sure": 310, "dinlenme_sayisi": 1800000},
        {"sarki_adi": "Cambaz", "sanatci_adi": "Mor ve Ötesi", "sure": 265, "dinlenme_sayisi": 1700000}
    ]

    # Metotların test edilmesi ve sonuçların yazdırılması
    print_playlist(playlist)

    toplam_sure = get_total_duration(playlist)
    print(f"Toplam Süre: {toplam_sure} saniye")

    ortalama_sure = get_average_duration(playlist)
    print(f"Ortalama Süre: {ortalama_sure:.2f} saniye")

    en_cok_dinlenen = get_most_played_song(playlist)
    print(f"En Çok Dinlenen Şarkı: {en_cok_dinlenen['sarki_adi']} ({en_cok_dinlenen['dinlenme_sayisi']} dinlenme)")

    # Bonus metotların test edilmesi
    print("\n--- BONUS BÖLÜMÜ ---")
    
    en_uzun_sarki = get_longest_song(playlist)
    print(f"En Uzun Şarkı: {en_uzun_sarki['sarki_adi']} ({en_uzun_sarki['sure']} saniye)")

    mor_ve_otesi_sarkilar = filter_by_artist(playlist, "Mor ve Ötesi")
    print("\n'Mor ve Ötesi' Şarkıları:")
    for s in mor_ve_otesi_sarkilar:
         print(f"- {s['sarki_adi']}")

    print("\nDinlenme Sayısına Göre Sıralı Liste (Çoktan Aza):")
    sirali_liste = sort_by_plays(playlist)
    for s in sirali_liste:
        print(f"{s['sarki_adi']} - {s['dinlenme_sayisi']} dinlenme")

# Kod doğrudan çalıştırıldığında main() metodunu tetikler
if __name__ == "__main__":
    main()