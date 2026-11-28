import random
import secrets

def is_prime(n, k=40):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        if n == p:
            return True
        if n % p == 0:
            return False

    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    for _ in range(k):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue

        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False

    return True

def generatePrime(bits, secret, n=1):
    if bits < 2 or secret < 0 or n < 1:
        raise ValueError("参数无效")

    if bits <= max(secret, n).bit_length():
        raise ValueError("素数大小过小")

    while True:
        num = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(num):
            return num

def generateCoefficients(S,l,p):
    Coefficients = [secrets.randbelow(p - 1) + 1 for _ in range(l)]
    print("系数 (由高到低): ",Coefficients)
    Coefficients.append(S)
    return Coefficients

def calc(Coefficients, x, p):
    res = 0
    for c in Coefficients:
        res = (res * x + c) % p
    return res

def shamir(n,k,S,p):
    if n < k :
        raise ValueError("N小于K")
    pos=[]
    Coefficients=generateCoefficients(S,k-1,p)
    for i in range(1,n+1):
        pos.append(
            (i,
                calc(
                    Coefficients,i,p
                )
            )
        )    
    return pos
    
def reconstruct(shares, p):
    secret = 0
    for j, (xj, yj) in enumerate(shares):
        numerator = 1
        denominator = 1
        for m, (xm, _) in enumerate(shares):
            if j == m:
                continue
            numerator = (numerator * (-xm)) % p
            denominator = (denominator * (xj - xm)) % p
            
        secret = (secret + yj * numerator * pow(denominator, -1, p)) % p
    return secret


def main():
    N=51
    K=32
    Sc=1561111
    P=generatePrime(32,Sc,N)
    shares=shamir(N,K,Sc,P)
    shares_k= random.sample(shares, K)
    res=reconstruct(shares_k,P)
    print("还原出的秘密:",res)


if __name__ == '__main__':
    main()