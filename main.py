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
            print(f"启动 {language} 测试: {command}")
            # 启动子进程，使用text=True直接处理文本输出
            process = subprocess.Popen(command,
                                       stdout=subprocess.PIPE,
                                       stderr=subprocess.PIPE,
                                       text=True,
                                       bufsize=1)  # 行缓冲
            self.processes[language] = process

            # 设置1000ms后终止
            timer = Timer(1.0, self.terminate_process, [language])
            timer.daemon = True  # 确保主线程结束时定时器也结束
            timer.start()

            # 读取实时输出计数
            count = 0
            start_time = time.time()
            
            # 直接使用process.stdout进行读取
            # 因为已经设置了text=True，stdout已经是文本模式
            while process.poll() is None:
                try:
                    # 尝试读取一行
                    line = process.stdout.readline()
                    if line:
                        line = line.strip()
                        if line and line.isdigit():
                            count = int(line)
                            # print(f"{language} 当前计数值: {count}")
                except Exception as read_error:
                    print(f"{language} 读取输出错误: {read_error}")
                
                # 短暂休眠以避免CPU占用过高
                time.sleep(0.001)
                
                # 检查是否超时
                if time.time() - start_time > 1.0:
                    break
            
            # 非阻塞方式读取stderr，避免卡住
            try:
                # 使用communicate()方法获取剩余输出，并设置超时
                stdout_remaining, stderr_output = process.communicate(timeout=0.5)
                if stderr_output:
                    print(f"{language} 错误输出:\n{stderr_output}")
            except subprocess.TimeoutExpired:
                # 如果超时，尝试强制终止
                try:
                    process.kill()
                except:
                    pass
                print(f"{language} 进程清理超时")
            
            self.results[language] = count
            print(f"{language} 测试完成，最终计数值: {count}")

        except Exception as e:
            print(f"Error testing {language}: {e}")
            self.results[language] = 0
        finally:
            # 确保清理进程
            if language in self.processes:
                self.terminate_process(language)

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
    def build_language(self):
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
    def run_multiple_tests(self, iterations=100):
        """运行多次测试并计算平均值"""
        self.build_language()
        print(f"编译完成，开始运行测试 {iterations} 次...")
        
        tests = {
            'C++': ['./cpp_counter'],
            'Python': ['python', 'python_counter.py'],
            'Java': ['java', 'JavaCounter'],
            'Rust': ['./rust_counter'],
            'JavaScript': ['node', 'js_counter.js']
        }
        
        # 初始化累计结果字典
        self.cumulative_results = {lang: 0 for lang in tests.keys()}
        self.run_counts = {lang: 0 for lang in tests.keys()}
        
        # 运行指定次数的测试
        for i in range(iterations):
            print(f"\n--- 第 {i+1}/{iterations} 轮测试 ---")
            
            # 每轮重新初始化当前结果
            self.results = {}
            
            for lang, cmd in tests.items():
                print(f"Testing {lang}...")
                self.run_test(lang, cmd)
                
                # 累加结果
                if lang in self.results:
                    self.cumulative_results[lang] += self.results[lang]
                    self.run_counts[lang] += 1
                
                time.sleep(0.1)  # 短暂间隔
            
            # 显示当前进度
            print(f"\n--- 进度: {i+1}/{iterations} ({(i+1)/iterations*100:.1f}%) ---")
        
        # 计算平均值
        self.average_results = {}
        for lang in tests.keys():
            if self.run_counts[lang] > 0:
                self.average_results[lang] = self.cumulative_results[lang] / self.run_counts[lang]
            else:
                self.average_results[lang] = 0
        
        self.report_average_results()
    
    def run_all_tests(self):
        """运行所有语言测试（单次）"""
        self.build_language()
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
            print(f"{lang:<10}: {count}次")

        # 计算相对性能
        max_count = max(self.results.values())
        if max_count > 0:
            print("\n=== 相对性能 ===")
            for lang, count in self.results.items():
                percentage = (count / max_count) * 100
                print(f"{lang:<10}: {percentage:.1f}%")
    
    def report_average_results(self):
        """报告多次测试的平均结果"""
        print("\n=== 多次测试平均结果 (1000ms内执行次数) ===")
        for lang, avg_count in sorted(self.average_results.items(),
                                     key=lambda x: x[1], reverse=True):
            print(f"{lang:<10}: {avg_count:.2f}次")
            print(f"      累计运行: {self.run_counts[lang]}次, 总计: {self.cumulative_results[lang]}次")
        
        # 计算相对性能
        max_avg = max(self.average_results.values())
        if max_avg > 0:
            print("\n=== 相对性能 ===")
            for lang, avg_count in self.average_results.items():
                percentage = (avg_count / max_avg) * 100
                print(f"{lang:<10}: {percentage:.1f}%")


if __name__ == "__main__":
    benchmark = LanguageBenchmark()
    # 运行100次测试并计算平均值
    benchmark.run_multiple_tests(iterations=100)


# g++安装：https://blog.csdn.net/qq_59002866/article/details/147335103
# javac安装：https://blog.csdn.net/weixin_42395154/article/details/147569143
# rustc安装：https://blog.csdn.net/pumpkin84514/article/details/147080924

# instruction：
# g++ -O3 -o cpp_counter cpp_counter.cpp
# javac JavaCounter.java
# rustc -O rust_counter.rs

# 测试结果 
# === 多次测试平均结果 (1000ms内执行次数) ===
# Rust      : 6497.00次
#       累计运行: 100次, 总计: 649700次
# C++       : 6481.00次
#       累计运行: 100次, 总计: 648100次
# JavaScript: 6335.00次
#       累计运行: 100次, 总计: 633500次
# Python    : 6306.00次
#       累计运行: 100次, 总计: 630600次
# Java      : 6065.00次
#       累计运行: 100次, 总计: 606500次

# === 相对性能 ===
# C++       : 99.8%
# Python    : 97.1%
# Java      : 93.4%
# Rust      : 100.0%
# JavaScript: 97.5%