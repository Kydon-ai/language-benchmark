const startTime = Date.now();
let count = 0;

// 使用紧循环并定期输出计数值
// 增加输出频率，确保main.py能捕获到最新的计数值
while (true) {
    count++;
    const currentTime = Date.now();

    if (currentTime - startTime >= 1000) {
        console.log(count);
        process.exit(0);
    }

    // 每1000次迭代输出一次，确保main.py能捕获到计数值
    // 较小的间隔可以确保在进程被终止前有输出被捕获
    if (count % 1000 === 0) {
        console.log(count);
    }
}