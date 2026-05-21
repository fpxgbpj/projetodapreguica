import math
import sys

def isPrime(num):
    for i in range(2, num//2):
        if num % i ==0:
            return False
    return True


if __name__ == '__main__':
    num = sys.argv[1]
    print(isPrime(int(num)))
