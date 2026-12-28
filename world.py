from functools import reduce

DIGITS = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}

def str2float(s):
    def to_num(chars):
        return reduce(lambda x, y: x * 10 + y, map(lambda c: DIGITS[c], chars))

    int_part, frac_part = s.split('.')
    return to_num(int_part) + to_num(frac_part) / (10 ** len(frac_part))

# 测试
print('str2float(\'123.456\') =', str2float('123.456'))
if abs(str2float('123.456') - 123.456) < 0.00001:
    print('测试成功!')
else:
    print('测试失败!')