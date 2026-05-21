class myclass:

    __parivateVar = 27

    def __privMeth(self):
        print("I'm inside class myClass")


    def hello(self):
        print("Private Varibale value: ",myclass.__parivateVar)

    
foo = myclass()
foo.hello()

