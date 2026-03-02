name = input("Enter a name: ")

def test(name):
   if name == "461":
        return "Error"
   elif not name:
       return "swag"
   
   return "passed"

print(test(name=name))
   
