#include <iostream>
#include <chrono>
#include <cmath>

// 简单的数学计算函数
int calculate(int a, int b) {
    int result = 0;
    if (a % 3 == 0) {
        // 添加除以零检查，避免程序崩溃
        if (b == 0) {
            b = 1; // 使用安全的默认值
        }
        result = (a * b) + (a / b);
    } else if (a % 3 == 1) {
        result = (a + b) * (a - b);
    } else {
        result = (a ^ b) + (a & b) + (a | b);
    }
    return result;
}

// 数组操作函数
void arrayOperations(int* array, int arraySize, int index, int value) {
    // 边界检查和更新
    if (index >= 0 && index < arraySize) {
        array[index] = value;
        // 简单的数组遍历和计算
        int sum = 0;
        for (int i = 0; i < arraySize; i++) {
            sum += array[i];
        }
        // 防止编译器优化掉未使用的结果
        if (sum < 0) {
            // 不会被执行，但确保计算不会被优化掉
        }
    }
}

int main() {
    auto start = std::chrono::high_resolution_clock::now();
    long long totalOperations = 0;
    
    // 创建固定大小的数组
    const int ARRAY_SIZE = 100;
    int testArray[ARRAY_SIZE];
    for (int i = 0; i < ARRAY_SIZE; i++) {
        testArray[i] = i;
    }
    
    // 状态变量，用于增加条件分支复杂度
    int state = 0;
    int a = 123;
    int b = 45;
    
    while (true) {
        // 执行多个操作
        int result1 = calculate(a, b);
        int result2 = calculate(b, a);
        
        // 数组操作
        int index = result1 % ARRAY_SIZE;
        arrayOperations(testArray, ARRAY_SIZE, index, result2);
        
        // 更新状态和变量
        state = (state + result1) % 10;
        a = (a * 3 + result2) % 1000;
        b = (b * 5 + result1) % 100;
        
        // 复杂条件分支
        if (state == 0) {
            a = (a + 7) % 1000;
        } else if (state == 1) {
            b = (b + 13) % 100;
        } else if (state == 2 || state == 3) {
            int temp = a;
            a = b;
            b = temp;
        } else if (state > 5) {
            a = std::abs(a - b);
            b = std::abs(b - result1);
        }
        
        totalOperations++;
        auto current = std::chrono::high_resolution_clock::now();
        auto elapsed = std::chrono::duration_cast<std::chrono::milliseconds>(
            current - start);

        if (elapsed.count() >= 1000) {
            std::cout << totalOperations << std::endl;
            break;
        }

        // 进一步提高输出频率，确保main.py能捕获到计数值
        if (totalOperations % 100 == 0) {
            std::cout << totalOperations << std::endl;
            std::cout.flush(); // 确保立即输出到标准输出
        }
    }

    return 0;
}

/*
编译：g++ -O3 -o cpp_counter cpp_counter.cpp
*/