import time
import sys

# 简单的数学计算函数
def calculate(a, b):
    result = 0
    if a % 3 == 0:
        # 添加除以零检查，避免ZeroDivisionError
        if b == 0:
            b = 1  # 使用安全的默认值
        result = (a * b) + (a // b)  # Python 3中整数除法使用//
    elif a % 3 == 1:
        result = (a + b) * (a - b)
    else:
        result = (a ^ b) + (a & b) + (a | b)
    return result

# 数组操作函数
def array_operations(array, index, value):
    # 边界检查和更新
    if index >= 0 and index < len(array):
        array[index] = value
        # 简单的数组遍历和计算
        sum_val = 0
        for item in array:
            sum_val += item
        # 防止解释器优化掉未使用的结果
        if sum_val < 0:
            # 不会被执行，但确保计算不会被优化掉
            pass


def main():
    start = time.time()
    total_operations = 0
    
    # 创建固定大小的数组
    ARRAY_SIZE = 100
    test_array = list(range(ARRAY_SIZE))
    
    # 状态变量，用于增加条件分支复杂度
    state = 0
    a = 123
    b = 45
    
    while True:
        # 执行多个操作
        result1 = calculate(a, b)
        result2 = calculate(b, a)
        
        # 数组操作
        index = result1 % ARRAY_SIZE
        array_operations(test_array, index, result2)
        
        # 更新状态和变量
        state = (state + result1) % 10
        a = (a * 3 + result2) % 1000
        b = (b * 5 + result1) % 100
        
        # 复杂条件分支
        if state == 0:
            a = (a + 7) % 1000
        elif state == 1:
            b = (b + 13) % 100
        elif state == 2 or state == 3:
            a, b = b, a  # Python特有的变量交换语法
        elif state > 5:
            a = abs(a - b)
            b = abs(b - result1)
        
        total_operations += 1
        current = time.time()

        if (current - start) * 1000 >= 1000:
            print(total_operations)
            sys.stdout.flush()
            break

        # 进一步提高输出频率，确保main.py能捕获到计数值
        if total_operations % 100 == 0:
            print(total_operations)
            sys.stdout.flush()


if __name__ == "__main__":
    main()