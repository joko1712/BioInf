'''
Generate the frequency array of a DNA string.

Given: A DNA string Text and an integer k.

Return: The frequency array of k-mers in Text.
'''

def ComputingFrequency(Text, k):
    frequncy = [0] * (4 ** k)
    for i in range(len(Text) - k + 1):
        pattern = Text[i:i+k]
        index = PatternToNumber(pattern)
        frequncy[index] += 1
    return frequncy

def PatternToNumber(Pattern):
    if Pattern == "":
        return 0
    symbol = Pattern[-1]
    prefix = Pattern[:-1]
    return 4 * PatternToNumber(prefix) + SymbolToNumber(symbol)

def SymbolToNumber(symbol):
    if symbol == "A":
        return 0
    elif symbol == "C":
        return 1
    elif symbol == "G":
        return 2
    elif symbol == "T":
        return 3

Text = "AGTAGACAACGAATAGACGGCGTAGCGCTATGTGTTTATTAACTAATTGGGTCCCCCATGTATCCGTCTGGACACTACGCACTTGCTGTGTTACATGCTACGCCACCCTTCCGACTTAAGCGTCGTACCATTTCTTTATATATCGAAGTGCTACGCGTACAGTAGCTTTCGCTAGGGAATAAGCGCTTCCCCTAGGACAGTAACTAACACAACACATTATAGGGGGTGGCCAGAGTCCTGCCCTCTCCGCCCTTTCTTCGGTAGATCGCATCGGTACCGGGCGCTGCCTAATCCTCATGGAAAACCGGCGAGTGGAACCTGGTGAAAGTTTCCACGGGGCTGAATAGTAAGAGTACACCTGAGTTTAGCATGCCCGCCGTTAAAATAGGGGGGTCCTGCCCGGTCGGGTAAGACTCACACATGGAGGGTAACCTCGCCGGCTTCGGTTTTCAAGTAGGTATAAGGTTGTCACGTAGCCCATTTGTGTCTTGGCTGACTAGTGCAAACACATATAACGTAATACGCCAGATGCCAATTATGTATAACCTACCTCCCACAAATCACATATTTCTACACCAGCGTAGTGACTCTCTTGCAACGCCCTCGTCGTACTCCTGTAAGGTTTGTTAGGTCAGTTCGATAAACGCTAATACGAAATAAGGGTCTCAATCCGAGGTTCCTCACTGGCACCCCCTC"

k = 6

print(' '.join(map(str, ComputingFrequency(Text, k))))