def char_unique(s):
    arr = []

    # [char for char in texto if not char.isspace()]
    # Ambos são equivalentes mas a list compression é muito menos explicita, por isso
    # optei pelo for tradicional do python

    for char in s:
        if not char.isspace():
            arr.append(char)

    return arr

result = char_unique("Sítio do pica-pau amarelo \n 2023")
print(result)