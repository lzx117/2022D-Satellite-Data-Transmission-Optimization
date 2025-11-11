import math

def calculate_success_probability(p_s, rounds, m):
    """计算至少成功接收到一个副站消息的概率"""
    return 1 - (1 - p_s) ** (rounds * m)

def find_max_N(K, P_req, p_s, M=2, T_trans=1):
    """寻找满足条件的最大分队数量N"""
    N = 1
    while True:
        # 假设主站间信息共享时间 T_main 与副站信息传输时间 T_sub
        T_main = (N - 1) * T_trans  # 传输主站间信息的时间，假设每两站之间传输一次
        T_sub = K - T_main  # 剩余时间用于副站信息传输

        if T_sub <= 0:
            # 没有足够时间进行副站传输，返回上一个N值
            return N - 1
        
        # 计算副站传输的轮数
        rounds = T_sub // T_trans
        
        # 计算成功概率
        P_recv = calculate_success_probability(p_s, rounds, M)
        
        if P_recv < P_req:
            # 如果成功概率不满足要求，返回上一个N值
            return N - 1
        
        # 否则，增加N，继续下一轮计算
        N += 1

# 设置参数
K = 10  # 时间（分钟）
P_req = 0.9  # 要求的成功率
p_s = 0.8  # 单次传输成功率

# 计算最大分队数量N
max_N = find_max_N(K, P_req, p_s)

print(f"在K = {K}分钟内，满足成功率 >= {P_req} 的最大分队数量 N = {max_N}")
