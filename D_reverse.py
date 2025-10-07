def kthim_teksti(s: str) -> str:
    if len(s) <= 1:
        return s
    else:
        return s[-1] + kthim_teksti(s[:-1])

if __name__ == "__main__":
    s = input("Teksti: ")
    print(kthim_teksti(s))
