from collections import Counter

cipher = "xultpaajcxitltlxaarpjhtiwtgxktghidhipxciwtvgtpilpitghlxiwiwtxgqadds."

def caesar_decrypt(text, shift):
    result = ""
    for ch in text:
        if 'a' <= ch <= 'z':
            result += chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
        else:
            result += ch
    return result

best_shift = 0
best_score = -1
best_text = ""

for shift in range(26):
    plain = caesar_decrypt(cipher, shift)
    letters = [c for c in plain if 'a' <= c <= 'z']
    if not letters:
        continue
    freq = Counter(letters)
    score = freq.get('e', 0) + 0.8 * freq.get('t', 0)

    if score > best_score:
        best_score = score
        best_shift = shift
        best_text = plain

print("best shift:", best_shift)
print("plaintext:", best_text)