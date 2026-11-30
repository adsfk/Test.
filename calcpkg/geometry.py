def square(n):
    result = n**2
    return result
    
def triangle_area(width, height):
    try:
        if width <= 0 or height <= 0:
            raise ValueError("길이는 0 보다 커야 합니다.")
        return width * height / 2
    except ValueError as e:
        print("에러:", e)
        return None
    except TypeError:
        print("에러: 숫자를 입력해야 합니다.")
        return None

def rectangle_area(width,height):
    try:
        if width <= 0 or height <= 0:
            raise ValueError("길이는 0 보다 커야 합니다.")
        return width * height
    except ValueError as e:
        print("에러:", e)
        return None
    except TypeError:
        print("에러: 숫자를 입력해야 합니다.")
        return None

def width_ratio(width, height):
    """가로/세로 비율: 세로가 0 이면 0 으로 나누기 에러 처리"""
    try:
        return width / height
    except ZeroDivisionError:
        print("에러: 세로 길이가 0 이라 비율을 계산할 수 없습니다.")
        return None

def rectangle_circum(width, height):
    """사각형 둘레 = 2 * (가로 + 세로)"""
    try:
        if width <= 0 or height <= 0:
            raise ValueError("길이는 0 보다 커야 합니다.")
        return 2 * (width + height)
    except ValueError as e:
        print("에러:", e)
        return None
    except TypeError:
        print("에러: 숫자를 입력해야 합니다.")
        return None
                