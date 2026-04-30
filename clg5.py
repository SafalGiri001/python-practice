name = "nexus"
print(name.endswith("s"))
print(name.startswith("n"))



name = "ram is a boy"
print(name.rfind("r"))
index_number= name.rfind("r")
print(index_number-len(name))
print(name.rfind("r"))
print(name.index("r"))
print(name.rindex("r"))



name = "1234"
print(name.isdecimal())
print(name.isalnum())
print(name.isalpha())
print(name.isdigit())
print(name.isnumeric())
print(name.isspace())
print(name.isprintable())