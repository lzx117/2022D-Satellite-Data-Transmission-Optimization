from scipy.optimize import minimize_scalar
import math

# 参数定义
p_r = 0.8  # 副站到主站的传输成功率
P_min = 0.97  # 成功接收至少一个副站信息的最低概率要求
K = 8  # 传输时间限制（分钟）

# 计算单个主站至少接收到一个副站信息的概率
def success_probability(m):
    P_i = 1 - (1 - p_r) ** 2  # 单次接收的成功率为0.96
    return 1 - (1 - P_i) ** m  # 重复m次后的成功率

# 寻找满足概率要求的最小传输轮次m
def find_minimum_m():
    for m in range(1, K + 1):
        if success_probability(m) >= P_min:
            return m
    return K  # 如果m超过K分钟，就返回K

# 计算给定传输轮次下的最大分队数N
def max_N_for_given_m(m):
    return K // m

# 主程序，寻找满足条件的最大N
def find_maximum_N():
    min_m = find_minimum_m()
    max_N = max_N_for_given_m(min_m)
    return max_N, min_m

# 执行计算
max_N, min_m = find_maximum_N()
print(f"最大分队数N: {max_N}, 所需的最小传输轮次m: {min_m}")
