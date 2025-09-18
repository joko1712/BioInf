'''
Find the most frequent k-mers with mismatches in a string.

Given: A string Text as well as integers k and d.

Return: All most frequent k-mers with up to d mismatches in Text.
'''
def HammingDistance(p, q):
    count = 0
    for i in range(len(p)):
        if p[i] != q[i]:
            count += 1
    return count


def ApproximatePatternMatching(Text, Pattern, d):
    Positions = ""
    for i in range(len(Text)-Pattern+1):
        if HammingDistance(Text[i:i+Pattern], Pattern) <= d:
            Positions += str(i) + " "

    return Pattern



def PatternCountOccurrences(Text, Size, d):
    count = 0

    dic = {}

    for i in range(len(Text)-Size):
        Pattern = Text[i:i+Size]

        if Pattern not in dic:
            dic[Pattern] = 1
        
        else:
            dic[Pattern] +=1

    dic = dict(sorted(dic.items(), key=lambda item: item[1], reverse=True)) 
    
    for key in dic:
        ApproximatePatternMatching(Text, key, 1)




Text = "ACGTTGCATGTCGCATGATGCATGAGAGCT"
Pattern = 4
d = 1

print(ApproximatePatternMatching(Text, Pattern, d))