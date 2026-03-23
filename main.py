class India():
    def capital(self):
        print("New Delhi")
    def language(self):
        print("Hindi is widely spoken")
    def type(self):
        print("India is a developing country")
        
class USA():
    def capital(self):
        print("Washington D.C.")
    def language(self):
        print("English is widely spoken")
    def type(self):
        print("USA is a developed country")
        
obj_ind=India()
obj_usa=USA()

for country in (obj_ind,obj_usa):
    country.capital()
    country.language()
    country.type()