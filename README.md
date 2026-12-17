NAMA    =Ari Dwi Syahputra
NIM     250403010052

analisis 1

Pola simetri (undirected): Matriks simetris terhadap diagonal utama, yaitu matrix[i][j] == matrix[j][i]. Ini karena add_edge(u, v) mengisi dua sel sekaligus, matrix[u][v] dan matrix[v][u], sebab sisi tak berarah berlaku dua arah.
Jika directed=True: Pola simetri hilang karena add_edge(u, v) hanya mengisi matrix[u][v]. Sisi hanya berlaku satu arah, dari simpul asal (baris) ke simpul tujuan (kolom).


### Tugas 1
![Hasil Tugas 1](png/TUGAS_1.png)