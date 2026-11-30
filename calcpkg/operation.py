def add(a,b):
    try:
        return a+b
    except Exception as e:
        print('Error raised:', e)

def sub(a,b):
    return a-b

def multi(a,b):
    return a*b

def divide(a,b):
    try:
        return a / b
    except ZeroDivisionError:
        print("에러: 0 으로 나눌 수 없습니다.")
        return None

        
    