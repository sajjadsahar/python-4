class product:
    count = 0
    def __init__ (self, name , price):
        self.name = name
        self.price = price
        product.count += 1

    def get_info(self): #instance methode
        print(f"price of {self.name} is Rs {self.price}")   

    @classmethod
    def get_count (cls):
        print(f"total product in store is {cls.count}")      

    @staticmethod
    def calc_discount(price, discount):
        print(f"discount price = {price - ( price * discount / 100) }") 

p1 = product("phone", 10_000)          
p2 = product("laptop", 40_000)          
p3 = product("pin", 10)    

p1.calc_discount(p1.price, 12)

product.get_count()