class Familymember():
    def __init__(self,eyecolor,height):
        self.eyecolor= eyecolor
        self.height= height
    def show_traits(self):
        print("The eye color of familymember is:", self.eyecolor)
        print("The height of familymember is:", self.height)
class Kid(Familymember):
    def __init__(self,name,age,eyecolor,height):
        self.name = name
        self.age = age
        Familymember.__init__(self,eyecolor,height)
    def show_traits(self):
        print("The kid's name is:", self.name)
        print("The kid's age is:", self.age)
        super().show_traits()
    def fav_hobby(self,hobby):
        print("The kid's hobby is:", hobby)
child= Kid("Fahim",14,"black",182)
child.show_traits()
child.fav_hobby("gaming")
print("Is kid a subclass of family?", issubclass(Kid,Familymember))
        
