NAMA    =Ari Dwi Syahputra

NIM     250403010052

analisis 1

Pola simetri (undirected): Matriks simetris terhadap diagonal utama, yaitu matrix[i][j] == matrix[j][i]. Ini karena add_edge(u, v) mengisi dua sel sekaligus, matrix[u][v] dan matrix[v][u], sebab sisi tak berarah berlaku dua arah.
Jika directed=True: Pola simetri hilang karena add_edge(u, v) hanya mengisi matrix[u][v]. Sisi hanya berlaku satu arah, dari simpul asal (baris) ke simpul tujuan (kolom).


### Tugas 1
![Hasil Tugas 1](png/TUGAS_1.png)

analisis 2

visited.add(neighbor) harus dijalankan saat enqueue, bukan saat dequeue, karena sebuah simpul bisa ditemukan oleh beberapa tetangga sebelum sempat dikeluarkan dari antrean. Kalau penandaan baru dilakukan saat dequeue, simpul tersebut masih dianggap belum dikunjungi sehingga dimasukkan ke antrean berkali-kali.

Contohnya Kediri, yang terhubung ke Blitar dan Mojokerto. Tanpa penandaan saat enqueue, Kediri akan masuk antrean dua kali dan diproses ganda. Pada graf yang bersiklus, hal ini membuat pemrosesan berulang dan bisa menyebabkan infinite loop. Dengan menandai saat enqueue,setiap simpul masuk antrean tepat satu kali.

### Tugas 2
![Hasil Tugas 2](png/TUGAS_2.png)