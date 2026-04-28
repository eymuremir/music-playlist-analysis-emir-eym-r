# Music Playlist Analysis System

## Proje Amacı
Bu proje, Python kullanarak liste ve sözlük (dictionary) veri yapılarıyla oluşturulmuş bir müzik listesi üzerinde analizler yapmayı sağlayan bir sistemdir. Öğrencilerin metot oluşturma, döngülerle veri işleme ve temel veri yapılarını anlama yeteneklerini geliştirmek amacıyla hazırlanmıştır.

## Metot Açıklamaları
Projede listeyi yönetmek ve analiz etmek için aşağıdaki metotlar kullanılmıştır:

* **get_total_duration(songs):** Parametre olarak verilen şarkı listesini döngüye sokarak, tüm şarkıların sürelerinin toplamını saniye cinsinden hesaplar.
* **get_most_played_song(songs):** Listeyi dolaşarak dinlenme sayısı (dinlenme_sayisi) en büyük olan sözlüğü (şarkıyı) bulur ve döndürür.
* **get_average_duration(songs):** Toplam şarkı süresini bulmak için `get_total_duration` metodunu çağırır ve bu sayıyı listedeki şarkı sayısına bölerek ortalamayı hesaplar.
* **print_playlist(songs):** Liste içindeki tüm şarkıları düzgün ve okunabilir bir string formatında ekrana yazdırır.
* **get_longest_song(songs) (BONUS):** Süresi saniye cinsinden en yüksek olan şarkıyı bulur.
* **filter_by_artist(songs, artist_name) (BONUS):** Verilen sanatçı ismine sahip tüm şarkıları yeni bir listeye ekleyerek döndürür.
* **sort_by_plays(songs) (BONUS):** Şarkı listesini dinlenme sayısına göre büyükten küçüğe doğru sıralar.
* **main():** En az 5 şarkılık veri listesini oluşturur ve tanımlanan tüm fonksiyonların birer örneğini çalıştırarak konsola çıktı verir.

## Çalıştırma Bilgisi
Projeyi çalıştırmak için sisteminizde Python'un kurulu olması gerekmektedir. Projeyi terminal (veya komut istemcisi) üzerinden şu kodla çalıştırabilirsiniz:

python main.py