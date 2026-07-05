# 实践案例

## 核心问题

本章把前面几章的概念串成一个可执行的设计案例：从目标 Jones 响应出发，使用 2x2 supercell 和遗传算法进行反设计，并检查优化结果能否逼近目标 Jones 矩阵。

这里使用的是已有项目结果图，而不是重新绘制概念图。这样做的目的有两个：第一，让学生看到真实优化流程中的输出，而不是只看理想示意；第二，把“单元库、supercell、GA、Jones 拟合”这些概念和实际文件、实际图联系起来。

## 基本原理

一个 2x2 supercell 可以看作由四个 meta-atoms 组成的小块。每个小块内部的单元可以选取不同几何参数，因此它比单个 meta-atom 有更多自由度。对于目标 Jones 矩阵来说，这些自由度可以用来同时调节共偏振项和交叉偏振项。

遗传算法 GA 的作用是从候选单元库中搜索组合。每个候选解可以理解为一个 supercell 排布方案；损失函数衡量该方案产生的 Jones 响应与目标 Jones 矩阵之间的差距。优化过程不断选择、交叉、变异和筛选候选解，直到 loss 下降到可接受范围或达到迭代次数。

本章使用的第一阶段结果包含 identity、diagonal phase、symmetric cross、random passive symmetric 等目标。已有 summary 显示这些目标的 final loss 分别在约 $10^{-3}$ 到 $10^{-2}$ 量级：例如 `symmetric_cross` 为 $1.402364\times10^{-3}$，`identity` 为 $3.348807\times10^{-3}$，`diagonal_phase` 为 $2.150308\times10^{-2}$。这些数值只用于说明已有优化结果的量级，不代表所有目标都同样容易实现。

## TiO2 nanofin 超单元库

![TiO2 nanofin 单元库总览](../assets/chapter07/tiO2_nanofin_library_overview.png)

这张图直接读取已有 DFlat TiO2 nanofin 数据 `Nanofins_TiO2_U350nm_H600nm.mat` 生成。左侧是单个 TiO2 nanofin 超单元的结构示意：周期为 $P=350\,\mathrm{nm}$，高度为 $H=600\,\mathrm{nm}$，平面内几何尺寸由长度 $L$ 和宽度 $W$ 决定。右侧四幅热图分别展示 $x$ 和 $y$ 偏振通道的相位与透射响应，即 $\phi_x(L,W)$、$\phi_y(L,W)$、$A_x(L,W)$ 或透射率、$A_y(L,W)$ 或透射率。相位热图使用统一的 $0$ 到 $2\pi$ 色标，透射热图使用统一色标，便于比较两个偏振通道的差异。

TiO2 nanofin 是各向异性介质超单元。它不是一个各方向都等效的圆柱，而是一个具有长轴和短轴的介质结构。改变 $L$ 和 $W$ 会改变单元内部电磁模式的空间分布，也会改变入射光在单元中感受到的等效折射率和有效传播光程。因此，透射复系数会随几何尺寸变化：

$$
t_x(L,W)=A_x(L,W)e^{i\phi_x(L,W)}
$$

其中，$t_x$ 是 $x$ 偏振入射时的复透射系数，$A_x$ 是对应振幅或透射强度相关量，$\phi_x$ 是透射相位。类似地，

$$
t_y(L,W)=A_y(L,W)e^{i\phi_y(L,W)}
$$

其中，$t_y$、$A_y$ 和 $\phi_y$ 描述 $y$ 偏振通道的响应。由于 nanofin 在两个正交方向上的几何尺寸不同，$x$ 偏振和 $y$ 偏振一般会激发不同的模场分布，看到不同的等效光学响应。因此通常有：

$$
A_x \neq A_y,\qquad \phi_x \neq \phi_y
$$

这正是后续构造 Jones 矩阵和实现偏振调控的物理基础。简单说，几何尺寸 $L,W$ 决定局域模式和等效折射率；等效折射率和模式传播决定透射相位；长宽不相等带来偏振各向异性；偏振各向异性让 $x/y$ 两个通道具有不同振幅和相位响应。


## 关键公式

目标仍然可以写成 Jones 变换：

$$
\mathbf{E}_{\mathrm{out}}
=
\mathbf{J}_{\mathrm{target}}
\mathbf{E}_{\mathrm{in}}
$$

GA 需要最小化目标 Jones 矩阵和候选 supercell 等效 Jones 矩阵之间的误差。一个简化损失可以写成：

$$
\mathcal{L}
=
\left\|
\mathbf{J}_{\mathrm{GA}}
-
\mathbf{J}_{\mathrm{target}}
\right\|_F^2
$$

其中，$\mathbf{J}_{\mathrm{target}}$ 是希望实现的目标 Jones 矩阵，$\mathbf{J}_{\mathrm{GA}}$ 是某个候选 supercell 产生的等效 Jones 矩阵，$\|\cdot\|_F$ 是 Frobenius 范数。这个公式表达的意思是：矩阵中每个复数元素都要尽量接近目标。

## 设计流程

第一步，准备候选单元库。单元库可以来自 DFlat / nanofin 数据、FDTD 扫描或已有数据库，至少要能提供不同结构的振幅与相位响应。

第二步，定义目标 Jones 响应。目标可以是简单 identity、对角相位、交叉偏振转换，也可以是由 PVVB 目标场换算得到的目标 Jones 列或局域 Jones 矩阵。

第三步，构造 2x2 supercell 搜索空间。一个候选解对应四个单元的组合和排布，GA 在这个离散空间中搜索。

第四步，运行 GA 并观察 loss history。如果 loss 很快下降后趋于平台，说明当前库和搜索策略可能已经接近局部最优；如果 loss 下降很慢，可能需要增加种群、代数或改进目标权重。

第五步，查看 Jones compare 和误差图。不能只看 loss 数字，还要看哪些矩阵元素误差大、是否集中在交叉项、是否与奇异值或目标幅度有关。

## 图示建议

![2x2 supercell 优化结果布局](../assets/chapter07/supercell_layout_symmetric_cross.png)

该图来自已有 2x2 supercell GA 单目标结果，展示了 `symmetric_cross` 目标对应的 supercell 布局。

![GA loss history 对比](../assets/chapter07/ga_loss_history_compare.png)

该图展示多个目标在第一阶段 GA 中的 loss 下降过程，可用于讲解不同目标的优化难度。

![目标 Jones 与 GA 拟合结果对比](../assets/chapter07/jones_fit_symmetric_cross.png)

该图展示 `symmetric_cross` 目标的 Jones 矩阵拟合对比，是判断 GA 是否真正拟合目标矩阵的关键图。

![benchmark error 与 singular value 关系](../assets/chapter07/benchmark_error_vs_singular_value.png)

该图来自 medium benchmark，可用于讨论目标矩阵性质与拟合误差之间的关系。

## 备注

本章优先复用了已有结果图，没有重新绘制低质量概念图。原始图片位置如下：

- `supercell_layout_symmetric_cross.png`：`D:\8dofarticle\results\ga_6dof_2x2_single_target\symmetric_cross\supercell_layout.png`
- `ga_loss_history_compare.png`：`D:\8dofarticle\results\ga_6dof_2x2_single_target\stage1_audit\stage1_loss_history_compare.png`
- `jones_fit_symmetric_cross.png`：`D:\8dofarticle\results\ga_6dof_2x2_single_target\stage1_audit\symmetric_cross_jones_compare.png`
- `benchmark_error_vs_singular_value.png`：`D:\8dofarticle\results\ga_6dof_2x2_medium_benchmark\error_vs_singular_value.png`
