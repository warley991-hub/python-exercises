'''
Modify the code to return a Fraction object when denominator is 1

class Fraction(object):

  def __init__(self, num, denom):
    self.num = num
    self.denom = denom

  def __str__(self):
    return str(self.num) + "/" + str(self.denom)

  def reduce(self):
    def gcd(n, d):
      while d != 0:
        (d, n) = (n % d, d)
      return n

    if self.denom == 0:
      return None
    elif self.denom == 1:
      return self.num
    else:
      greatest_common_divisor = gcd(self.num, self.denom)
      top = int(self.num / greatest_common_divisor)
      bottom = int(self.denom / greatest_common_divisor)
      return Fraction(top, bottom)


f1 = Fraction(5, 1)
print(f1.reduce())  # 5/1
'''

class Fraction(object):

  def __init__(self, num, denom):
    self.num = num
    self.denom = denom

  def __str__(self):
    return str(self.num) + "/" + str(self.denom)

  def reduce(self):
    def gcd(n, d):
      while d != 0:
        (d, n) = (n % d, d)
      return n

    if self.denom == 0:
      return None
    elif self.denom == 1:
      return Fraction(self.num, self.denom)
    else:
      greatest_common_divisor = gcd(self.num, self.denom)
      top = int(self.num / greatest_common_divisor)
      bottom = int(self.denom / greatest_common_divisor)
      return Fraction(top, bottom)


f1 = Fraction(5, 1)
print(f1.reduce())  # 5/1