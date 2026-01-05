class Add:
    
    def readFirstNumber(self):
        try:
            self.fno=int(input('Enter first number:'))
        except Exception as e:
            print('Error:',e)
            self.fno=0
    def readSecondNumber(self):
        try:
            self.sno=int(input('Enter second number:'))
        except Exception as e:
            print('Error:',e)
            self.sno=0

    def show(self):
        print(f"{self.fno} + {self.sno} = {self.fno + self.sno}")


obj=Add()
obj.readFirstNumber()
obj.readSecondNumber()
obj.show()

'''
output-01:
Enter first number:45
Enter second number:52
45 + 52 = 97

output-02:
Enter first number:apple
Error: invalid literal for int() with base 10: 'apple'
Enter second number:orange
Error: invalid literal for int() with base 10: 'orange'
0 + 0 = 0

output-03:
Enter first number:tea
Error: invalid literal for int() with base 10: 'tea'
Enter second number:61
0 + 61 = 61

output-04:
Enter first number:70
Enter second number:coffee
Error: invalid literal for int() with base 10: 'coffee'
70 + 0 = 70

'''
