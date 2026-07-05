# Jones矩阵

## 核心概念

Jones 矩阵描述线性光学元件对偏振态的变换。输入是一个 Jones 向量，输出也是一个 Jones 向量。矩阵中的四个元素告诉我们：输入的 $x$、$y$ 分量分别如何贡献到输出的 $x$、$y$ 分量。

如果一个元件只改变 $x$ 分量和 $y$ 分量各自的振幅或相位，而不把 $x$ 变成 $y$，那么矩阵主要是对角项起作用。若元件能把 $x$ 偏振转换成 $y$ 偏振，或把 $y$ 偏振转换成 $x$ 偏振，就需要关注交叉项。

## 基本原理

Jones 矩阵可以改变振幅、相位和偏振态。例如，偏振器会削弱或阻断某个方向的分量；波片会让两个正交分量产生相位差；更一般的各向异性元件还可能产生交叉偏振转换。

矩阵元 $J_{xx}$ 表示输入 $x$ 分量对输出 $x$ 分量的贡献，$J_{yy}$ 表示输入 $y$ 分量对输出 $y$ 分量的贡献，它们常称为共偏振项。$J_{xy}$ 表示输入 $y$ 分量转换到输出 $x$ 分量，$J_{yx}$ 表示输入 $x$ 分量转换到输出 $y$ 分量，它们是交叉偏振转换项。

## 必要公式

Jones 变换写成：

$$
\mathbf{E}_{\mathrm{out}}
=
\mathbf{J}
\mathbf{E}_{\mathrm{in}}
$$

展开为：

$$
\begin{bmatrix}
E_x^{\mathrm{out}}\\
E_y^{\mathrm{out}}
\end{bmatrix}
=
\begin{bmatrix}
J_{xx} & J_{xy}\\
J_{yx} & J_{yy}
\end{bmatrix}
\begin{bmatrix}
E_x^{\mathrm{in}}\\
E_y^{\mathrm{in}}
\end{bmatrix}
$$

逐项写出就是：

$$
E_x^{\mathrm{out}}=J_{xx}E_x^{\mathrm{in}}+J_{xy}E_y^{\mathrm{in}}
$$

$$
E_y^{\mathrm{out}}=J_{yx}E_x^{\mathrm{in}}+J_{yy}E_y^{\mathrm{in}}
$$

这些公式说明，输出的每个分量都可能由两个输入分量共同决定。

## 图示建议

![Jones 矩阵变换示意图](../assets/chapter02/jones_matrix_transform.png)

图中输入 Jones 向量经过 $2\times2$ Jones 矩阵后变成输出 Jones 向量。讲解时可把蓝色共偏振项和红色交叉偏振项分开说明。

## 备注

Jones 矩阵是本章的核心工具。它把“偏振元件如何作用于光”写成线性代数问题，后续理解空间变化偏振调控时会继续沿用这个形式。
