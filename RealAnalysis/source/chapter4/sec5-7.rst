§5-7 乘积测度与 Fubini 定理、微分与积分、RS 积分
------------------------------------------------------------------------

.. _ex-4-27:

27. 设 :math:`f(x), g(x)` 分别是定义在集 :math:`X, Y` 上的 :math:`\mu, \nu` 可积函数. 证明

    .. math::
      h(x, y) = f(x) g(y)

    是乘积空间 :math:`X \times Y` 上的可积函数, 且有

    .. math::
      \int_{X \times Y} h ~ \mathrm{d} (\mu \times \nu) = \int_X f ~ \mathrm{d} \mu \int_Y g ~ \mathrm{d} \nu.

.. proof:proof::

   首先, 由于 :math:`f(x), g(x)` 分别是定义在集 :math:`X, Y` 上的 :math:`\mu, \nu` 可积函数, 从而可测,
   所以 :math:`h(x, y) = f(x) g(y)` 是乘积空间 :math:`X \times Y` 上的可测函数.

   接下来, 需要证明 :math:`\int_{X \times Y} h ~ \mathrm{d} (\mu \times \nu) < \infty`.
   这等价于 :math:`\int_{X \times Y} \lvert h \rvert ~ \mathrm{d} (\mu \times \nu) < \infty`.
   由 :ref:`Tonelli 定理 <thm-tonelli>` 知

   .. math::
      \int_{X \times Y} \lvert h \rvert ~ \mathrm{d} (\mu \times \nu)
      & = \int_X \left( \int_Y \lvert h(x, y) \rvert ~ \mathrm{d} \nu \right) ~ \mathrm{d} \mu
        = \int_X \left( \int_Y \lvert f(x) g(y) \rvert ~ \mathrm{d} \nu \right) ~ \mathrm{d} \mu \\
      & = \int_X \lvert f(x) \rvert \left( \int_Y \lvert g(y) \rvert ~ \mathrm{d} \nu \right) ~ \mathrm{d} \mu
        = \int_X \lvert f(x) \rvert ~ \mathrm{d} \mu \int_Y \lvert g(y) \rvert ~ \mathrm{d} \nu < \infty.

   于是 :math:`h(x, y) = f(x) g(y)` 是乘积空间 :math:`X \times Y` 上的可积函数.

   .. note::
      本题结论即为 Fubini-Tonelli 定理的一种特殊情形.

.. _ex-4-28:

28. 设 :math:`(X, \mathscr{R}, \mu), (Y, \mathscr{S}, \nu)` 为对应于勒贝格测度的单位区间这样的测度空间,
    :math:`E` 是 :math:`X \times Y` 中是和下述条件的集: 对每个 :math:`x` 与每个  :math:`y`, :math:`E_x`
    与 :math:`X \setminus E^y` 均为可列集. 证明 :math:`E` 是不可测的.

.. proof:proof::

   假设 :math:`E` 可测, 那么

   .. math::
      1 = m ([0, 1] \times [0, 1]) \geqslant m (E) = \int_{X \times Y} \chi_E ~ \mathrm{d} (\mu \times \nu),

   即 :math:`\chi_E` 是 :math:`E` 上的可积函数, 从而由 Fubini 定理知

   .. math::
         \int_X \nu(E_x) ~ \mathrm{d} \mu
         & = \int_X \left( \int_Y \chi_{E_x} ~ \mathrm{d} \nu \right) ~ \mathrm{d} \mu
           = \int_{X \times Y} \chi_E ~ \mathrm{d} (\mu \times \nu) \\
         & = \int_Y \left( \int_X \chi_{E^y} ~ \mathrm{d} \mu \right) ~ \mathrm{d} \nu = \int_Y \mu (E^y) ~ \mathrm{d} \nu.

   由于对每个 :math:`x` 与每个  :math:`y`, :math:`E_x` 与 :math:`X \setminus E^y` 均为可列集, 而可列集都是零测集,
   所以 :math:`\nu(E_x) = 0`, :math:`\mu(E^y) = m(X) = 1`, 从而有

   .. math::
      \int_X \nu(E_x) ~ \mathrm{d} \mu & = \int_X 0 ~ \mathrm{d} \mu = 0, \\
      \int_Y \mu(E^y) ~ \mathrm{d} \nu & = \int_Y 1 ~ \mathrm{d} \nu = 1,

   这与上式矛盾, 所以 :math:`E` 不可测.

.. _ex-4-29:

29. 设 :math:`\varphi` 为 :math:`\mathbb{R}` 上的一个复值连续映射, 满足

    .. math::
      \varphi(x + y) = \varphi(x) \varphi(y) ~ \text{且} ~ \lvert \varphi(x) \rvert = 1 \quad (x, y \in \mathbb{R}).

    试证: :math:`\varphi(x)` 取 :math:`e^{i \lambda x} ~ (x \in \mathbb{R})` 的形式, :math:`\lambda` 为实参数.

