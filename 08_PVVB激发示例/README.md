# 术语表与FAQ

## 核心问题

本章把前面设计链条中的关键术语和常见问题放在一起，重点解释 PVVB 反向传播、目标场重建、GA 拟合和验证图应该如何阅读。这里优先使用已有验证图，尤其是 inverse RS 目标/重建结果、GA 拟合强度、Stokes 分布和误差图。

本章不是简单词典，而是围绕一个问题组织：当我们说“PVVB 设计被验证了”，到底验证了什么？至少要区分三层：目标面 inverse RS 是否自洽，超表面面目标场是否能被 GA / 单元库近似实现，以及最终重建的强度、相位、偏振是否接近目标。

## 基本原理

inverse RS 验证首先检查传播链条是否自洽。已有 `linear_pvvb` summary 中记录，目标为 $101\times101$ 采样，forward reconstruction NRMSE 为 $1.22869950\times10^{-15}$，intensity correlation 为 $1.00000000$，说明在理想传播模型下，反传再正传可以几乎完全恢复目标场。

GA surface fitting 验证则更接近实际设计。已有 `linear_pvvb_x_input` summary 中记录，输入偏振为 $x$，总点数 $10201$，完成点数 $10201$，complex NRMSE 为 $0.0642718519$，intensity correlation 为 $0.9932862765$，目标偏振取向 winding 为约 $-1.00818$，拟合结果为约 $-1.00845$。这些数值说明拟合结果在强度相关性和偏振绕转趋势上较接近目标，但仍存在误差。

还要注意 boundary pass 为 `False`，boundary pass ratio 约为 $0.9492$，max singular value 约为 $1.0039$。这提醒学生：验证结果不是“完美通过”，而是接近目标但仍有边界和可实现性问题，需要在报告中如实说明。

## 关键公式

inverse RS 的目标是检查：

$$
\mathbf{E}_{\mathrm{target}}(x,y,z_0)
\xrightarrow{\mathrm{RS}^{-1}}
\mathbf{E}_{\mathrm{surface}}(x,y,0)
\xrightarrow{\mathrm{RS}}
\mathbf{E}_{\mathrm{recon}}(x,y,z_0)
$$

其中，$\mathbf{E}_{\mathrm{target}}$ 是目标 PVVB，$\mathbf{E}_{\mathrm{surface}}$ 是反向传播得到的表面场，$\mathbf{E}_{\mathrm{recon}}$ 是再正向传播后的重建场。

拟合误差可以用归一化均方根误差理解：

$$
\mathrm{NRMSE}
=
\frac{\left\|\mathbf{E}_{\mathrm{fit}}-\mathbf{E}_{\mathrm{target}\right\|_2}}
{\left\|\mathbf{E}_{\mathrm{target}\right\|_2}}
$$

其中，$\mathbf{E}_{\mathrm{fit}}$ 是由 GA / 单元库拟合得到的场，$\mathbf{E}_{\mathrm{target}}$ 是目标场。NRMSE 越小，复振幅误差越小；但还要结合强度、Stokes 参数和偏振方向图一起判断。

## 设计流程

阅读第 8 章结果图时，建议按以下顺序：

第一，先看 inverse RS 的 target 与 recon。如果这一层都不一致，说明传播或采样设置有问题，后续 GA 没有意义。

第二，看 target intensity 与 fitted intensity。强度图可以快速判断环形包络、暗核和亮环位置是否保留。

第三，看 Stokes target 与 Stokes fitted。Stokes 图反映偏振结构，不应只用总强度替代偏振验证。

第四，看 $E_x$ 和 $E_y$ 误差图。误差图能告诉我们问题集中在哪个分量、哪个空间区域。

第五，看 summary 里的 boundary pass、singular value 和 correlation。若这些指标有警告，README 和报告里必须明确写出，不要只展示好看的图。

## 图示建议

![inverse RS 目标强度](../assets/chapter08/inverse_rs_target_intensity.png)

![inverse RS 重建强度](../assets/chapter08/inverse_rs_recon_intensity.png)

这两张图用于说明理想 inverse RS 链条中目标场和重建场的一致性。

![GA 目标强度](../assets/chapter08/ga_target_intensity.png)

![GA 拟合强度](../assets/chapter08/ga_fitted_intensity.png)

这两张图用于比较目标 PVVB 强度和 6DOF GA 拟合后的强度。

![目标 Stokes 分布](../assets/chapter08/ga_stokes_target.png)

![拟合 Stokes 分布](../assets/chapter08/ga_stokes_fitted.png)

这两张图用于比较目标偏振结构和拟合偏振结构。

![Ex 误差图](../assets/chapter08/ga_ex_error.png)

![Ey 误差图](../assets/chapter08/ga_ey_error.png)

误差图用于定位复振幅拟合误差的空间分布。

![z0 面偏振叠加图](../assets/chapter08/z0_polarization_overlay.png)

该图用于帮助学生直观看到反传到超表面面后的偏振结构。

FAQ 简答：

- “inverse RS 通过是否等于器件可实现？”不等于。它只说明传播链条自洽，还要看单元库和 GA 是否能实现表面目标场。
- “强度相关性高是否等于偏振正确？”不等于。PVVB 必须同时检查强度、相位和偏振结构。
- “boundary pass 为 False 是否代表结果不能用？”不一定，但必须作为限制写出，说明仍有局部可实现性或边界约束问题。
- “可以只报告最好看的图吗？”不可以。至少应同时报告目标、拟合、误差和关键数值指标。
