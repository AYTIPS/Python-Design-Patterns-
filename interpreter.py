class AbstractExpression:
    @staticmethod
    def interpret() -> str:
        pass

    #Trminal expression 

class Number(AbstractExpression):
    def __init__(self, value):
        self.value = float(value)

    def interpret(self):
        return self.value
    


#Non Terminal 
class AlgebraExpression(AbstractExpression):
    def __init__(self, left, right):
        self.left = left
        self.right = right 


class Add(AlgebraExpression):
    def interpret(self):
        return self.left.interpret() + self.right.interpret()
    

class Subtract(AlgebraExpression):
    def interpret(self):
        return self.left.interpret() - self.right.interpret()
    

class Multiply(AlgebraExpression):
    def interpret(self):
        return self.left.interpret() * self.right.interpret()
    
class Divide(AlgebraExpression):
    def interpret(self):
        return self.left.interpret() /  self.right.interpret()

if __name__ == "__main__":
    target = "3 + 5 - 2 * 7 / 5 + 11"
    tokens = target.split()
    expressions = [Number(tokens[0])]

    for i in range(1, len(tokens), 2):
         operator = tokens[i]
         left = expressions.pop()
         right = Number(tokens[i + 1])

         if operator == "+":
             expressions.append(Add(left, right))
         elif operator == "-":
             expressions.append(Subtract(left, right))
         elif operator == "*":
             expressions.append(Multiply(left, right))
         elif operator == "/":
             expressions.append(Divide(left, right))
         else:
             raise ValueError(f"Unsupported operator: {operator}")

    result = expressions.pop().interpret()
    print(result)
             

             
