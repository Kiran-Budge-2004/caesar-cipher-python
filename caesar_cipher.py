alphabet=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


def encrypt(text,shift):
    letter2=""
    for letter in text:
        shifted=(alphabet.index(letter)+shift)%26
        letter1=alphabet[shifted]
        letter2 += letter1
    print("our encrypted string is:","".join(letter2))


def decrypt(text,shift):
    letter2=""
    for letter in text:
        shifted=(alphabet.index(letter)-shift)
        shifted %= len(alphabet)
        letter2 += alphabet[shifted]
    print("our decrypted string is:","".join(letter2))

text=input("Enter text you want:").lower()
shift=int(input("Enter shift number:"))
encrypt(text,shift)
decrypt(text,shift)
