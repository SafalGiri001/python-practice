x= "Global Varaible"

def my_function():
    x= "Private Function"
    print("This is the inside" +x)

my_function()
print("This is the outside call" +x)

x=5
y="John"
print(type(x))
print("The age of ", y , " is ", x)
