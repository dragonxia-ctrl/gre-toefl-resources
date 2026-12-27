# GRE 数学机经加练

[返回 GRE](../README.md#gre-历年回忆题) · [整数与代数](#整数与代数) · [比较与统计](#比较与统计) · [计数与概率](#计数与概率) · [平面与立体几何](#平面与立体几何) · [逐题来源](quant-extra-sources.csv)

24 题取材于考满分标注为 2025 至 2026 年机经或新题的公开解析页。按考点重写，部分数值、条件和问法已变动。展开看本页练习的解法，原站选项及答案仅对应来源页。题源标注可跨月，不能确认实考日期。

比较题选 A 表示前者大，B 表示后者大，C 表示相等，D 表示现有信息无法确定。其余题按题意填数或选出所有符合条件的项。

## 整数与代数

### M01 · 大数的余数

正整数 $u,v$ 满足 $10^{37}u+v$ 能被 9 整除。求 $u+v+23$ 除以 9 的余数。

<details>
<summary>答案与解法</summary>

**5**　因为 10 除以 9 余 1，乘以任意个 10 不改变除以 9 的余数。所以 $u+v$ 是 9 的倍数，只需计算 $23-18$。

[考满分原页](https://gre.kmf.com/explain/question/d2dxvj-0.html?isFav=0) · 最近标注 2026-01

</details>

### M02 · 质因数的幂

质数 $p,q$ 满足 $p^2q$ 能被 11 整除。多选出一定能被 121 整除的式子。A　$p^2q$　B　$pq^2$　C　$(pq)^2$　D　$p^3q^2$。

<details>
<summary>答案与解法</summary>

**C、D**　至少一个质因数是 11。C、D 都给两个因数各留了至少两个幂次。令 $p=2,q=11$ 可排除 A，交换两数可排除 B。

[考满分原页](https://gre.kmf.com/explain/question/d1tduj-0.html) · 最近标注 2025-07

</details>

### M03 · 分割与计数

从 8 张纸开始，每次把现有的任意一张分成 5 片，碎片可以再分。做了至少两次后，18、20、22、24 中哪些可能是总片数？

<details>
<summary>答案与解法</summary>

**20 和 24**　每次拿走 1 片再放回 5 片，总数增加 4。做 3 次和 4 次分别得到 20 和 24。

[考满分原页](https://gre.kmf.com/explain/question/52dwij-0.html?isFav=0) · 最近标注 2026-09

</details>

### M04 · 连续整数

对所有整数 $n$，使 $n^3-n$ 都能被它整除的最大正整数是多少？

<details>
<summary>答案与解法</summary>

**6**　展开为 $(n-1)n(n+1)$。三个连续整数中必有偶数及 3 的倍数。再代入 $n=2$ 得 6，排除更大的公因数。

[考满分原页](https://gre.kmf.com/explain/question/32c2nj-0.html?isFav=0) · 最近标注 2026-10

</details>

### M05 · 递推式

已知 $a_1=3,a_2=4$，从第三项起 $a_n=2a_{n-1}+a_{n-2}$。从第几项开始超过 100？

<details>
<summary>答案与解法</summary>

**第 6 项**　后四项依次是 11、26、63、152。计算时每次把前一项乘 2，再加上它前面的数。

[考满分原页](https://gre.kmf.com/explain/question/022agj-0.html) · 最近标注 2025-12

</details>

### M06 · 联立方程

实数 $a,b,c$ 满足 $3a+5b=19$ 和 $3c-2b=8$。三数的算术平均数是多少？

<details>
<summary>答案与解法</summary>

**3**　直接相加得 $3(a+b+c)=27$，所以和为 9，均值为 3。无需分别求出三个未知数。

[考满分原页](https://gre.kmf.com/explain/question/e20flj-0.html) · 最近标注 2026-01

</details>

## 比较与统计

### M07 · 比例与正负

给定 $p/q=7/10$。比较 $p$ 与 $q$。

<details>
<summary>答案与解法</summary>

**D**　取 $(7,10)$ 时前者小，取 $(-7,-10)$ 时前者大。比值为正只保证两数同号。

[考满分原页](https://gre.kmf.com/explain/question/a2aq5j-0.html?isFav=0) · 最近标注 2026-03

</details>

### M08 · 平方后的中位数

已知 $-1<x<0<0.4<0.8$。比较 $x,0.4,0.8$ 的中位数与 $x^2,0.16,0.64$ 的中位数。

<details>
<summary>答案与解法</summary>

**D**　原中位数是 0.4。取 $x=-0.2$ 得新中位数 0.16，取 $x=-0.9$ 则得 0.64。平方会改变排序。

[考满分原页](https://gre.kmf.com/explain/question/8221mj-0.html) · 最近标注 2026-12

</details>

### M09 · 均值与离散程度

甲组 4 人的平均用时为 12 分钟，乙组 6 人的平均用时为 18 分钟。比较甲、乙两组用时的标准差。

<details>
<summary>答案与解法</summary>

**D**　令一组所有人都用相同时间，另一组两人分别比均值多用和少用 1 分钟，其余取均值。哪组取常数，哪组的标准差就更小。

[考满分原页](https://gre.kmf.com/explain/question/420hsj-0.html) · 最近标注 2026-03

</details>

### M10 · 绝对离差

四天的访客数每天在 8 至 20 之间，含两端，日均 15 人。四个数与 15 的差的绝对值之和最大是多少？

<details>
<summary>答案与解法</summary>

**20**　高于均值的总量等于低于均值的总量。若至多两天超过均值，总超出量至多为 10。若有三天超过，只剩一天抵消，总超出量至多为 7。用 20、20、10、10 可达到 20 的离差总和。

[考满分原页](https://gre.kmf.com/explain/question/c1zxmj-0.html) · 最近标注 2026-10

</details>

### M11 · 加权平均

每箱重 6 或 15 千克，所有箱子的平均重量为 12 千克。比较重箱个数与 10。

<details>
<summary>答案与解法</summary>

**D**　轻箱每个少 6，重箱每个多 3，重箱数是轻箱数的两倍。轻箱可以有 4、5 或 6 个，因而三种大小关系都能实现。

[考满分原页](https://gre.kmf.com/explain/question/a22hvj-0.html) · 最近标注 2026-11

</details>

### M12 · 平方反比

信号读数满足 $S=kab/d^2$，各量为正。若把 $a$ 变为原来的 2 倍、$b$ 减半、$d$ 减至原来的三分之一，读数是原来的几倍？

<details>
<summary>答案与解法</summary>

**9 倍**　分子两次变化互相抵消。分母缩小到原来的九分之一，读数放大为 9 倍。

[考满分原页](https://gre.kmf.com/explain/question/62aduj-0.html?isFav=0) · 最近标注 2026-09

</details>

## 计数与概率

### M13 · 首尾数字

从 101 至 650 的整数中等概率抽一个数。百位为 2 或 4，且个位为 1、3、5 的概率是多少？

<details>
<summary>答案与解法</summary>

**6/55**　共有 550 个数。两种百位、十种十位、三种个位给出 $2\times10\times3=60$ 种结果。化简 $60/550$。

[考满分原页](https://gre.kmf.com/explain/question/d20juj-0.html?isFav=0) · 最近标注 2026-03

</details>

### M14 · 三集合交集

50 人每人选一门或两门课，甲、乙、丙分别有 35、30、20 人。乙丙都选的人数最少和最多各是多少？

<details>
<summary>答案与解法</summary>

**0 和 15**　乙丙同选者都在未选甲的 15 人中。最小值可让 20 人选甲乙、15 人选甲丙、10 人只选乙、5 人只选丙。最大值可让 15 人选乙丙、15 人选甲乙、5 人选甲丙、15 人只选甲。

[考满分原页](https://gre.kmf.com/explain/index?cid=167983&qid=e1vmwj) · 最近标注 2026-09

</details>

### M15 · 不放回抽取

袋中共有 60 颗红蓝球，两色都有。不放回抽两颗，记颜色不同的概率为 $p$。以下哪些条件单独就能判定 $p<1/2$ 是否成立？A　红球是蓝球的两倍　B　红球数为偶数　C　红蓝各半。

<details>
<summary>答案与解法</summary>

**A、C**　红球有 $r$ 颗时，$p=2r(60-r)/(60\times59)$。A 使分子为 1600，条件成立。C 使分子为 1800，条件不成立，也能作出判断。B 同时允许这两个例子。

[考满分原页](https://gre.kmf.com/explain/index?cid=239336&qid=72p8kj) · 最近标注 2026-08

</details>

### M16 · 两步转移

某装置每秒显示 X 或 Y。下一秒只取决于当前显示。X 保持为 X 的概率为 0.4，Y 保持为 Y 的概率为 0.7。现在显示 X，两秒后仍显示 X 的概率是多少？

<details>
<summary>答案与解法</summary>

**0.34**　两条路径分别是 X→X→X 和 X→Y→X。概率之和为 $0.4^2+0.6\times0.3=0.34$。

[考满分原页](https://gre.kmf.com/explain/question/c1vuaj-0.html) · 最近标注 2026-04

</details>

### M17 · 并集大小

有限集 $R$ 有 5 个元素。$R$ 与 $S$ 的并集比 $R$ 与 $T$ 的并集多 2 个元素。比较 $S$ 的元素数与 $T$ 的元素数加 2。

<details>
<summary>答案与解法</summary>

**D**　取两个不属于 $R$ 的新元素组成 $U$。若 $S=U,T=R$，比较的是 2 与 7。若 $S=R\cup U$ 且 $T$ 为空，比较的是 7 与 2。并集之差只限定新增的部分。

[考满分原页](https://gre.kmf.com/explain/question/42aplj-0.html?isFav=0) · 最近标注 2026-10

</details>

## 平面与立体几何

### M18 · 矩形与中点

矩形 $ABCD$ 的顶点依次排列。点 $E$ 在边 $CD$ 内部，$X$ 是 $AE$ 的中点。比较 $AX$ 与 $CX$。

<details>
<summary>答案与解法</summary>

**B**　设 $A=(0,0),C=(w,h),E=(t,h)$，其中 $0<t<w$。两段的竖直分量绝对值均为 $h/2$，而 $w-t/2>t/2$，所以 $CX$ 更长。

[考满分原页](https://gre.kmf.com/explain/question/d24prj-0.html?isFav=0) · 最近标注 2026-11

</details>

### M19 · 线段分点

四点沿直线依次为 $A,P,Q,B$。若 $AQ/AP=5/3$ 且 $BQ/BP=3/5$，求 $PQ/AB$。

<details>
<summary>答案与解法</summary>

**1/4**　令 $PQ=2$。两条比例分别给出 $AP=3$ 和 $BQ=3$。总长为 8。

[考满分原页](https://gre.kmf.com/explain/question/02arhj-0.html?isFav=0) · 最近标注 2026-10

</details>

### M20 · 直径与内接四边形

一个凸四边形的四个顶点在单位圆上，其中一条边为直径。比较四边形面积与 $\pi/4$。

<details>
<summary>答案与解法</summary>

**D**　把另两个顶点放在同一半圆上，横坐标取 $\pm0.6$，纵坐标均为 0.8，梯形面积为 1.28。让两点沿弧分别靠近直径两端，面积又能任意接近 0。

[考满分原页](https://gre.kmf.com/explain/question/824urj-0.html) · 最近标注 2026-03

</details>

### M21 · 坐标轴切圆

一个圆的圆心在第二象限，圆与两条坐标轴都相切，面积为 $18\pi$。求圆心坐标。

<details>
<summary>答案与解法</summary>

**$(-3\sqrt2,3\sqrt2)$**　半径为 $\sqrt{18}=3\sqrt2$。圆心到两轴的距离均为半径，第二象限的横坐标为负。

[考满分原页](https://gre.kmf.com/explain/question/32at1j-0.html?isFav=0) · 最近标注 2026-07

</details>

### M22 · 圆柱切削

圆柱直径从 12 厘米减至 9 厘米，高度不变。比较剩余体积与切掉的体积。

<details>
<summary>答案与解法</summary>

**A**　体积随直径的平方变化。剩下 $(9/12)^2=9/16$，切掉 $7/16$。

[考满分原页](https://gre.kmf.com/explain/question/a2dguj-0.html?isFav=0) · 最近标注 2026-02

</details>

### M23 · 圆弧与角度

摆臂长 24 厘米，端点沿圆弧移动 28 厘米。转角四舍五入到最接近的整数度是多少？

<details>
<summary>答案与解法</summary>

**67°**　弧长除以半径是弧度。换算成度数为 $(28/24)\times180/\pi=210/\pi$，约为 66.85°。

[考满分原页](https://gre.kmf.com/explain/question/e20ckj-0.html) · 最近标注 2026-10

</details>

### M24 · 矩形面积范围

矩形对角线长 25，短边 $x$ 在 7 至 15 之间，含端点。以下哪些数可以是面积？160、180、250、300、310。

<details>
<summary>答案与解法</summary>

**180、250、300**　面积平方为 $x^2(625-x^2)$。区间内 $x^2$ 小于 $625/2$，所以面积随短边连续增大。两端面积为 $7\times24=168$ 与 $15\times20=300$。

[考满分原页](https://gre.kmf.com/explain/question/b22uzj-0.html) · 最近标注 2025-12

</details>
