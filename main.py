import subprocess
import time
import signal
import os
import sys
from threading import Timer


class LanguageBenchmark:
    def __init__(self):
        self.results = {}
        self.processes = {}

    def run_test(self, language, command):
        """启动测试进程并计数"""
        try:
            # 启动子进程
            process = subprocess.Popen(command,
                                       stdout=subprocess.PIPE,
                                       stderr=subprocess.PIPE,
                                       text=True)
            self.processes[language] = process

            # 设置1000ms后终止
            timer = Timer(1.0, self.terminate_process, [language])
            timer.start()

            # 读取实时输出计数
            count = 0
            start_time = time.time()
            while process.poll() is None:
                line = process.stdout.readline().strip()
                if line and line.isdigit():
                    count = int(line)
                if time.time() - start_time > 1.0:
                    break

            self.results[language] = count
            process.wait()

        except Exception as e:
            print(f"Error testing {language}: {e}")
            self.results[language] = 0

    def terminate_process(self, language):
        """终止指定语言的进程"""
        if language in self.processes:
            process = self.processes[language]
            try:
                # 尝试优雅终止
                process.terminate()
                # 等待一段时间后强制终止
                time.sleep(0.1)
                if process.poll() is None:
                    process.kill()
            except:
                pass

    def run_all_tests(self):
        """运行所有语言测试"""
        # 在测试前重新编译Java、Rust和C++代码
        print("正在重新编译代码...")
        
        # 在Windows环境下使用shell=True以确保命令正确执行
        shell_mode = True
        
        # 编译Java
        try:
            print("编译Java...")
            result = subprocess.run(['javac', 'JavaCounter.java'], shell=shell_mode, capture_output=True, text=True)
            if result.returncode == 0:
                print("Java编译成功")
            else:
                print(f"Java编译失败，返回码: {result.returncode}")
                print(f"错误输出: {result.stderr}")
        except Exception as e:
            print(f"Java编译异常: {e}")
        
        # 编译Rust
        try:
            print("编译Rust...")
            result = subprocess.run(['rustc', '-O', 'rust_counter.rs'], shell=shell_mode, capture_output=True, text=True)
            if result.returncode == 0:
                print("Rust编译成功")
            else:
                print(f"Rust编译失败，返回码: {result.returncode}")
                print(f"错误输出: {result.stderr}")
        except Exception as e:
            print(f"Rust编译异常: {e}")
        
        # 编译C++
        try:
            print("编译C++...")
            result = subprocess.run(['g++', '-O3', '-o', 'cpp_counter', 'cpp_counter.cpp'], shell=shell_mode, capture_output=True, text=True)
            if result.returncode == 0:
                print("C++编译成功")
            else:
                print(f"C++编译失败，返回码: {result.returncode}")
                print(f"错误输出: {result.stderr}")
        except Exception as e:
            print(f"C++编译异常: {e}")
        
        print("编译完成，开始运行测试...")
        
        tests = {
            'C++': ['./cpp_counter'],
            'Python': ['python', 'python_counter.py'],
            'Java': ['java', 'JavaCounter'],
            'Rust': ['./rust_counter'],
            'JavaScript': ['node', 'js_counter.js']
        }

        for lang, cmd in tests.items():
            print(f"Testing {lang}...")
            self.run_test(lang, cmd)
            time.sleep(0.1)  # 短暂间隔

        self.report_results()

    def report_results(self):
        """报告测试结果"""
        print("\n=== 性能测试结果 (1000ms内执行次数) ===")
        for lang, count in sorted(self.results.items(),
                                  key=lambda x: x[1], reverse=True):
            print(f"{lang}: {count}次")

        # 计算相对性能
        max_count = max(self.results.values())
        if max_count > 0:
            print("\n=== 相对性能 ===")
            for lang, count in self.results.items():
                percentage = (count / max_count) * 100
                print(f"{lang}: {percentage:.1f}%")


if __name__ == "__main__":
    benchmark = LanguageBenchmark()
    benchmark.run_all_tests()


# g++安装：https://blog.csdn.net/qq_59002866/article/details/147335103
# javac安装：https://blog.csdn.net/weixin_42395154/article/details/147569143
# rustc安装：https://blog.csdn.net/pumpkin84514/article/details/147080924

# instruction：
# g++ -O3 -o cpp_counter cpp_counter.cpp
# javac JavaCounter.java
# rustc -O rust_counter.rs