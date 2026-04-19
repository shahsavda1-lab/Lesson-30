class My_class:
    __privateVar=27;
    def __privmeth(self):
        print('I am inside My_class')

    def hello(self):
        print('Private variable value: ', My_class.__privateVar)

obj=My_class()
obj.hello()
obj.__privmeth()