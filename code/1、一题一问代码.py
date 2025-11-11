import numpy as np

def simulate_information_sharing(N):
    # 初始化每个主站的已知信息状态矩阵 (N x N)
    # info_matrix[i, j] = 1 表示主站 i 已知主站 j 的信息
    info_matrix = np.eye(N, dtype=int)
    
    # 时间步
    time = 0
    
    # 每轮模拟信息传输，直到所有信息共享完成
    while not np.all(info_matrix):
        time += 1
        new_info_matrix = info_matrix.copy()
        
        # 模拟每个主站向其他主站发送其已知的信息
        for i in range(N):
            for j in range(N):
                if i != j and info_matrix[i, j] == 1:
                    # 主站 i 向主站 j 发送信息
                    # 主站 j 接收主站 i 所有已知的信息
                    new_info_matrix[j] = np.logical_or(new_info_matrix[j], info_matrix[i])
        
        # 更新信息状态矩阵
        info_matrix = new_info_matrix.astype(int)
    
    return time

# 测试函数：计算9个主站完成信息共享所需的最小时间K
N = 6
min_time = simulate_information_sharing(N)
print(f"最小时间 K 为: {min_time} 分钟")
