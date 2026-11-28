'''
Modify the str method to represent the Fraction as just the numerator, when the denominator is 1. 
Otherwise its representation is the numerator then a / then the denominator.

class Fraction(object):

  def __init__(self, num, denom):
    self.num = num
    self.denom = denom

  def __str__(self):
    return str(self.num) + "/" + str(self.denom)


a = Fraction(1, 4)
b = Fraction(3, 1)
print(a)  # 1/4
print(b)  # 3
'''

class Fraction(object):

  def __init__(self, num, denom):
    self.num = num
    self.denom = denom

  def __str__(self):
    return str(self.num) if self.denom == 1 else str(self.num) + "/" + str(self.denom)


a = Fraction(1, 4)
b = Fraction(3, 1)
print(a)  # 1/4
print(b)  # 3