def calc_accuracy(seq1: str, seq2: str) -> float:
    len1, len2 = len(seq1), len(seq2)

    if len1 > len2:
        # 比较前 len2 位
        errors = sum(c1 != c2 for c1, c2 in zip(seq1[:len2], seq2))
        # 多出来的位数算误码
        errors += (len1 - len2)
    else:
        # s1 比 s2 短或相等，只比较 s2 的前 len1 位
        errors = sum(c1 != c2 for c1, c2 in zip(seq1, seq2[:len1]))

        accuracy = (1 - errors / len1) * 100 if len1 > 0 else 0.0
    return accuracy

s1 = "1101011111"   
s2 = "1101111111"   
Accuracy = calc_accuracy(s1, s2)
print(f"Accuracy: {Accuracy:.3f}%")

