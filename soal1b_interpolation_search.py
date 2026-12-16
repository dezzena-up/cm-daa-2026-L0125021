"""
Soal 1b - Perbaikan Interpolation Search
Case Method Desain & Analisis Algoritma (2026)
Nama : Mohammad Ardewa Nanda Prayudia
NIM  : L0125021
"""

def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:
        if A[i] == A[j]:
            return i if A[i] == K else -1
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1
        else:
            j = mid - 1
    return -1


if __name__ == "__main__":
    P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
    Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]

    print("KP = 33 pada P -> indeks (0-based):", interpolation_search(P, 33))
    print("KQ = 12 pada Q -> indeks (0-based):", interpolation_search(Q, 12))
    print("K = 50 pada P (tidak ada) -> indeks (0-based):", interpolation_search(P, 50))
    print("K = 200 pada P (di atas maks) -> indeks (0-based):", interpolation_search(P, 200))
    print("A = [5, 5, 5], K = 5 -> indeks (0-based):", interpolation_search([5, 5, 5], 5))
