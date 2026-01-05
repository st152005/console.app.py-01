class AddBase:
    
    def readFirstNumber(self):
        try:
            self.fno=int(input('Enter first number:'))
        except Exception as e:
            print('Error:', e)
            self.fno=0

    def readSecondNumber(self):
        try:
            self.sno=int(input('Enter second number:'))
        except Exception as e:
            print('Error:', e)
            self.sno=0

class AddDerived (AddBase):

    def show(self):
        print(f"{self.fno} + {self.sno} = {self.fno + self.sno}")

obj=AddDerived()
obj.readFirstNumber()
obj.readSecondNumber()
obj.show()

'''
output-01:
Enter first number:9
Enter second number:7
9 + 7 = 16

output-02:
Enter first number:0.25
Error: invalid literal for int() with base 10: '0.25'
Enter second number:34
0 + 34 = 34

output-03:
Enter first number:43
Enter second number:ice
Error: invalid literal for int() with base 10: 'ice'
43 + 0 = 43

output-04:
Enter first number:0.5
Error: invalid literal for int() with base 10: '0.5'
Enter second number:0.2
Error: invalid literal for int() with base 10: '0.2'
0 + 0 = 0

'''