.. proof:proof::

   先证 :math:`\varphi(0) = 1`: 由 :math:`\varphi(0) = \varphi(0 + 0) = \varphi(0)^2` 知
   :math:`\varphi(0) \in \{ 0, 1 \}`, 又 :math:`\lvert \varphi(0) \rvert = 1`, 故 :math:`\varphi(0) = 1`.
   由 :math:`\varphi` 在 :math:`0` 处连续, 可取 :math:`\delta > 0`, 使得 :math:`\lvert t \rvert < \delta`
   时 :math:`\lvert \varphi(t) - 1 \rvert < 1`, 此时 :math:`\operatorname{Re} \varphi(t) > \dfrac{1}{2}`,
   即 :math:`\varphi(t)` 落在单位圆周的右半开弧上. 令

   .. math::
      \theta_0 (t) = \arcsin \big( \operatorname{Im} \varphi(t) \big), \quad \lvert t \rvert < \delta,

   右半开弧上的每个点恰有一个辐角落在 :math:`\left( -\dfrac{\pi}{2}, \dfrac{\pi}{2} \right)` 中, 而对单位圆周上的点
   :math:`z = e^{i \alpha}` (:math:`\alpha \in \left( -\dfrac{\pi}{2}, \dfrac{\pi}{2} \right)`) 有
   :math:`\sin \alpha = \operatorname{Im} z`, 即 :math:`\alpha = \arcsin (\operatorname{Im} z)`, 因此
   :math:`\theta_0 (t)` 就是 :math:`\varphi(t)` 的那个辐角, 即 :math:`\varphi(t) = e^{i \theta_0 (t)}`;
   且 :math:`\theta_0` 是连续的, :math:`\theta_0 (0) = 0`, :math:`\lvert \theta_0 (t) \rvert < \dfrac{\pi}{2}`.

   在这个小邻域内可以建立严格等式 (这是整个证明的关键): 当
   :math:`\lvert x \rvert, \lvert y \rvert, \lvert x + y \rvert < \delta` 时,

   .. math::
      e^{i \theta_0 (x + y)} = \varphi(x + y) = \varphi(x) \varphi(y)
      = e^{i \theta_0 (x)} e^{i \theta_0 (y)} = e^{i \left( \theta_0 (x) + \theta_0 (y) \right)},

   于是 :math:`\theta_0 (x + y) - \theta_0 (x) - \theta_0 (y) \in 2 \pi \mathbb{Z}`. 但另一方面, 由三角不等式,

   .. math::
      \big\lvert \theta_0 (x + y) - \theta_0 (x) - \theta_0 (y) \big\rvert
      \leqslant \lvert \theta_0 (x + y) \rvert + \lvert \theta_0 (x) \rvert + \lvert \theta_0 (y) \rvert
      < \dfrac{3 \pi}{2} < 2 \pi,

   而绝对值小于 :math:`2 \pi` 的数中, :math:`2 \pi` 的整数倍只有 :math:`0`, 故在这个小邻域内
   :math:`\theta_0 (x + y) = \theta_0 (x) + \theta_0 (y)` 严格成立.

   现在把 :math:`\theta_0` 延拓到整个 :math:`\mathbb{R}` 上: 对任意 :math:`x \in \mathbb{R}`, 取
   :math:`n \in \mathbb{N}` 使 :math:`\lvert x / n \rvert < \delta`, 令

   .. math::
      \theta(x) = n \, \theta_0 \left( \dfrac{x}{n} \right).

   这个定义是合理的, 即与 :math:`n` 的选取无关: 设 :math:`m, n` 都满足要求, 则
   :math:`\left\lvert \dfrac{x}{mn} \right\rvert < \delta`, 逐次应用局部可加性 (诸部分和
   :math:`k x / (mn)`, :math:`1 \leqslant k \leqslant m, n`, 的绝对值都不超过 :math:`\lvert x / n \rvert < \delta`,
   故每一步都在许可范围内), 得

   .. math::
      \theta_0 \left( \dfrac{x}{n} \right) = m \, \theta_0 \left( \dfrac{x}{mn} \right), \quad
      \theta_0 \left( \dfrac{x}{m} \right) = n \, \theta_0 \left( \dfrac{x}{mn} \right),

   从而 :math:`n \, \theta_0 \left( \dfrac{x}{n} \right) = m \, \theta_0 \left( \dfrac{x}{m} \right)`.
   此外, 反复应用题设的函数方程知 :math:`\varphi(x) = \varphi \left( \dfrac{x}{n} \right)^n
   = e^{i \theta(x)}`. :math:`\theta` 还是可加的: 取 :math:`n` 使
   :math:`\lvert x / n \rvert, \lvert y / n \rvert, \lvert (x + y) / n \rvert < \delta`, 则

   .. math::
      \theta(x + y) = n \, \theta_0 \left( \dfrac{x}{n} + \dfrac{y}{n} \right)
      = n \, \theta_0 \left( \dfrac{x}{n} \right) + n \, \theta_0 \left( \dfrac{y}{n} \right)
      = \theta(x) + \theta(y).

   又 :math:`\theta(0) = n \, \theta_0 (0) = 0`, 且 :math:`\lvert h \rvert < \delta` 时
   :math:`\theta(h) = \theta_0 (h) \to \theta_0 (0) = 0 ~ (h \to 0)`, 于是对任意 :math:`x`,

   .. math::
      \lim_{h \to 0} \big( \theta(x + h) - \theta(x) \big) = \lim_{h \to 0} \theta(h) = 0,

   即 :math:`\theta` 处处连续. 至此我们构造了一个处处连续的可加实值函数 :math:`\theta`, 且
   :math:`\varphi(x) = e^{i \theta(x)}`, 下面沿用对可加函数的标准论证. 令 :math:`\lambda = \theta(1)`.
   对于 :math:`n \in \mathbb{N}`, 有

   .. math::
      \theta(n) = \theta(\underbrace{1 + \cdots + 1}_{n ~ \text{个}}) = n \theta(1) = n \lambda.

   对于 :math:`-n`, 有 :math:`\theta(-n) = \theta(0) - \theta(n) = - n \lambda`. 由此可知, 对于任意整数 :math:`n \in \mathbb{Z}`,
   有 :math:`\theta(n) = n \lambda`. 对于有理数 :math:`r = \dfrac{m}{n}`, :math:`m, n \in \mathbb{Z}^*`, 有

   .. math::
      \lambda = \theta(1)
      & = \theta \bigg( \underbrace{\dfrac{1}{n} + \cdots + \dfrac{1}{n}}_{n ~ \text{个}} \bigg)
        = n \theta \left( \dfrac{1}{n} \right), \\
      \theta(r)
      & = \theta \bigg( \underbrace{\dfrac{1}{n} + \cdots + \dfrac{1}{n}}_{m ~ \text{个}} \bigg)
        = m \theta \left( \dfrac{1}{n} \right),

   从而 :math:`\theta(r) = \dfrac{m}{n} \lambda = r \lambda`. 对于实数 :math:`x`, 由于有理数集在实数集中稠密,
   所以存在有理数列 :math:`\{ r_n \}`, 使得 :math:`r_n \to x ~ (n \to \infty)`, 从而由 :math:`\theta` 的连续性知

   .. math::
      \theta(x) = \theta \left( \lim_{n \to \infty} r_n \right)
      = \lim_{n \to \infty} \theta(r_n) = \lim_{n \to \infty} r_n \lambda = x \lambda.

   于是 :math:`\varphi(x) = e^{i \theta(x)} = e^{i \lambda x}`, 其中 :math:`\lambda = \theta(1) \in \mathbb{R}`.

   .. note::
      有两处"看似显然"的步骤其实不成立, 这正是本题的易错点. 其一, 由
      :math:`e^{i \theta(x + y)} = e^{i \theta(x)} e^{i \theta(y)}` 只能推出
      :math:`\theta(x + y) - \theta(x) - \theta(y) \in 2 \pi \mathbb{Z}`, 且其中整数一般还随 :math:`x, y`
      变化, 推不出 :math:`\theta(x + y) = \theta(x) + \theta(y)`; 其二, 由
      :math:`2 \big\lvert \sin \frac{\theta(h)}{2} \big\rvert \to 0` 只能推出 :math:`\theta(h)` 与
      :math:`2 \pi \mathbb{Z}` 的距离趋于零 (甚至未必有极限, 更谈不上极限为 :math:`0`), 推不出
      :math:`\theta(h) \to 0`. 根源在于辐角多值: 满足 :math:`\varphi(x) = e^{i \theta(x)}` 的
      :math:`\theta` 不唯一, 任意取定的一个既未必可加, 也未必连续. 例如 :math:`\varphi \equiv 1`
      满足全部题设, 而取

      .. math::
         \theta(x) = \begin{cases} 0, & x \leqslant 0, \\ 2 \pi, & x > 0, \end{cases}

      则处处 :math:`\varphi(x) = e^{i \theta(x)}`, 但 :math:`\theta(1 + 1) = 2 \pi \neq 4 \pi
      = \theta(1) + \theta(1)`, 且 :math:`\theta` 在 :math:`0` 处不连续. 因此必须像正文那样规范地构造辐角.
      另一个常见的做法是完全绕开辐角: 令 :math:`F(x) = \displaystyle \int_0^x \varphi(t) ~ \mathrm{d} t`,
      由 :math:`\varphi(x + s) = \varphi(x) \varphi(s)` 知 :math:`F(x + h) - F(x) = \varphi(x) F(h)`;
      取 :math:`h_0` 使 :math:`F(h_0) \neq 0` (否则由连续函数的变上限积分之可导性知
      :math:`\varphi = F' \equiv 0`, 矛盾), 得

      .. math::
         \varphi(x) = \frac{F(x + h_0) - F(x)}{F(h_0)}

      是 :math:`C^1` 函数, 且 :math:`\varphi'(x) = c \, \varphi(x)`, 其中常数
      :math:`c = \dfrac{\varphi(h_0) - 1}{F(h_0)}`; 由 :math:`\varphi(0) = 1` 解出
      :math:`\varphi(x) = e^{cx}`, 再由 :math:`\lvert \varphi(x) \rvert = e^{\operatorname{Re} c \cdot x}
      = 1` 对一切 :math:`x` 成立知 :math:`\operatorname{Re} c = 0`, 记 :math:`c = i \lambda`, 同样得到
      :math:`\varphi(x) = e^{i \lambda x}`.

