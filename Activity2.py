class Computer:
    def __init__(self):
        self.__max_price=900

    def sell(self):
        print('Selling price: {}'.format(self.__max_price))
    
    def set_max_price(self,price):
        self.__max_price=price

obj=Computer()
obj.sell()

obj.__max_price=1000
obj.sell()

obj.set_max_price(1000)
obj.sell()