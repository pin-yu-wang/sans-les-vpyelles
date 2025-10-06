def remove_vowels_it(s):
    v = ['a','e','i','o','u','y']
    if s == '': # cas de base
        return s
    if s[0] in v:
        return remove_vowels_it(s[1:])
    return s[0] + remove_vowels_it(s[1:])

def main():
    pass
    s = "crocodile"
    print(remove_vowels_it(s))

if __name__ == "__main__":
    main()