.. _ex-4-30:

30. 设 :math:`\theta(x)` 为区间 :math:`[0, 1]` 上的 Cantor 函数, 令 :math:`f(x) = \theta(x) + x`,
    :math:`0 \leqslant x \leqslant 1`; :math:`g = f^{-1}`. 试证:

    (1). 存在可测集 :math:`B` 使 :math:`g^{-1}(B)` 不可测;

    (2). :math:`g^{-1}` 映不可测集为不可测集.

.. proof:proof::

   有如下的互逆的连续一一映射

   .. math::
      [0, 1] \overset{f}{\underset{g}\rightleftarrows} [0, 2]

   (1). 任取 :math:`[0, 1]` 上 Cantor 三分集 :math:`P_0` 的补集 :math:`G_0` 的构成区间 :math:`I = (a, b)`,
   Cantor 函数 :math:`\theta` 在 :math:`I` 上为常值函数, 因此 :math:`f(I) = (a + \theta(a), b + \theta(b))`.
   于是有 :math:`m (f(I)) = b - a = m I`, 且 :math:`f(G_0)` 为构成区间为 :math:`f(I)` 的开集, 从而可测.
   依据测度的可列可加性, 有

   .. math::
      m (f(G_0)) = \sum_{n = 1}^\infty m (f(I_n)) = \sum_{n = 1}^\infty m (I_n) = m (G_0) = 1

   成立, 从而知

   .. math::
      m (f (P_0)) = m ([0, 2]) - m (f (G_0)) = 2 - 1 = 1.

   于是可以从正测度集 :math:`f (P_0)` 中取出不可测集 :math:`B_0`, 并令 :math:`B = g (B_0) = f^{-1} (B_0) \subset P_0`.
   由于 :math:`P_0` 是零测集, 所以它的子集 :math:`B` 也是零测集, 从而是可测集. 而 :math:`g^{-1} (B) = B_0` 不可测.

   (2). 任取 :math:`[0, 1]` 区间内的不可测集 :math:`E`, 假设 :math:`A := g^{-1} (E) = f (E)` 可测. 由于 Cantor 函数 :math:`\theta`
   在 :math:`[0, 1]` 上为增函数, 所以对于任意 :math:`x_1 < x_2 \in [0, 1]`, 有

   .. math::
      f(x_2) - f(x_1) = \theta(x_2) - \theta(x_1) + x_2 - x_1 \geqslant x_2 - x_1 > 0.

   令 :math:`[0, 2] \ni y_i = f(x_i), i = 1, 2`, 则 :math:`x_i = g(y_i) = f^{-1}(y_i)`, 因此上式可写为

   .. math::
      :label: ex-4-30-eq-1

      g(y_2) - g(y_1) \leqslant y_2 - y_1.

   由上式 :eq:`ex-4-30-eq-1` 我们来证明 :math:`g` 将零测集映为零测集. 任取 :math:`[0, 2]` 上的零测集 :math:`M`,
   则对任意 :math:`\varepsilon > 0`, 存在开区间列 :math:`\{ I_n \}` 覆盖 :math:`M`, 且有
   :math:`\displaystyle \sum_{n = 1}^\infty m (I_n) < \varepsilon`. 由上式 :eq:`ex-4-30-eq-1` 知,
   对任意区间 :math:`I_n`, 有 :math:`m (g(I_n)) \leqslant m (I_n)`. 于是有

   .. math::
      m (g(M)) \leqslant m \left( \bigcup_{n = 1}^\infty g(I_n) \right) \leqslant \sum_{n = 1}^\infty m (g(I_n))
      \leqslant \sum_{n = 1}^\infty m (I_n) < \varepsilon.

   由于 :math:`\varepsilon` 的任意性, 所以 :math:`m (g(M)) = 0`, 即 :math:`g` 将零测集映为零测集.

   由假设 :math:`A = g^{-1} (E) = f (E)` 可测, 取 :math:`K \subset A` 为 :math:`A` 的等测核,
   即 :math:`K` 为一个 :math:`F_{\sigma}` 集, 且满足 :math:`m A = m K`. 记

   .. math::
      A = K \cup Z, ~~ \text{其中} ~ Z = A \setminus K ~ \text{为零测集}.

   :math:`A` 在 :math:`g` 下的像满足

   .. math::
      E = g(A) = g(K \cup Z) = g(K) \cup g(Z).

   由于 :math:`f` 为连续映射, 而且 :math:`K` 为 Borel 集 (:math:`F_{\sigma}` 集), 于是 :math:`g(K) = f^{-1}(K)` 也是 Borel 集,
   从而可测. 又由于 :math:`Z` 为零测集, 所以由上面已经证明的结论知 :math:`g(Z)` 也是零测集, 因此 :math:`E` 可测,
   这与 :math:`E` 为不可测集的假设矛盾. 综上所述, :math:`g^{-1}` 映不可测集为不可测集.

   .. note::
      第 (2) 问中用到的关键结论是, 一个满足 Lipschitz 条件的连续映射会将零测集映为零测集. 这里, 一个函数 :math:`g`
      满足 Lipschitz 条件, 是指存在常数 :math:`L > 0`, 使得对任意 :math:`x_1, x_2` 都有

      .. math::
         \lvert g(x_2) - g(x_1) \rvert \leqslant L \lvert x_2 - x_1 \rvert.

      :math:`L` 称为 Lipschitz 常数. 在本题中, 由不等式 :eq:`ex-4-30-eq-1` 可知, :math:`g` 满足 Lipschitz 条件,
      且 Lipschitz 常数 :math:`L = 1`.

.. _ex-4-31:

31. 设 :math:`0 < a_n < 1`, :math:`n \in \mathbb{N}`, 且 :math:`\displaystyle \sum_{n=1}^{\infty} a_n < \infty`.
    令 :math:`\displaystyle b_n = \prod_{k=1}^{n} p_k`, :math:`p_k` 全为偶数. 试证: 当
    :math:`a_n p_n 2^{-n} \to \infty` (:math:`n \to \infty`) 时函数

    .. math::
       f(x) = \prod_{n=1}^{\infty} \left( 1 + a_n \sin b_n \pi x \right)

    为连续且处处不可微的 (林文).

