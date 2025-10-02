// 简单的数学计算函数
function calculate(a, b) {
    let result = 0;
    if (a % 3 === 0) {
        // 添加除以零检查，避免程序崩溃
        const safe_b = b === 0 ? 1 : b;
        result = (a * b) + Math.floor(a / safe_b); // JavaScript中需要使用Math.floor确保整数除法
    } else if (a % 3 === 1) {
        result = (a + b) * (a - b);
    } else {
        result = (a ^ b) + (a & b) + (a | b);
    }
    return result;
}

// 数组操作函数
function arrayOperations(array, index, value) {
    // 边界检查和更新
    if (index >= 0 && index < array.length) {
        array[index] = value;
        // 简单的数组遍历和计算
        let sum = 0;
        for (let i = 0; i < array.length; i++) {
            sum += array[i];
        }
        // 防止JIT编译器优化掉未使用的结果
        if (sum < 0) {
            // 不会被执行，但确保计算不会被优化掉
        }
    }
}

const startTime = Date.now();
let totalOperations = 0;

// 创建固定大小的数组
const ARRAY_SIZE = 100;
const testArray = new Array(ARRAY_SIZE);
for (let i = 0; i < ARRAY_SIZE; i++) {
    testArray[i] = i;
}

// 状态变量，用于增加条件分支复杂度
let state = 0;
let a = 123;
let b = 45;

// 使用紧循环并定期输出计数值
while (true) {
    // 执行多个操作
    const result1 = calculate(a, b);
    const result2 = calculate(b, a);
    
    // 数组操作
    const index = result1 % ARRAY_SIZE;
    arrayOperations(testArray, index, result2);
    
    // 更新状态和变量
    state = (state + result1) % 10;
    a = (a * 3 + result2) % 1000;
    b = (b * 5 + result1) % 100;
    
    // 复杂条件分支
    if (state === 0) {
        a = (a + 7) % 1000;
    } else if (state === 1) {
        b = (b + 13) % 100;
    } else if (state === 2 || state === 3) {
        const temp = a;
        a = b;
        b = temp;
    } else if (state > 5) {
        a = Math.abs(a - b);
        b = Math.abs(b - result1);
    }
    
    totalOperations++;
    const currentTime = Date.now();

    if (currentTime - startTime >= 1000) {
        console.log(totalOperations);
        process.exit(0);
    }

    // 进一步提高输出频率，确保main.py能捕获到计数值
    if (totalOperations % 100 === 0) {
        console.log(totalOperations);
        // Node.js中自动刷新stdout，但为了一致性保留注释
    }
}