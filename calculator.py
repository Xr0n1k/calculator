def plus(a, b):
    return a + b

def minus(a, b):
    return a - b

def mult(a, b):
    return a * b

def div(a, b):
    if b == 0:
        print("Помилка! Ділити на 0 не можна!")
    else:
        return a / b    
    
def div2(a, b):
    if b == 0:
        print("Помилка! Ділити на 0 не можна!")
    else:
        return a // b    
    
def mod(a, b):
    return a % b

def pow(a, b):
    return a ** b

def root(a):
    return a ** 0.5

def reverse(a):
    return int(str(a)[::-1])

def g():
    print("Вітаємо в калькулятор!")
    while True:
        print("Оберіть операцію:")
        print("0. Вихід")
        print("1. Додавання")
        print("2. Віднімання")
        print("3. Множення")
        print("4. Ділення")
        print("5. Цілочисельне ділення")
        print("6. Остача від ділення")
        print("7. Степінь числа")
        print("8. Корінь числа")
        print("9. Обернення числа")

        a =  int(input("Виберіть операцію(0-9):"))
        if a in (1, 2, 3, 4, 5, 6, 7):
            num1 = float(input("Введіть перше число:"))
            num2 = float(input("Введіть друге число:"))
            
            if a == 1:
                print(num1, "+", num2, "=", plus(num1, num2))
            elif a == 2:
                print(num1, "-", num2, "=", minus(num1, num2))    
            elif a == 3:
                print(num1, "*", num2, "=", mult(num1, num2))       
            elif a == 4:
                print(num1, "/", num2, "=", div(num1, num2))     
            elif a == 5:
                print(num1, "//", num2, "=", div2(num1, num2))    
            elif a == 6:
                print(num1, "%", num2, "=", mod(num1, num2))       
            elif a == 7:
                print(num1, "**", num2, "=", pow(num1, num2) )    
                
        elif a == 8:
            num = float(input("Введіть число:"))
            print( "Корінь числа", num,  "=", root(num))        
        elif a == 9:
            num = int(input("Введіть число:"))
            print( "Обернене число", num,  "=", reverse(num))  
        elif a == 0:
            print( "Дякуємо за користуванням нашого калькулятора!")     
            break
        else:
            print("Помилка!")
        print("-" * 40)    
g()        
       