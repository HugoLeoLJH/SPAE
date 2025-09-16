def compare_strings(s1, s2):
    # Take the shortest length to avoid out-of-range errors
    length = min(len(s1), len(s2))
    diff_count = 0

    for i in range(length):
        if s1[i] != s2[i]:
            diff_count += 1

    # If the two strings have different lengths, count the extra characters as differences
    diff_count += abs(len(s1) - len(s2))

    total_length = len(s1)
    percentage = (1-(diff_count / total_length)) * 100 if total_length > 0 else 0

    return percentage

# Input
sendSequence = "1010100000"
receiveSequence = "0110110101"

accuracy = compare_strings(sendSequence, receiveSequence)
print(f"Difference percentage: {accuracy:.2f}%")

