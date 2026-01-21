# 1-mashq
def tubmi(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
# 2-mashq
def eng_kop(royxat):
    return max(set(royxat), key=royxat.count)
# 3-mashq
def kesishma(a, b):
    return list(set(a) & set(b))
# 4-mashq
def unli_soni(soz):
    unlilar = "aeiouAEIOU"
    return sum(1 for x in soz if x in unlilar)
# 5-mashq
def eng_uzun(gap):
    sozlar = gap.split()
    return max(sozlar, key=len)
