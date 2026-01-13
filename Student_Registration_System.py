class Registration:
    def __init__(self,name,age,number,blood):
        self.name = name
        self.age = age
        self.number = number
        self.blood = blood

    def info(self):
        print(f"Your name is {self.name}.\nYour age is {self.age}.\nYour number is {self.number}\nYour blood-group is {self.blood}.")

student1 = Registration("Aman",21,9191,"B+")
student2 = Registration("Matadeen",19,9192,"O+")
student3 = Registration("Ammie",20,9193,"A+")

student1.info()
student2.info()
student3.info()