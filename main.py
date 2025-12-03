import math

def main():
    
    print("Options: + (Add), - (Sub), * (Mul), / (Div), ^ (Power), % (Mod)")
    print("Type 'exit' to quit the program.\n")

    while True:
        try:
             
            first_input = input("Enter first number (or 'exit'): ")
            
            
            if first_input.lower() == 'exit':
                break
            
              
            num1 = float(first_input)
            operator = input("Enter operator: ").strip()
            num2 = float(input("Enter second number: "))
            result = 0

             
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    print("Error: Division by zero is not allowed.")
                    continue
                result = num1 / num2
            elif operator == '^':
                result = math.pow(num1, num2)
            elif operator == '%':
                result = num1 % num2
            else:
                print("Error: Invalid operator chosen.")
                continue

            
            if result == int(result):
                print("Result:", int(result))
            else:
                print(f"Result: {result:.4f}")
            print()  

        except ValueError:
            print("Error: Invalid input. Please enter numbers only.")
        except Exception:
            print("An unexpected error occurred.")

if __name__ == "__main__":
    main()
