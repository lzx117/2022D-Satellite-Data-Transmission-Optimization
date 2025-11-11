import matplotlib.pyplot as plt
import networkx as nx

# 创建一个有向图
G = nx.DiGraph()

# 添加节点
nodes = [f'气象站{i}' for i in range(1, 10)]
G.add_nodes_from(nodes)

# 定义信息传播的流程
edges = [
    ('气象站9', '气象站1', '第九气象站的信息 (9)'),
    ('气象站3', '气象站1', '第二气象站的信息 (2)'),
    ('气象站3', '气象站1', '第三气象站的一半信息 (3(1))'),
    ('气象站4', '气象站1', '第三气象站的另一半信息 (3(2))'),
    ('气象站4', '气象站1', '第四气象站的信息 (4)'),
    ('气象站6', '气象站1', '第五气象站的信息 (5)'),
    ('气象站6', '气象站1', '第六气象站的信息 (6)'),
    ('气象站7', '气象站1', '第六气象站的另一半信息 (6(2))'),
    ('气象站7', '气象站1', '第七气象站的信息 (7)'),
    ('气象站8', '气象站1', '第八气象站的信息 (8)'),
]

for edge in edges:
    G.add_edge(edge[0], edge[1], label=edge[2])

# 绘制图形
pos = nx.spring_layout(G)
plt.figure(figsize=(10, 8))

nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_size=10, font_weight='bold', edge_color='gray', arrows=True)
nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): d['label'] for u, v, d in G.edges(data=True)})

plt.title('气象站之间的信息传播流程图')
plt.show()

