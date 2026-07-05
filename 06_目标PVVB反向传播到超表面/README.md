# 目标PVVB反向传播到超表面

## 核心问题

本章要回答的问题是：如果目标 PVVB 定义在 $z=500\,\mu\mathrm{m}$ 的观察平面，怎样得到 $z=0$ 超表面平面上需要的矢量光场和目标 Jones 矩阵列？

超表面不一定直接放在目标光场所在的平面。很多设计希望在离器件一定距离的位置形成目标光场，例如在 $z=500\,\mu\mathrm{m}$ 的观察面得到 PVVB。此时不能简单把目标面上的 PVVB 直接当成超表面面上的场，因为光从超表面传播到目标面时会发生衍射、相位积累和振幅重分布。

因此，需要先从目标面出发，使用 inverse Rayleigh-Sommerfeld propagation，也就是反向 Rayleigh-Sommerfeld 传播，把目标面光场反向传播到超表面面。反向传播得到的是 $z=0$ 平面上需要的目标矢量场，而不是直接得到 Jones 矩阵。Jones 矩阵列还需要根据固定输入偏振进一步换算。

## 基本原理

正向传播问题是：已知超表面平面 $z=0$ 上的输出光场，计算它传播到 $z=z_0$ 后的结果。反向传播则反过来：已知目标面 $z=z_0$ 上想要的 PVVB，求什么样的 $z=0$ 面场经过传播后能形成它。

在本项目中，$z_0=500\,\mu\mathrm{m}$。如果目标面上的 PVVB 有两个分量 $E_x(x,y,z_0)$ 和 $E_y(x,y,z_0)$，通常需要分别对两个分量做反向传播，得到超表面平面上的 $E_x(x,y,0)$ 和 $E_y(x,y,0)$。这一步只处理光场传播，不处理超表面单元的几何结构。

得到超表面面光场后，再利用第五章的单列 Jones 思想。如果输入为固定 $x$ 偏振，那么目标面场对应 Jones 矩阵第一列；如果输入为固定 $y$ 偏振，则对应第二列。这样，反向传播和 Jones 列设计被连接起来。

## 关键公式

目标面到超表面面的关系可写成：

$$
\mathbf{E}_{\mathrm{target}}(x,y,z_0)
\xrightarrow{\mathrm{RS}^{-1}}
\mathbf{E}_{\mathrm{surface}}(x,y,0)
$$

其中，$\mathbf{E}_{\mathrm{target}}(x,y,z_0)$ 是目标观察面上的 PVVB；$z_0=500\,\mu\mathrm{m}$ 是目标面到超表面的距离；$\mathrm{RS}^{-1}$ 表示反向 Rayleigh-Sommerfeld 传播；$\mathbf{E}_{\mathrm{surface}}(x,y,0)$ 是超表面平面上所需的矢量光场。

超表面面光场写成：

$$
\mathbf{E}_{\mathrm{surface}}(x,y,0)
=
\begin{bmatrix}
E_x(x,y,0)\\
E_y(x,y,0)
\end{bmatrix}
$$

如果入射为 $x$ 偏振：

$$
\begin{bmatrix}
J_{xx}(x,y)\\
J_{yx}(x,y)
\end{bmatrix}
\propto
\begin{bmatrix}
E_x(x,y,0)\\
E_y(x,y,0)
\end{bmatrix}
$$

如果入射为 $y$ 偏振：

$$
\begin{bmatrix}
J_{xy}(x,y)\\
J_{yy}(x,y)
\end{bmatrix}
\propto
\begin{bmatrix}
E_x(x,y,0)\\
E_y(x,y,0)
\end{bmatrix}
$$

这里的 $\propto$ 表示目标 Jones 列与所需表面场成比例。比例因子通常由入射光幅度、整体效率和归一化策略决定。

反向传播后的场可能超过物理可实现范围，因此定义：

$$
s
=
\max_{x,y}
\left\|
\begin{bmatrix}
E_x(x,y,0)\\
E_y(x,y,0)
\end{bmatrix}
\right\|
$$

如果 $s>1$，则需要缩放：

$$
\mathbf{E}_{\mathrm{surface,norm}}(x,y,0)
=
\frac{1}{s}
\mathbf{E}_{\mathrm{surface}}(x,y,0)
$$

超表面不能任意放大光场。归一化会降低整体效率，但可以让目标场落入物理可实现范围，这是工程设计中必须面对的问题。

## 设计流程

第一步，在 $z=z_0$ 目标面定义 PVVB，包括环形强度、螺旋相位和偏振结构。此时得到的是 $\mathbf{E}_{\mathrm{target}}(x,y,z_0)$。

第二步，对 $E_x$ 和 $E_y$ 分量分别做反向 RS 传播，得到 $z=0$ 面上的 $\mathbf{E}_{\mathrm{surface}}(x,y,0)$。这一步需要注意采样窗口、网格间距和传播距离，否则反传场可能出现数值伪影。

第三步，检查反传场幅度。如果最大矢量幅度 $s$ 大于可实现范围，需要整体缩放。缩放不会改变目标偏振结构和相对相位，但会降低效率。

第四步，根据固定输入偏振换算目标 Jones 列。输入为 $x$ 偏振时设计第一列，输入为 $y$ 偏振时设计第二列。最后再到单元库中寻找可以近似实现这些复数目标的超表面单元。

## 图示建议

![inverse RS 反向传播流程](../assets/chapter06/inverse_rs_pipeline.png)

图中展示了从 $z=500\,\mu\mathrm{m}$ 目标 PVVB 平面反向传播到 $z=0$ 超表面平面的基本流程。

![超表面面光场到 Jones 矩阵列](../assets/chapter06/surface_field_to_jones_column.png)

图中展示了表面目标场如何在固定输入偏振条件下转化为 Jones 矩阵第一列或第二列。

![反传场归一化示意](../assets/chapter06/surface_field_normalization.png)

图中说明反向传播得到的幅度可能超过 1，需要整体归一化后再进入可实现的超表面设计流程。

## 备注

本章图片为 Python + matplotlib 自绘教学示意图，没有直接复制论文或网页图片。本章只讲设计链条：目标 PVVB、反向传播、表面矢量场、Jones 列和归一化；具体 RS 算法实现、边界条件和单元匹配误差留到后续实践中处理。
