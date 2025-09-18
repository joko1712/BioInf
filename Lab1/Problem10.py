def HammingDistance(p, q):
    return sum(pc != qc for pc, qc in zip(p, q))

def Neighbors(Pattern, d):
    if d == 0:
        return {Pattern}
    if len(Pattern) == 0:
        return {""}
    nucleotides = 'ACGT'
    neighborhood = set()
    suffix_neighbors = Neighbors(Pattern[1:], d)
    for text in suffix_neighbors:
        if HammingDistance(Pattern[1:], text) < d:
            for n in nucleotides:
                neighborhood.add(n + text)
        else:
            neighborhood.add(Pattern[0] + text)
    return neighborhood

def FrequentWordsWithMismatches(Text, k, d):
    freq_map = {}
    n = len(Text)
    for i in range(n - k + 1):
        pattern = Text[i:i+k]
        for neighbor in Neighbors(pattern, d):
            if neighbor in freq_map:
                freq_map[neighbor] += 1
            else:
                freq_map[neighbor] = 1
    max_count = max(freq_map.values())
    return [pattern for pattern, count in freq_map.items() if count == max_count]

Text = "AGGTCCCCAGGTCCCCGCCAGAGTTGGGCCCTTCACCAGAGGTCCCCTTGGGCCCTTGGGCCCGCCAGAGTTCACCAGGCCAGAGTTCACCAGGGTCTGTCGTTGGGCCCGGTCTGTCGGGTCTGTCGAGGTCCCCTTCACCAGAGGTCCCCTTGGGCCCTTCACCAGAGGTCCCCAGGTCCCCGCCAGAGGGTCTGTCGTTGGGCCCGGTCTGTCGGGTCTGTCGGCCAGAGGGTCTGTCGGGTCTGTCGTTCACCAGGGTCTGTCGGGTCTGTCGAGGTCCCCGGTCTGTCGGCCAGAGTTCACCAGGGTCTGTCGAGGTCCCCGCCAGAGAGGTCCCCGGTCTGTCGGGTCTGTCGGCCAGAGGGTCTGTCGAGGTCCCCTTCACCAGAGGTCCCCAGGTCCCCTTGGGCCCAGGTCCCCAGGTCCCCGCCAGAGGCCAGAGAGGTCCCCTTCACCAGTTGGGCCCGGTCTGTCGTTCACCAGTTGGGCCCAGGTCCCCTTGGGCCCTTGGGCCCGGTCTGTCGAGGTCCCCGGTCTGTCGAGGTCCCCGCCAGAGTTCACCAGGCCAGAGAGGTCCCCGGTCTGTCGGCCAGAGTTGGGCCCTTCACCAGGGTCTGTCGTTCACCAGGGTCTGTCGGCCAGAGGGTCTGTCGAGGTCCCCAGGTCCCCTTGGGCCCTTCACCAGTTGGGCCCTTGGGCCCGGTCTGTCGGCCAGAGTTGGGCCCTTCACCAGAGGTCCCCGGTCTGTCGGGTCTGTCGTTCACCAGAGGTCCCCAGGTCCCCGGTCTGTCGAGGTCCCCTTGGGCCCAGGTCCCCTTGGGCCCTTCACCAGTTGGGCCCTTCACCAGGCCAGAGTTGGGCCCGCCAGAGGGTCTGTCGTTGGGCCC"
k = 5
d = 2
result = FrequentWordsWithMismatches(Text, k, d)
print(' '.join(result))
