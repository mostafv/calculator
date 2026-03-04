# Function definition to perform calculations
def calculate(num1, num2, operation):
    if operation == '+':
        return num1 + num2
    elif operation == '-':
        return num1 - num2
    elif operation == '*':
        return num1 * num2
    elif operation == '/':
        # Handling division by zero inside the function
        if num2 == 0:
            return "Error: Division by zero is not allowed."
            #هنا ارجعت نص بدلا من الرقم لان اصلا العمليه خطا فكانك عملتها والناتج طلعته نص
        return num1 / num2
    else:
        return "Invalid Operation"

# Main program loop
while True:
    print("\n--- Python Advanced Calculator ---")
    print("Operations: + , - , * , /")
    print("Type 'exit' to turn off the calculator.")

    # Using try-except to handle non-numeric inputs
    try:
        user_input = input("Enter first number (or 'exit'): ").lower()
        
        # Using break to exit the loop
        if user_input == 'exit':
            print("Shutting down... Goodbye!")
            break
            
        n1 = float(user_input)
        
        op = input("Enter operation (+, -, *, /): ")
        
        # Using continue to skip the rest of the loop if operation is invalid
        if op not in ['+', '-', '*', '/']:
            print("Invalid operator! Please try again.")
            continue
            
        n2 = float(input("Enter second number: "))
        
        # Calling the function and storing the result
        result = calculate(n1, n2, op)
        
        # Using if-else to display the result or error message
        #isinstance(variable, type)
        """
شرح السطر بالمنطق العربي:

بايثون يسأل: "هل المتغير result نوعه حالياً نص (str)؟"

إذا كان الإجابة نعم (True): هذا يعني أن الدالة أرجعت "رسالة خطأ"، لذا قم بطباعتها للمستخدم.

إذا كانت الإجابة لا (False): هذا يعني أن result عبارة عن رقم، لذا سينتقل البرنامج للجزء الخاص بطباعة النتيجة الحسابية.
"""
        if isinstance(result, str):
            print(result)
        else:
            print(f"The Result: {n1} {op} {n2} = {result}")

    except ValueError:
        print("Invalid input! Please enter a valid numeric value.")
        # Program continues due to the while loop
        