.. proof:solution::

   待写.

.. _ex-4-32:

32. 讨论函数

    .. math::
       f(x) = \sum_{n=0}^{\infty} \dfrac{\left\{ 10^n x \right\}}{10^n}

    的可微性, 其中记号 :math:`\{ y \}` 表示数 :math:`y` 与其最近整数间的距离. 例如,
    :math:`\{ 3.1 \} = 0.1`, :math:`\{ 3.5 \} = 0.5`.

.. proof:solution::

   待写.

.. _ex-4-33:

33. 设在区间 :math:`[0, 1]` 上定义函数 :math:`f(x) = 1 - x^2`, 对 :math:`x \in (0, 1)`;
    :math:`f(0) = 0`, :math:`f(1) = 2`. 求 :math:`f` 的全变差 :math:`\displaystyle \bigvee_0^1 (f)`.

.. proof:solution::

   待写.

.. _ex-4-34:

34. 设 :math:`\{ f_n \}` 为 :math:`[a, b]` 上有界变差函数列, :math:`f_n` 收敛于一有限函数 :math:`f` (当 :math:`n \to \infty`),
    且有 :math:`\displaystyle \bigvee_a^b (f_n) \leqslant K`, :math:`K` 为常数 (:math:`n \in \mathbb{N}`). 证明 :math:`f`
    也是有界变差函数.

.. proof:proof::

   任取区间 :math:`[a, b]` 的一个划分

   .. math::
      \mathscr{P}: ~ a = x_0 < x_1 < \cdots < x_k = b,

   由于 :math:`\displaystyle \bigvee_a^b (f_n) \leqslant K`, 所以对任意 :math:`n \in \mathbb{N}`, 有

   .. math::
      \sum_{i = 1}^k \lvert f_n(x_i) - f_n(x_{i - 1}) \rvert \leqslant K.

   又由于 :math:`\forall ~ x \in [a, b]`, 实数列 :math:`\{ f_n(x) \}_{n \in \mathbb{N}}` 收敛于 :math:`f(x)`,
   所以特别地对 :math:`x_i, i = 0, 1, \cdots, k`, 有 :math:`\{ f_n(x_i) \}_{n \in \mathbb{N}}` 收敛于 :math:`f(x_i)`.
   于是 :math:`\forall ~ \varepsilon > 0`, 存在正整数 :math:`N(\varepsilon, i)`, 使得当 :math:`n > N(\varepsilon, i)` 时, 有

   .. math::
      \lvert f_n(x_i) - f(x_i) \rvert < \dfrac{\varepsilon}{2k}, \quad i = 0, 1, \cdots, k.

   取 :math:`N(\varepsilon, \mathscr{P}) = \max \{ N(\varepsilon, 0), N(\varepsilon, 1), \cdots, N(\varepsilon, k) \}`,
   那么当 :math:`n > N(\varepsilon, \mathscr{P})` 时, 有

   .. math::
      \lvert f_n(x_i) - f(x_i) \rvert < \dfrac{\varepsilon}{2k}, \quad i = 0, 1, \cdots, k.

   考察 :math:`f` 在这个划分上的变差, 有

   .. math::
      \sum_{i = 1}^k \lvert f(x_i) - f(x_{i - 1}) \rvert
      & \leqslant \sum_{i = 1}^k \left( \lvert f(x_i) - f_n(x_i) \rvert
        + \lvert f_n(x_i) - f_n(x_{i - 1}) \rvert + \lvert f_n(x_{i - 1}) - f(x_{i - 1}) \rvert \right) \\
      & \leqslant \sum_{i = 1}^k \dfrac{\varepsilon}{2k}
        + \sum_{i = 1}^k \left( \lvert f_n(x_i) - f_n(x_{i - 1}) \rvert \right) + \sum_{i = 1}^k \dfrac{\varepsilon}{2k} \\
      & \leqslant \varepsilon + K,

   其中 :math:`n` 是任意大于 :math:`N(\varepsilon, \mathscr{P})` 的正整数. 由于 :math:`\varepsilon` 的任意性, 所以有

   .. math::
      \sum_{i = 1}^k \lvert f(x_i) - f(x_{i - 1}) \rvert \leqslant K.

   由于上式对任意划分成立, 所以 :math:`f` 是有界变差函数, 且有 :math:`\displaystyle \bigvee_a^b (f) \leqslant K`.

.. _ex-4-35:

35. 若函数 :math:`f` 在 :math:`[a, b]` 上绝对连续, 且几乎处处存在非负导数, 证明 :math:`f` 为增函数.

.. proof:proof::

   由于函数 :math:`f` 在 :math:`[a, b]` 上绝对连续, 所以存在 :math:`[a, b]` 上可积函数 :math:`g` 使得

   .. math::
      f(x) = f(a) + \int_{[a, x]} g ~ \mathrm{d} m, \quad x \in [a, b],

   并且 :math:`f'(x) = g(x)` 几乎处处成立. 由于函数 :math:`f` 在 :math:`[a, b]` 上几乎处处存在非负导数, 即 :math:`g(x)`
   几乎处处非负, 所以对任意 :math:`x_1 < x_2 \in [a, b]`, 有
   :math:`\displaystyle \int_{[x_1, x_2]} g ~ \mathrm{d} m \geqslant 0`, 从而知

   .. math::
      f(x_2) - f(x_1) = \int_{[x_1, x_2]} g ~ \mathrm{d} m \geqslant 0,

   这就证明了 :math:`f` 是增函数.

.. _ex-4-36:

36. 证明函数 :math:`f(x) = \lvert x \rvert^{1/2} \sin \dfrac{1}{x}`, :math:`f(0) = 0` 在 :math:`x = 0`
    有任意列导数 :math:`\lambda \in [-\infty, \infty]`.

.. proof:solution::

   待写.

.. _ex-4-37:

37. 讨论函数 :math:`f(x) = x^{\alpha} \sin \dfrac{1}{x^{\beta}}` (:math:`0 < x \leqslant 1`;
    :math:`\alpha, \beta > 0`), :math:`f(0) = 0` 的有界变差性与绝对连续性.

.. proof:solution::

   待写.

.. _ex-4-38:

38. 证明 Vitali 引理对有有限测度的无界集成立.

