"""
Soal 4 - Paradigma Pembanding: Program Dinamis (DP per Elemen)
Penyusunan Tim Karakter Optimal pada Game Genshin Impact
Case Method Desain & Analisis Algoritma (2026)
Nama : Mohammad Ardewa Nanda Prayudia
NIM  : L0125021
"""

from itertools import combinations


def dp_per_elemen(chars, k=4, M=2, beta=0.10):
    by_elem = {}
    for name, elem, star5, ikt in chars:
        by_elem.setdefault(elem, []).append((name, star5, ikt))

    dp = {(0, 0): (0.0, [])}
    for elem, group in by_elem.items():
        opts = []
        for c in range(0, min(k, len(group)) + 1):
            for comb in combinations(group, c):
                m_add = sum(x[1] for x in comb)
                if m_add <= M:
                    ikt_sum = sum(x[2] for x in comb)
                    bonus = beta if (elem != "None" and c >= 2) else 0.0
                    opts.append((c, m_add, ikt_sum + bonus, [x[0] for x in comb]))

        next_dp = {}
        for (t, m), (sc, tm) in dp.items():
            for c, m_add, val_add, names in opts:
                if t + c <= k and m + m_add <= M:
                    key = (t + c, m + m_add)
                    nsc = sc + val_add
                    if key not in next_dp or nsc > next_dp[key][0]:
                        next_dp[key] = (nsc, tm + names)
        dp = next_dp

    best_key = max((key for key in dp if key[0] == k), key=lambda x: dp[x][0])
    return dp[best_key]


if __name__ == "__main__":
    chars_6 = [
        ("Skirk",   "Cryo",    1, 0.793932),
        ("Mavuika", "Pyro",    1, 0.791439),
        ("Varesa",  "Electro", 1, 0.787299),
        ("Gaming",  "Pyro",    0, 0.592471),
        ("Alyosha", "Electro", 0, 0.544810),
        ("Xinyan",  "Pyro",    0, 0.533469),
    ]

    skor, tim = dp_per_elemen(chars_6)
    print(f"Skor Optimal (n=6): {skor:.6f}")
    print(f"Tim Terpilih        : {tim}")
