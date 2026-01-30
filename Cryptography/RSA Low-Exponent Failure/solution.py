from Crypto.Util.number import long_to_bytes

# --- Challenge Data ---
e = 3
c = 10635758322371436488352315594022121916216331194170295686141542046847814067235837136918633638926445352803529055933429239746661548794952568704332738358810396153514941289257316445764505842317330456111325953477546058296859352094360993956594034120055429615215555201757486744297492001125

# --- The Attack ---
# Since m^3 < N, we just need the integer cube root of c.

def integer_root(n, root):
    """
    Finds the integer component of the n-th root of a number.
    Using binary search for precision with massive integers.
    """
    low = 0
    high = n
    while low < high:
        mid = (low + high + 1) // 2
        if mid ** root <= n:
            low = mid
        else:
            high = mid - 1
    return low

# 1. Calculate m
m_int = integer_root(c, e)

# 2. Convert integer to text
try:
    flag = long_to_bytes(m_int).decode('utf-8')
    print(f"[+] Flag Found: {flag}")
except Exception as err:
    print(f"[-] Error decoding flag: {err}")