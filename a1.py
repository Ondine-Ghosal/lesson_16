def rnum(num):
    if num > 0:
        last = num % 10

        if num // 10 > 0:
            current_num = rnum((int)(num // 10))
            return last * pow(10, len(str(current_num))) + current_num
        return num
    
n = int(input('Enter your number : '))
print('Reversed number: ', rnum(n))