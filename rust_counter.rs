use std::time::{Instant, Duration};

fn main() {
    let start = Instant::now();
    let mut count: u64 = 0;

    loop {
        count += 1;
        let elapsed = start.elapsed();

        if elapsed >= Duration::from_millis(1000) {
            println!("{}", count);
            break;
        }

        if count % 1000 == 0 {
            println!("{}", count);
        }
    }
}
// 编译：rustc -O rust_counter.rs