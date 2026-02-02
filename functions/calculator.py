import math
def calc(option, *args, **kwargs):
     """
    A simple calculator function.
    
    Parameters:
    - option: str, "add", "subtract", "multiply", "division", "log"
    - args: numbers to operate on
    - kwargs: optional, e.g., round_to=2 to round the result
    
    Returns:
    - The result of the operation
    - Raises exceptions if inputs are invalid
    """
     if option == "add":
          result=0
          if not args:
               raise ValueError("the operands must be numbers")
          result =sum(args)
     
     elif option == "subtract":
          if not args:
               raise ValueError("the operands must numbers")
          else:
               result=args[0]
               for i in args[1:]:
                    result-=i
    
     elif option == "multiply":
          result=1
          if not args:
               raise ValueError("the operands must numbers")
          else:
               for i in args:
                    result*=i
     elif option == "divide":
          if not args:
               raise ValueError("the operands must numbers")
          result=args[0]
          for i in args[1:]:
               if i==0:
                    raise ZeroDivisionError("the operand must not be zero")
               else: 
                    result/=i
     elif option == "log":
          if not args:
               raise ValueError("the operands must numbers")
          if len(args)==1:
               if args[0]<=0:
                    raise ValueError("operand must be positive")
               else:
                    result=math.log(args[0])
          else:
               raise ValueError("operands must be exactly one")
     else:
          return f"invalid option:{option}"
     
     if "round_to" in kwargs:
          result=round(result,kwargs["round_to"])
     return result

try:
     num=calc("login",3,round_to=3)
     print(num)
except Exception as e:
     print("error:",e)