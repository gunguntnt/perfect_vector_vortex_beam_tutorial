
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch, Polygon, Arc


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets" / "chapter04"
ASSETS.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def save(fig, name):
    fig.savefig(ASSETS / name, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def metasurface_vs_bulk():
    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")
    ax.text(2.2, 4.65, "传统厚透镜：依靠曲率/厚度积累相位", ha="center", fontsize=13)
    ax.text(7.5, 4.65, "平面超表面：亚波长单元局域调控", ha="center", fontsize=13)
    lens = Circle((2.4, 2.45), 1.25, facecolor="#d8ecff", edgecolor="#457b9d", lw=2)
    ax.add_patch(lens)
    ax.add_patch(Rectangle((2.0, 1.1), 0.8, 2.7, facecolor="white", edgecolor="none"))
    for y in np.linspace(1.35, 3.55, 5):
        ax.add_patch(FancyArrowPatch((0.35, y), (1.35, y), arrowstyle="->", mutation_scale=13, lw=1.6, color="#444"))
        ax.plot([3.1, 4.3], [y, 2.45], color="#444", lw=1.3)
    ax.text(0.75, 0.75, "入射光", ha="center", fontsize=11)
    ax.text(4.15, 0.75, "会聚波前", ha="center", fontsize=11)
    ax.add_patch(Rectangle((6.25, 1.0), 0.16, 2.9, facecolor="#555", edgecolor="none"))
    for i, y in enumerate(np.linspace(1.25, 3.65, 8)):
        h = 0.25 + 0.18 * np.sin(i)
        ax.add_patch(Rectangle((6.05, y - h / 2), 0.55, h, facecolor="#f4a261", edgecolor="#7a3b00", lw=0.8))
    for y in np.linspace(1.35, 3.55, 5):
        ax.add_patch(FancyArrowPatch((5.0, y), (5.85, y), arrowstyle="->", mutation_scale=13, lw=1.6, color="#444"))
        ax.add_patch(FancyArrowPatch((6.75, y), (8.6, 2.45 + (y - 2.45) * 0.25), arrowstyle="->", mutation_scale=13, lw=1.6, color="#1d3557"))
    ax.text(6.3, 0.75, "meta-atoms", ha="center", fontsize=11)
    ax.text(8.55, 0.75, "出射波前", ha="center", fontsize=11)
    save(fig, "basic_metasurface_vs_bulk_optics.png")


def meta_atom_local_response():
    fig, ax = plt.subplots(figsize=(9.5, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.5)
    ax.axis("off")
    ax.text(5, 5.2, "亚波长阵列与单个 meta-atom 的局域响应", ha="center", fontsize=14)
    for i in range(6):
        for j in range(4):
            x, y = 0.7 + i * 0.65, 1.0 + j * 0.65
            ax.add_patch(Rectangle((x, y), 0.38, 0.22, angle=(i + j) * 6, facecolor="#a8dadc", edgecolor="#1d3557", lw=0.8))
    ax.text(2.4, 0.55, "二维超表面阵列：周期 p < λ", ha="center", fontsize=11)
    ax.add_patch(FancyArrowPatch((4.6, 2.4), (5.8, 2.4), arrowstyle="->", mutation_scale=18, lw=2, color="#444"))
    ax.add_patch(Rectangle((6.4, 1.35), 1.7, 0.8, angle=18, facecolor="#f4a261", edgecolor="#7a3b00", lw=2))
    ax.add_patch(Rectangle((6.95, 0.8), 1.7, 0.35, angle=18, facecolor="#e9c46a", edgecolor="#7a3b00", lw=1.5, alpha=0.8))
    ax.plot([6.25, 8.4], [3.55, 3.55], color="#333", lw=1)
    ax.plot([6.25, 6.25], [3.45, 3.65], color="#333", lw=1)
    ax.plot([8.4, 8.4], [3.45, 3.65], color="#333", lw=1)
    ax.text(7.33, 3.85, "长度 L", ha="center", fontsize=11)
    ax.plot([8.8, 8.8], [1.1, 2.35], color="#333", lw=1)
    ax.text(9.15, 1.75, "高度 h", va="center", fontsize=11)
    ax.text(7.1, 0.55, "宽度 W", ha="center", fontsize=11)
    ax.add_patch(Arc((7.25, 2.0), 1.4, 1.4, theta1=0, theta2=18, color="#d1495b", lw=2))
    ax.text(8.05, 2.45, "旋转角 θ", fontsize=11, color="#d1495b")
    ax.text(7.4, 4.55, "几何参数改变 A、φ 和偏振响应", ha="center", fontsize=12)
    save(fig, "basic_meta_atom_local_response.png")


def propagation_phase():
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.4)
    ax.axis("off")
    ax.text(5, 5.05, "传输相位：不同几何尺寸产生不同相位延迟", ha="center", fontsize=14)
    widths = [0.28, 0.45, 0.62, 0.82]
    phases = [0.25, 0.55, 0.78, 0.98]
    for i, (w, ph) in enumerate(zip(widths, phases)):
        x = 0.85 + i * 1.0
        ax.add_patch(Rectangle((x - w / 2, 1.0), w, 2.2, facecolor="#90be6d", edgecolor="#31572c", lw=1.5))
        ax.add_patch(FancyArrowPatch((x, 3.85), (x, 3.25), arrowstyle="->", mutation_scale=12, lw=1.4, color="#444"))
        ax.plot([x - 0.35, x + 0.35], [0.75 + ph * 0.4, 0.75 + ph * 0.4], color="#d1495b", lw=2)
        ax.text(x, 0.35, f"W{i+1}", ha="center", fontsize=10)
    ax.text(2.35, 4.25, "同一高度 h，不同宽度 W", ha="center", fontsize=11)
    xs = np.linspace(5.5, 9.2, 150)
    y = 1.0 + 3.1 * (1 - np.exp(-(xs - 5.5) / 1.3))
    ax.plot(xs, y, color="#1d3557", lw=2.5)
    ax.hlines([1.0, 4.1], 5.4, 9.4, colors="#999", linestyles="--", lw=1)
    ax.text(5.25, 1.05, "0", ha="right", va="center", fontsize=11)
    ax.text(5.25, 4.1, "2π", ha="right", va="center", fontsize=11)
    ax.text(7.45, 0.55, "几何尺寸", ha="center", fontsize=11)
    ax.text(5.0, 2.6, "相位 φ", ha="center", fontsize=11, rotation=90)
    ax.text(7.6, 4.55, "单元库覆盖 0 到 2π 后可拼出目标相位", ha="center", fontsize=11)
    save(fig, "basic_propagation_phase_concept.png")


def pb_phase():
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.4)
    ax.axis("off")
    ax.text(5, 5.05, "PB 相位：旋转各向异性单元获得几何相位", ha="center", fontsize=14)
    ax.add_patch(FancyArrowPatch((0.6, 2.6), (2.2, 2.6), arrowstyle="->", mutation_scale=16, lw=2, color="#1d3557"))
    ax.text(1.35, 3.05, "入射圆偏振", ha="center", fontsize=11)
    ax.add_patch(Rectangle((3.2, 1.75), 1.3, 0.45, angle=32, facecolor="#f4a261", edgecolor="#7a3b00", lw=2))
    ax.plot([3.15, 4.65], [2.0, 2.0], color="#999", lw=1, ls="--")
    ax.add_patch(Arc((3.85, 2.0), 1.2, 1.2, theta1=0, theta2=32, color="#d1495b", lw=2))
    ax.text(4.65, 2.42, "θ", fontsize=14, color="#d1495b")
    ax.text(3.85, 1.15, "各向异性纳米鳍", ha="center", fontsize=11)
    ax.add_patch(FancyArrowPatch((5.0, 2.6), (6.55, 2.6), arrowstyle="->", mutation_scale=16, lw=2, color="#1d3557"))
    ax.text(5.75, 3.1, "自旋翻转", ha="center", fontsize=11)
    ax.text(5.75, 2.0, "+ 几何相位", ha="center", fontsize=11, color="#d1495b")
    theta = np.linspace(0, np.pi, 120)
    phi_p = 2 * theta
    phi_m = -2 * theta
    ax.plot(7.1 + theta / np.pi * 2.2, 1.2 + phi_p / (2 * np.pi) * 2.6, color="#d1495b", lw=2.2, label="σ=+1")
    ax.plot(7.1 + theta / np.pi * 2.2, 3.8 + phi_m / (2 * np.pi) * 2.6, color="#457b9d", lw=2.2, label="σ=-1")
    ax.plot([7.1, 9.3], [1.2, 1.2], color="#333", lw=1)
    ax.plot([7.1, 7.1], [1.2, 3.8], color="#333", lw=1)
    ax.text(8.2, 0.65, "旋转角 θ: 0 到 π", ha="center", fontsize=11)
    ax.text(6.75, 2.5, "PB 相位", ha="center", rotation=90, fontsize=11)
    ax.text(8.25, 4.35, "φPB = 2σθ", ha="center", fontsize=12, color="#333")
    ax.legend(loc="center right", frameon=False)
    save(fig, "basic_pb_phase_concept.png")


if __name__ == "__main__":
    metasurface_vs_bulk()
    meta_atom_local_response()
    propagation_phase()
    pb_phase()
