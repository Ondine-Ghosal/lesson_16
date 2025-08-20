n = int(input('Enter your num: '))

def CIP(n):
    if n <= 0:
        return False
    if n == 1:
        return True
    if n % 4 == 0:
        return CIP(n/4)
    return False

if CIP(n):
    print('Power of 4')
else:
    print('Not Power of 4')