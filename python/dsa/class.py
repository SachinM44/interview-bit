# normal class inthe oythin


class User:
    pass  # the emply one


u = User()
u.name = "ahah"
print(u.name)
print(u.__dict__)  # so everythign is dcit here in the pythin c
print(
    u.__dict__
)  # so everythign is dcit here in the pythin classes :  undet the hood {'name': 'ahah'}

print(type(u))


class Guy:
    def __init__(self, name, age):
        self.name = (name,)
        self.age = age


r = Guy("larry", 23)

print(r.__dict__)


# so u simply write the class lik etis in the ppything


class Man:
    def __init__(self, age, male):
        self, age = age
        self.male = male
        return "hi"

    # if has to retrun something ig


# some try catch block


# we have try except else finally
try:
    data = json.load(raw)
except:
    json.JSONDecodeError
else:
    save(data)
finally:
    print("done")
