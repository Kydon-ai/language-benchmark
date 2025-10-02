public class JavaCounter {
    // 简单的数学计算函数
    private static int calculate(int a, int b) {
        int result = 0;
        if (a % 3 == 0) {
            // 添加除以零检查，避免ArithmeticException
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
    private static void arrayOperations(int[] array, int index, int value) {
        // 边界检查和更新
        if (index >= 0 && index < array.length) {
            array[index] = value;
            // 简单的数组遍历和计算
            int sum = 0;
            for (int i = 0; i < array.length; i++) {
                sum += array[i];
            }
            // 防止编译器优化掉未使用的结果
            if (sum < 0) {
                // 不会被执行，但确保计算不会被优化掉
            }
        }
    }

    public static void main(String[] args) {
        long startTime = System.currentTimeMillis();
        long totalOperations = 0;
        
        // 创建固定大小的数组
        int[] testArray = new int[100];
        for (int i = 0; i < testArray.length; i++) {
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
            int index = result1 % testArray.length;
            arrayOperations(testArray, index, result2);
            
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
                a = Math.abs(a - b);
                b = Math.abs(b - result1);
            }
            
            totalOperations++;
            long currentTime = System.currentTimeMillis();

            if (currentTime - startTime >= 1000) {
                System.out.println(totalOperations);
                break;
            }

            // 进一步提高输出频率，确保main.py能捕获到计数值
            if (totalOperations % 100 == 0) {
                System.out.println(totalOperations);
                System.out.flush(); // 确保立即输出到标准输出
            }
        }
    }
}

// 编译：javac JavaCounter.java