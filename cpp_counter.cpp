#include <iostream>
#include <chrono>

int main() {
    auto start = std::chrono::high_resolution_clock::now();
    long long count = 0;

    while (true) {
        count++;
        auto current = std::chrono::high_resolution_clock::now();
        auto elapsed = std::chrono::duration_cast<std::chrono::milliseconds>(
            current - start);

        if (elapsed.count() >= 1000) {
            std::cout << count << std::endl;
            break;
        }

        // 每10000次输出一次当前计数，用于实时读取
        if (count % 1000 == 0) {
            std::cout << count << std::endl;
        }
    }

    return 0;
}

/*
编译：g++ -O3 -o cpp_counter cpp_counter.cpp
*/