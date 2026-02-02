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
               raise ValueError("no numbers provided for addition")
          result =sum(args)
     
     elif option == "subtract":
          if not args:
               raise ValueError("no numbers provided for subtraction")
          else:
               result=args[0]
               for i in args[1:]:
                    result-=i
    
     elif option == "multiply":
          result=1
          if not args:
               raise ValueError("no numbers provided for multiplication")
          else:
               for i in args:
                    result*=i
     elif option == "divide":
          if not args:
               raise ValueError("no numbers provided for division")
          result=args[0]
          for i in args[1:]:
               if i==0:
                    raise ZeroDivisionError("the operand must not be zero")
               else: 
                    result/=i
     elif option == "log":
          if not args:
               raise ValueError("no number provided for algorithm")
          if len(args)==1:
               if args[0]<=0:
                    raise ValueError("operand must be positive")
               else:
                    result=math.log(args[0])
          else:
               raise ValueError("operands must be exactly one")
     elif option == "power":
          if not args:
               raise ValueError("no numbers provided for power")
          if len(args)!=2:
               raise ValueError("the operands must only be two")
          else:
               result=args[0]**args[1]
     else:
          return f"invalid option:{option}"
     
     if "round_to" in kwargs:
          result=round(result,kwargs["round_to"])
     return result

try:
     num=calc("power",3,6,7)
     print(num)
except Exception as e:
     print("error:",e)
except Exception as ve:
     print("unexpected behavior:",ve)