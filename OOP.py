#           object oriented programming
#     class and objects           class is a blue print
# class student:
#     subject = "python"
#     collage = "Riphah"
#     semester = "5th"

# stu1 = student()
# stu2 = student()  

# print(stu1.collage,stu1.subject,stu1.semester)
# print(stu2.collage,stu2.subject,stu2.semester)

#                                         constrouctor in python

# class student:
#     def __init__ (self):
#      print("constrouctor was called")

# stu1 = student()
# print(stu1)     

# class student :
#     def __init__(self, name, cgpa):
#         self.name = name   #instance attribute
#         self.cgpa = cgpa

#     def get_cgpa(self):
#         return self.cgpa
    
# stu1 = student("sajjad" , 3.98)        
# stu2 = student("sahar" , 3.99)        

# print(stu1.name,stu1.cgpa)
# print(stu2.name,stu2.cgpa)
# print(stu1.get_cgpa())

class laptop:
    storage_type = "ssd"

    def __init__ (self,RAM ,atorage):
        self.RAM = RAM
        self.storage = atorage

    @classmethod
    def get_storage_type(cls):
       print(f"sorage type = {cls.storage_type}")

    def get_info(self):#instance methode
        print(f"laptop has {self.RAM} RAM & {self.atorage} {self.storage_type}") 

    @staticmethod
    def calc_discount(price, discount):
        final_price = price - (discount * price / 100)    
        print(f"discount price {final_price}")  

l1 = laptop("16gb" , "512gb")

# l1.get_storage_type()

l1.calc_discount(40_000,10)