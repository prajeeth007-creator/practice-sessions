def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def get_primes(limit):
    """Return all prime numbers up to limit."""
    return [n for n in range(2, limit + 1) if is_prime(n)]

if __name__ == "__main__":
    # Example usage
    num = int(input("Enter a number to check: "))
    if is_prime(num):
        print(f"{num} is prime!")
    else:
        print(f"{num} is not prime.")
    
    limit = int(input("Enter limit to find all primes: "))
    primes = get_primes(limit)
    print(f"Primes up to {limit}: {primes}")