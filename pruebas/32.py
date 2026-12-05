def is_integer(text):
    try:
        int(text)
        return True
    except ValueError:
        return False

text = 5

if is_integer(text) and int(text) >= 0:
    print("valido")
else:
    print("invalido")
