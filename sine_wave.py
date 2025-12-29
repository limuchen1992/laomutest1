import numpy as np
import matplotlib.pyplot as plt

# 1) 生成 0 到 2π 的 x 数据（点数可按需要调整）
x = np.linspace(0, 2 * np.pi, 500)

# 2) 计算对应的正弦 y 数据
y = np.sin(x)

# 3) 绘制折线图
plt.figure(figsize=(8, 4))
plt.plot(x, y, linewidth=2)

# 4) 美化：标题、坐标轴、网格、参考线
plt.title("Sine Wave: y = sin(x) on [0, 2π]")
plt.xlabel("x (radians)")
plt.ylabel("sin(x)")
plt.axhline(0, linewidth=1)  # y=0 参考线
plt.grid(True)

# 5) 显示图像
plt.tight_layout()
plt.show()
