use std::time::{Instant, Duration};

// 简单的数学计算函数
fn calculate(a: i32, b: i32) -> i32 {
    let result = if a % 3 == 0 {
        // 添加除以零检查，避免程序崩溃
        let safe_b = if b == 0 { 1 } else { b };
        (a * b) + (a / safe_b)
    } else if a % 3 == 1 {
        (a + b) * (a - b)
    } else {
        (a ^ b) + (a & b) + (a | b)
    };
    result
}

// 数组操作函数
fn array_operations(array: &mut [i32], index: i32, value: i32) {
    // 边界检查和更新
    if index >= 0 && index < array.len() as i32 {
        array[index as usize] = value;
        // 简单的数组遍历和计算
        let mut sum = 0;
        for item in array {
            sum += *item;
        }
        // 防止编译器优化掉未使用的结果
        if sum < 0 {
            // 不会被执行，但确保计算不会被优化掉
        }
    }
}

fn main() {
    let start = Instant::now();
    let mut total_operations: u64 = 0;
    
    // 创建固定大小的数组
    const ARRAY_SIZE: usize = 100;
    let mut test_array = [0; ARRAY_SIZE];
    for i in 0..ARRAY_SIZE {
        test_array[i] = i as i32;
    }
    
    // 状态变量，用于增加条件分支复杂度
    let mut state = 0;
    let mut a = 123;
    let mut b = 45;
    
    loop {
        // 执行多个操作
        let result1 = calculate(a, b);
        let result2 = calculate(b, a);
        
        // 数组操作
        let index = result1 % (ARRAY_SIZE as i32);
        array_operations(&mut test_array, index, result2);
        
        // 更新状态和变量
        state = (state + result1) % 10;
        a = (a * 3 + result2) % 1000;
        b = (b * 5 + result1) % 100;
        
        // 复杂条件分支
        if state == 0 {
            a = (a + 7) % 1000;
        } else if state == 1 {
            b = (b + 13) % 100;
        } else if state == 2 || state == 3 {
            let temp = a;
            a = b;
            b = temp;
        } else if state > 5 {
            a = (a - b).abs();
            b = (b - result1).abs();
        }
        
        total_operations += 1;
        let elapsed = start.elapsed();

        if elapsed >= Duration::from_millis(1000) {
            println!("{}", total_operations);
            break;
        }

        // 进一步提高输出频率，确保main.py能捕获到计数值
        if total_operations % 100 == 0 {
            println!("{}", total_operations);
        }
    }
}
// 编译：rustc -O rust_counter.rs