.. proof:proof::

   设 :math:`E \subset \mathbb{R}` 为有有限测度的无界集, :math:`m (E) < \infty`,
   :math:`\mathscr{M}` 为 :math:`E` 的一个由有正测度的闭区间构成的 Vitali 覆盖.
   要证明 :math:`\forall ~ \varepsilon > 0`, 存在有限个互不相交的区间 :math:`d_1, d_2, \cdots, d_n \in \mathscr{M}`,
   使得 :math:`m (E \setminus \bigcup_{i = 1}^n d_i) < \varepsilon`.

   取开集 :math:`G` 使得 :math:`E \subset G`, 且 :math:`m G < \infty`. 可以不妨设 :math:`\mathscr{M}` 中的区间都包含于
   :math:`G` 中. 这是因为 :math:`\forall ~ x \in E \subset G`, :math:`x` 必然属于开集 :math:`G` 的某个构成区间
   :math:`(a, b)`, 而 :math:`\mathscr{M}` 为 :math:`E` 的 Vitali 覆盖, 对于所有的 :math:`x \in E`, 都存在闭区间列
   :math:`\{ d_k \} \subset \mathscr{M}`, 使得 :math:`x \in d_k`, 且 :math:`\displaystyle \lim_{k \to \infty} m (d_k) = 0`.
   于是从某一项开始, :math:`d_k \subset (a, b) \subset G`. 令 :math:`\mathscr{M}'` 为 :math:`\mathscr{M}` 中所有包含于
   :math:`G` 的闭区间构成的子族, 那么 :math:`\mathscr{M}'` 也是 :math:`E` 的 Vitali 覆盖.
   对 :math:`\mathscr{M}'` 证明题设结论, 则该结论对 :math:`\mathscr{M}` 也成立.

   从 :math:`\mathscr{M}` 中任选一个区间 :math:`d_1`, 由数学归纳法依照如下步骤选取区间 :math:`d_2, d_3, \cdots, d_n`:
   假设已经选取了 :math:`d_1, d_2, \cdots, d_k`, 若 :math:`\displaystyle E \subset \bigcup_{i = 1}^k d_i`, 则停止选取; 否则令

   .. math::
      :label: ex-4-38-eq-1

      \mathscr{S}_k = \{ d \in \mathscr{M} ~:~ d \cap \bigcup_{i = 1}^k d_i = \emptyset \},

   那么 :math:`\mathscr{S}_k` 非空, 这是由于任取 :math:`x \in E \setminus \bigcup_{i = 1}^k d_i \neq \emptyset`,
   因为 :math:`\mathscr{M}` 为 :math:`E` 的 Vitali 覆盖, 所以存在足够小的闭区间 :math:`d \in \mathscr{M}`,
   使得 :math:`x \in d`, 且 :math:`\displaystyle d \cap \bigcup_{i = 1}^k d_i = \emptyset`. 令

   .. math::
      :label: ex-4-38-eq-2

      \delta_k = \sup \{ m (d) ~:~ d \in \mathscr{S}_k \},

   那么 :math:`0 < \delta_k \leqslant m (G) < \infty`. 由上确界的定义, 可以从 :math:`\mathscr{S}_k`
   中选取一个闭区间 :math:`d_{k + 1}`, 使得

   .. math::
      :label: ex-4-38-eq-3

      m (d_{k + 1}) > \dfrac{\delta_k}{2}, \quad d_{k + 1} \cap \bigcup_{i = 1}^k d_i = \emptyset.

   由此可得到互不相交的区间序列 :math:`\{ d_k \}`. 由于每一个 :math:`d_k` 都包含于 :math:`G` 中, 由测度的可列可加性以及单调性, 有

   .. math::
      :label: ex-4-38-eq-4

      \sum_{k = 1}^\infty m (d_k) = m \left( \bigcup_{k = 1}^\infty d_k \right) \leqslant m (G) < \infty.

   于是由级数的 Cauchy 收敛准则知 :math:`\forall ~ \varepsilon > 0`, 存在正整数 :math:`n`, 使得

   .. math::
      :label: ex-4-38-eq-5

      \sum_{k = n + 1}^\infty m (d_k) < \dfrac{\varepsilon}{5}.

   令 :math:`\displaystyle B = E \setminus \bigcup_{k = 1}^n d_k`, 下证 :math:`m B < \varepsilon`. 任取 :math:`x \in B`,
   由于 :math:`\displaystyle \bigcup_{k = 1}^n d_k \not\ni x` 为闭集, 所以存在 :math:`\delta > 0`,
   使得 :math:`\displaystyle (x - \delta, x + \delta) \cap \bigcup_{k = 1}^n d_k = \emptyset`.
   又由于 :math:`\mathscr{M}` 为 :math:`E` 的 Vitali 覆盖, 所以存在闭区间 :math:`d(x) \in \mathscr{M}`,
   使得 :math:`x \in d(x) \subset (x - \delta, x + \delta)`. 那么有
   :math:`\displaystyle d(x) \cap \bigcup_{k = 1}^n d_k = \emptyset`, 即 :math:`d(x) \in \mathscr{S}_n`, 从而有

   .. math::
      :label: ex-4-38-eq-6

      m (d(x)) \leqslant \delta_n < 2 m (d_{n + 1}).

   可以断言必然存在 :math:`n_0 (x) > n`, 使得 :math:`d(x) \not \in \mathscr{S}_{n_0 (x)}`, 否则对任意 :math:`k > n`,
   都有 :math:`\mathbb{N} \ni d(x) \in \mathscr{S}_k`, 即有

   .. math::
      :label: ex-4-38-eq-7

      m (d_{k + 1}) > \dfrac{\delta_k}{2}
      = \dfrac{1}{2} \sup \{ m (d) ~:~ d \in \mathscr{S}_k \} \geqslant \dfrac{1}{2} m (d(x)),

   这与级数 :eq:`ex-4-38-eq-4` 的收敛性矛盾. 那么由于 :math:`d(x) \not \in \mathscr{S}_{n_0 (x)}`,
   所以存在 :math:`n_1(x) \in \mathbb{N}`, 使得 :math:`n < n_1(x) \leqslant n_0 (x)`, 且有
   :math:`d(x) \cap d_{n_1(x)} \neq \emptyset`, 以及

   .. math::
      :label: ex-4-38-eq-8

      d(x) \cap d_{k} = \emptyset, k = 1, 2, \cdots, n_1(x) - 1.

   由上式 :eq:`ex-4-38-eq-7`, 以及 :math:`\mathscr{S}_k` 的定义式 :eq:`ex-4-38-eq-1`, :math:`\delta_k`
   的定义式 :eq:`ex-4-38-eq-2`, :math:`d_{k + 1}` 的取法 :eq:`ex-4-38-eq-3`, 有

   .. math::
      :label: ex-4-38-eq-9

      m (d(x)) \leqslant \delta_{n_1(x) - 1} < 2 m (d_{n_1(x)}).

   由于 :math:`d(x) \cap d_{n_1(x)} \neq \emptyset`, 所以将闭区间 :math:`d_{n_1(x)}` 分别往左右两边延伸 :math:`2 m (d_{n_1(x)})`,
   便得到一个闭区间 :math:`d_{n_1(x)}'`, 使得 :math:`x \in d(x) \subset d_{n_1(x)}'`, 且有区间长度关系

   .. math::
      :label: ex-4-38-eq-10

      m (d_{n_1(x)}') = 5 m (d_{n_1(x)}).

   结合式 :eq:`ex-4-38-eq-5`, 有

   .. math::
      :label: ex-4-38-eq-11

      m B \leqslant m \left( \bigcup_{x \in B} d_{n_1(x)}' \right) \leqslant m \left( \bigcup_{k = n + 1}^\infty d_k' \right)
      \leqslant \sum_{k = n + 1}^\infty m (d_k') = 5 \sum_{k = n + 1}^\infty m (d_k) < \varepsilon.

   上式 :eq:`ex-4-38-eq-11` 中 :math:`d_k'` 指的是依照类似于 :eq:`ex-4-38-eq-10` 的方法将闭区间 :math:`d_k`
   分别往左右两边延伸 :math:`2 m (d_k)`, 得到的长度为 :math:`5 m (d_k)` 的闭区间; 第一个不等式成立是由集合的包含关系
   :math:`\displaystyle B \subset \bigcup_{x \in B} d_{n_1(x)}'`; 第二个不等式成立是因为集合 :math:`\{ n_1(x) ~:~ x \in B \}`
   显然是集合 :math:`\{ k \in \mathbb{N} ~:~ k = n + 1, n + 2, \cdots \}` 的子集.

.. _ex-4-39:

39. 试作一增函数, 使它的不连续点处处稠密.

.. proof:solution::

   记 :math:`\mathbb{Q} = \{ r_n \}` 为有理数集, 令

   .. math::
      f(x) = \sum_{r_n < x} 2^{-n}.

   由于级数 :math:`\displaystyle \sum_{n = 1}^\infty 2^{-n}` 收敛, 所以 :math:`f(x)` 是良定义的.

   对任意两个实数 :math:`x_1 < x_2`, 存在有理数 :math:`r_k` 使得 :math:`x_1 < r_k < x_2`, 从而有

   .. math::
      f(x_2) - f(x_1) = \sum_{r_n < x_2} 2^{-n} - \sum_{r_n < x_1} 2^{-n}
      = \sum_{x_1 \leqslant r_n < x_2} 2^{-n} \geqslant 2^{-k} > 0.

   于是 :math:`f(x)` 是增函数.

   任取有理数 :math:`a = r_{n(a)} \in \mathbb{Q}`, 对任意实数 :math:`x > a`, 有

   .. math::
      f(x) - f(a) = \sum_{r_n < x} 2^{-n} - \sum_{r_n < a} 2^{-n} = \sum_{a \leqslant r_n < x} 2^{-n} \geqslant 2^{-n(a)},

   于是有

   .. math::
      \lim_{x \to a^+} \left( f(x) - f(a) \right) \geqslant 2^{-n(a)} > 0.

   由此可知 :math:`f(x)` 在 :math:`a` 处不 (右) 连续. 由于有理数集是稠密的, 所以 :math:`f(x)` 的不连续点处处稠密.

   .. note::
      如果将 :math:`f(x)` 的定义稍作修改, 令

      .. math::
         f(x) = \sum_{r_n \leqslant x} 2^{-n},

      则 :math:`f(x)` 在每个有理数处都不左连续.

.. _ex-4-40:

40. 试作 :math:`[0, 1]` 上的一有界可测函数, 使序列 :math:`f_n(x) = f(x + \alpha_n)` 不几乎处处收敛于 :math:`f(x)`,
    这里 :math:`\{ \alpha_n \}` 是给定的趋于 :math:`0` 的正数列 (:math:`n \to \infty`).

.. proof:solution::

   第一步, 选取参数与子列. 对每个 :math:`k \in \mathbb{N}`, 令 :math:`\varepsilon_k = 2^{-k-2}`,
   :math:`p_k = \varepsilon_k` 以及 :math:`M_k = (k+2) 2^{k+2}`, 那么 :math:`p_k M_k = k+2`, 并且由
   :math:`1 - t < e^{-t} ~ (t > 0)` 以及 :math:`e > 2` 知

   .. math::
      (1 - p_k)^{M_k} < e^{-p_k M_k} = e^{-(k+2)} < 2^{-(k+2)} = \varepsilon_k.

   由于 :math:`\alpha_n > 0` 且 :math:`\alpha_n \to 0`, 可以递推地选出正整数

   .. math::
      k < n_{k,1} < n_{k,2} < \cdots < n_{k,M_k}

   使得

   .. math::
      \varepsilon_k > \alpha_{n_{k,1}} > \alpha_{n_{k,2}} > \cdots > \alpha_{n_{k,M_k}} > 0.

   事实上, 先取 :math:`n_{k,1} > k` 使 :math:`\alpha_{n_{k,1}} < \varepsilon_k`, 再依次取
   :math:`n_{k, j+1} > n_{k, j}` 使 :math:`\alpha_{n_{k, j+1}} < \alpha_{n_{k, j}}` 即可.
   记这 :math:`M_k` 个数的最小间距为

   .. math::
      d_k = \min_{1 \leqslant j < l \leqslant M_k} \left( \alpha_{n_{k,j}} - \alpha_{n_{k,l}} \right) > 0,

   并取正整数 :math:`N_k` 使得 :math:`\dfrac{1}{N_k} < d_k`.

   第二步, 用取平均的办法构造 :math:`E_k`. 将 :math:`[0, 1)` 均分为 :math:`N_k` 个半开小区间

   .. math::
      I_{k, r} = \left[ \frac{r-1}{N_k},\ \frac{r}{N_k} \right), \quad r = 1, 2, \cdots, N_k,

   考虑指标集 :math:`\{ 1, 2, \cdots, N_k \}` 的全部子集 :math:`\Lambda`, 赋予权重

   .. math::
      \mathbb{P} (\Lambda) = p_k^{\lvert \Lambda \rvert} (1 - p_k)^{N_k - \lvert \Lambda \rvert},

   即每个指标 :math:`r` 以概率 :math:`p_k` 独立地选入 :math:`\Lambda`
   (显然 :math:`\sum\limits_{\Lambda} \mathbb{P} (\Lambda) = 1`). 对 :math:`\Lambda` 上的函数
   :math:`g`, 记其加权平均为 :math:`\mathbb{E} [g] = \sum\limits_{\Lambda} \mathbb{P} (\Lambda) g (\Lambda)`.
   对每个 :math:`\Lambda`, 令

   .. math::
      E_k (\Lambda) = \bigcup_{r \in \Lambda} I_{k, r} \subset [0, 1), \qquad
      U_k (\Lambda) = \left[ 0,\ 1 - \alpha_{n_{k,1}} \right) \cap \bigcup_{j=1}^{M_k} \left( E_k (\Lambda) - \alpha_{n_{k,j}} \right),

   其中 :math:`E - \alpha := \{ x : x + \alpha \in E \}`, 即 :math:`x \in U_k (\Lambda)` 当且仅当
   :math:`x \in \left[ 0,\ 1 - \alpha_{n_{k,1}} \right)` 且存在 :math:`j` 使得
   :math:`x + \alpha_{n_{k,j}} \in E_k (\Lambda)`.

   先计算 :math:`m \left( E_k (\Lambda) \right)` 的加权平均. 任取 :math:`x \in [0, 1)`, 它恰属于唯一的小区间
   :math:`I_{k, r(x)}`, 故 :math:`\mathbb{P} \left( x \in E_k (\Lambda) \right)
   = \mathbb{P} \left( r(x) \in \Lambda \right) = p_k`, 由有限和与积分的可交换性, 得

   .. math::
      \mathbb{E} \left[ m \left( E_k (\Lambda) \right) \right]
      = \int_0^1 \mathbb{P} \left( x \in E_k (\Lambda) \right) \mathrm{d} x = p_k = \varepsilon_k.

   再计算 :math:`\left[ 0,\ 1 - \alpha_{n_{k,1}} \right)` 中未被 :math:`U_k (\Lambda)` 覆盖部分的测度的加权平均.
   任取 :math:`x \in \left[ 0,\ 1 - \alpha_{n_{k,1}} \right)`, 则 :math:`M_k` 个点
   :math:`x + \alpha_{n_{k,1}}, \cdots, x + \alpha_{n_{k,M_k}}` 都落在 :math:`(0, 1)` 内, 并且对
   :math:`1 \leqslant j < l \leqslant M_k` 有

   .. math::
      \left( x + \alpha_{n_{k,j}} \right) - \left( x + \alpha_{n_{k,l}} \right)
      = \alpha_{n_{k,j}} - \alpha_{n_{k,l}} \geqslant d_k > \frac{1}{N_k},

   而每个小区间的长度仅为 :math:`\dfrac{1}{N_k}`, 故这 :math:`M_k` 个点两两属于互不相同的小区间, 设为
   :math:`I_{k, r_1}, \cdots, I_{k, r_{M_k}}`. 于是由选取的独立性,

   .. math::
      \mathbb{P} \left( x \notin U_k (\Lambda) \right)
      = \mathbb{P} \left( r_1, \cdots, r_{M_k} \notin \Lambda \right)
      = (1 - p_k)^{M_k} < \varepsilon_k,

   同样交换有限和与积分, 得

   .. math::
      \mathbb{E} \left[ m \left( \left[ 0,\ 1 - \alpha_{n_{k,1}} \right) \setminus U_k (\Lambda) \right) \right]
      = \int_0^{1 - \alpha_{n_{k,1}}} \mathbb{P} \left( x \notin U_k (\Lambda) \right) \mathrm{d} x
      < \varepsilon_k.

   两式相加, 得

   .. math::
      \mathbb{E} \left[ m \left( E_k (\Lambda) \right)
      + m \left( \left[ 0,\ 1 - \alpha_{n_{k,1}} \right) \setminus U_k (\Lambda) \right) \right] < 2 \varepsilon_k,

   由于加权平均严格小于 :math:`2 \varepsilon_k`, 所以至少存在一个具体的子集 :math:`\Lambda_k`, 使得

   .. math::
      m \left( E_k (\Lambda_k) \right)
      + m \left( \left[ 0,\ 1 - \alpha_{n_{k,1}} \right) \setminus U_k (\Lambda_k) \right) < 2 \varepsilon_k.

   以下简记 :math:`E_k = E_k (\Lambda_k)`, :math:`U_k = U_k (\Lambda_k)`, 则有

   .. math::
      m (E_k) < 2 \varepsilon_k = 2^{-k-1}, \qquad
      m \left( [0, 1] \setminus U_k \right) < \alpha_{n_{k,1}} + 2 \varepsilon_k < 3 \varepsilon_k = 3 \cdot 2^{-k-2}.

   第三步, 定义 :math:`f` 并验证. 令

   .. math::
      E = \bigcup_{k=1}^{\infty} E_k \subset [0, 1), \qquad f = \chi_E,

   :math:`f` 在 :math:`[0, 1]` 之外可任意延拓 (比如取 :math:`0`), 这不影响下面的论证, 因为论证中用到的平移点
   都落在 :math:`(0, 1)` 内. 显然 :math:`f` 是 :math:`[0, 1]` 上取值于 :math:`\{ 0, 1 \}` 的有界可测函数.
   一方面,

   .. math::
      m (E) \leqslant \sum_{k=1}^{\infty} m (E_k) < \sum_{k=1}^{\infty} 2^{-k-1} = \frac{1}{2},

   故 :math:`m \left( [0, 1] \setminus E \right) > \dfrac{1}{2}`. 另一方面,

   .. math::
      \sum_{k=1}^{\infty} m \left( [0, 1] \setminus U_k \right)
      < \sum_{k=1}^{\infty} 3 \cdot 2^{-k-2} = \frac{3}{4} < \infty,

   记 :math:`F = \bigcap\limits_{K=1}^{\infty} \bigcup\limits_{k=K}^{\infty} \left( [0, 1] \setminus U_k \right)`,
   则对任意 :math:`K \in \mathbb{N}` 都有

   .. math::
      m (F) \leqslant m \left( \bigcup_{k=K}^{\infty} \left( [0, 1] \setminus U_k \right) \right)
      \leqslant \sum_{k=K}^{\infty} m \left( [0, 1] \setminus U_k \right) \to 0 \quad (K \to \infty),

   故 :math:`m (F) = 0`. 令 :math:`A = \left( [0, 1] \setminus E \right) \setminus F`, 那么

   .. math::
      m (A) \geqslant m \left( [0, 1] \setminus E \right) - m (F) > \frac{1}{2} > 0.

   对任意 :math:`x \in A`: 一方面 :math:`x \notin E`, 故 :math:`f (x) = 0`; 另一方面, :math:`x \notin F`
   意味着存在 :math:`K (x) \in \mathbb{N}`, 使得对每个 :math:`k \geqslant K (x)` 都有 :math:`x \in U_k`,
   从而存在 :math:`j_k \in \{ 1, \cdots, M_k \}` 使得

   .. math::
      x + \alpha_{n_{k, j_k}} \in E_k \subset E,

   即 :math:`f \left( x + \alpha_{n_{k, j_k}} \right) = 1`. 注意 :math:`n_{k, j_k} \geqslant n_{k,1} > k`,
   故当 :math:`k \to \infty` 时 :math:`n_{k, j_k} \to \infty`, 即对任意大的指标 :math:`n` 都有
   :math:`f \left( x + \alpha_n \right) = 1`, 于是

   .. math::
      \varlimsup_{n \to \infty} f \left( x + \alpha_n \right) = 1 \neq 0 = f (x),

   所以 :math:`f_n (x) = f \left( x + \alpha_n \right)` 不收敛于 :math:`f (x)`. 由
   :math:`m (A) > \dfrac{1}{2} > 0` 知序列 :math:`f_n` 不几乎处处收敛于 :math:`f`.

   .. note::
      由于 :math:`f` 在 :math:`\mathbb{R}` 上有界可测 (以 :math:`0` 延拓), 由
      :ref:`本章第 21 题 <ex-4-21>` 的结论知
      :math:`\displaystyle \int_{\mathbb{R}} \lvert f (x + \alpha_n) - f (x) \rvert ~ \mathrm{d} m \to 0`,
      从而对任意 :math:`\varepsilon > 0` 有
      :math:`m \left( \lvert f_n - f \rvert \geqslant \varepsilon \right) \leqslant
      \dfrac{1}{\varepsilon} \int_{\mathbb{R}} \lvert f (x + \alpha_n) - f (x) \rvert ~ \mathrm{d} m \to 0`,
      即 :math:`f_n \to f` 依测度收敛. 由此可知在 :math:`[0, 1]` 上几乎处处有
      :math:`\varliminf\limits_{n \to \infty} f_n = f = 0`: 事实上, 若
      :math:`\varliminf\limits_{n \to \infty} f_n (x) \geqslant c > 0`, 则存在 :math:`N (x)` 使得
      :math:`f_n (x) \geqslant \dfrac{c}{2}` 对所有 :math:`n \geqslant N (x)` 成立, 于是对每个
      :math:`c > 0`,

      .. math::
         m \left( \left\{ x : \varliminf_{n \to \infty} f_n (x) \geqslant c \right\} \right)
         \leqslant \varliminf_{n \to \infty} m \left( \lvert f_n - f \rvert \geqslant \dfrac{c}{2} \right) = 0,

      取 :math:`c = \dfrac{1}{j}`, :math:`j \in \mathbb{N}`, 即知
      :math:`\varliminf\limits_{n \to \infty} f_n = 0` 在 :math:`[0, 1]` 上几乎处处成立. 结合
      :math:`A \ (m A > \dfrac{1}{2})` 上 :math:`\varlimsup\limits_{n \to \infty} f_n = 1` 可知,
      在一个测度大于 :math:`\dfrac{1}{2}` 的集合上 :math:`f_n (x)` 的极限不存在
      (:math:`\varliminf = 0`, :math:`\varlimsup = 1`), 这比题目要求的结论更强.

.. _ex-4-41:

41. 设在 :math:`[0, 1]` 上函数 :math:`f` 可表示成处处收敛的级数

    .. math::
       f(x) = \sum_{n=1}^{\infty} f_n(x),

    其中每个 :math:`f_n` 为非减的奇异函数且 :math:`f(0) \neq f(1)`. 试证 :math:`f` 为奇异函数.

.. proof:solution::

   待写.

.. _ex-4-42:

42. 设 :math:`f(x) = x^{-1/2}`, 对 :math:`0 < x < 1`; :math:`f(x) = 0`, 其余情形. 令

    .. math::
      g(x) = \sum_{n = 1}^\infty 2^{-n} f(x - r_n),

    这里 :math:`\{ r_n \}` 为有理数集. 试证 :math:`g \in L(\mathbb{R})`, :math:`g` 处处不连续且在任一子区间上有无界,
    而 :math:`g^2` 在任一子区间上不可积.

.. proof:proof::

   由非负可测函数列的逐项积分定理, 有

   .. math::
      :label: ex-4-42-eq-1

      \int_{\mathbb{R}} g ~ \mathrm{d} m = \sum_{n = 1}^\infty 2^{-n} \int_{\mathbb{R}} f(x - r_n) ~ \mathrm{d} m
      = \sum_{n = 1}^\infty 2^{-n} \int_{(r_n, r_n + 1)} \dfrac{1}{\sqrt{x - r_n}} ~ \mathrm{d} m.

   对于定义在 :math:`(r_n, r_n + 1)` 上的非负可测函数 :math:`f_n(x) = \dfrac{1}{\sqrt{x - r_n}}`,
   若反常积分 :math:`\displaystyle \int_{r_n}^{r_n + 1} f_n(x) ~ \mathrm{d} x` 收敛, 则 :math:`f_n`
   在 :math:`(r_n, r_n + 1)` 上勒贝格可积, 并且积分值相等, 即

   .. math::
      :label: ex-4-42-eq-2

      \int_{(r_n, r_n + 1)} \dfrac{1}{\sqrt{x - r_n}} ~ \mathrm{d} m = \int_{r_n}^{r_n + 1} f_n(x) ~ \mathrm{d} x
      = 2 \sqrt{x - r_n} \bigg|_{r_n}^{r_n + 1} = 2.

   将式 :eq:`ex-4-42-eq-2` 代入式 :eq:`ex-4-42-eq-1`, 有

   .. math::
      \int_{\mathbb{R}} g ~ \mathrm{d} m
      = \sum_{n = 1}^\infty 2^{-n} \int_{(r_n, r_n + 1)} \dfrac{1}{\sqrt{x - r_n}} ~ \mathrm{d} m
      = \sum_{n = 1}^\infty 2^{-n} \cdot 2 = 1 < \infty,

   于是 :math:`g \in L(\mathbb{R})`. 由于勒贝格可积函数几乎处处有限, 所以 :math:`g` 几乎处处有限, 即正项级数
   :math:`\displaystyle \sum_{n = 1}^\infty 2^{-n} f(x - r_n)` 几乎处处收敛.

   对任意非平凡区间 :math:`(\alpha, \beta)`, 存在有理数 :math:`r_k \in (\alpha, \beta)`. 对于 :math:`r_k`,
   可以在区间 :math:`(\alpha, \beta)` 取到实数列 :math:`\{ x_m \}` 使得 :math:`\displaystyle \lim_{m \to \infty} x_m = r_k`.
   可以不妨设 :math:`x_m - r_k \in (0, 1)` 对所有 :math:`m \in \mathbb{N}` 成立, 从而有

   .. math::
      g(x_m) = \sum_{n = 1}^\infty 2^{-n} f(x_m - r_n) \geqslant 2^{-k} f(x_m - r_k) = 2^{-k} (x_m - r_k)^{-1/2}.

   由此可知

   .. math::
      \lim_{m \to \infty} g(x_m) = \lim_{m \to \infty} 2^{-k} (x_m - r_k)^{-1/2} = \infty,

   即 :math:`g(x)` 在区间 :math:`(\alpha, \beta)` 上无界. 由此也可见, 若 :math:`g(x) < \infty`,
   则 :math:`g` 在点 :math:`x` 处不连续.

   考虑 :math:`g^2` 在任意非平凡开区间 :math:`(\alpha, \beta)` 上的勒贝格积分, 有

   .. math::
      \int_{(\alpha, \beta)} g^2 ~ \mathrm{d} m
      & = \int_{(\alpha, \beta)} \left( \sum_{n = 1}^\infty 2^{-n} f(x - r_n) \right)^2 ~ \mathrm{d} m \\
      & \geqslant \int_{(\alpha, \beta)} \sum_{n = 1}^\infty 4^{-n} f^2(x - r_n) ~ \mathrm{d} m \\
      & \geqslant 4^{-k} \int_{(\alpha, \beta)} f^2(x - r_k) ~ \mathrm{d} m \\
      & = 4^{-k} \int_{(r_k, \beta_0)} \dfrac{1}{x - r_k} ~ \mathrm{d} m,

   其中 :math:`\beta_0 = \min\{r_k + 1, \beta\}`. 由于 :math:`(r_k, \beta_0)` 上的非负可测函数
   :math:`\displaystyle \dfrac{1}{x - r_k}` 的反常积分发散:

   .. math::
      \int_{r_k}^{\beta_0} \dfrac{1}{x - r_k} ~ \mathrm{d} x = \ln (x - r_k) \bigg|_{r_k}^{\beta_0} = \infty,

   所以 :math:`\displaystyle \int_{(\alpha, \beta)} g^2 ~ \mathrm{d} m = \infty`, 即 :math:`g^2` 在区间
   :math:`(\alpha, \beta)` 上不可积.
