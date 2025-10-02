public class JavaCounter {
    public static void main(String[] args) {
        long startTime = System.currentTimeMillis();
        long count = 0;

        while (true) {
            count++;
            long currentTime = System.currentTimeMillis();

            if (currentTime - startTime >= 1000) {
                System.out.println(count);
                break;
            }

            if (count % 1000 == 0) {
                System.out.println(count);
            }
        }
    }
}

// 编译：javac JavaCounter.java