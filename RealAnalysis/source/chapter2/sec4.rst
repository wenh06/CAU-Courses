§4 关于测度的几点评注
------------------------------------------

.. _ex-2-24:

24. 设 :math:`E` 是一维有界集, :math:`I_1, I_2, \dots` 是任意区间集列 (可以相交), 其并覆盖 :math:`E`, 试证

    .. math::
      m^*(E) = \inf\limits_{\cup I_k \supset E} \sum\limits_{k=1}^\infty m I_k.

    对于二维情形如何?

.. proof:proof::

   在一维有界集的情况, :math:`E` 的外测度定义为

   .. math::
      m^* E = \inf_{G \supset E} m G = \inf_{\cup J_k = G \supset E} \sum_k m J_k
         \geqslant \inf_{\cup I_k \supset E} \sum_k m I_k,

   其中 :math:`G` 为包含 :math:`E` 的开集, :math:`m G = \sum\limits_{k} m J_k` 为 :math:`G` 的测度,
   :math:`G = \bigcup\limits_k J_k` 为 :math:`G` 的结构表示.
   最后的不等式成立是因为结构表示 :math:`\{J_k\}` 是任意区间集列 :math:`\{I_k\}` 的特例.

   另一方面, 由于外测度的次可加性, 对所有覆盖 :math:`E` 的区间集列 :math:`\{I_k\}` 有

   .. math::
      m^* E \leqslant \sum\limits_{k=1}^\infty m^* I_k = \sum\limits_{k=1}^\infty m I_k,

   从而有

   .. math::
      m^* E \leqslant \inf_{\cup I_k \supset E} \sum\limits_{k=1}^\infty m I_k.

   综上, 有

   .. math::
      m^* E = \inf_{\cup I_k \supset E} \sum\limits_{k=1}^\infty m I_k.

   对于二维 (或更高维) 情形, 相应的等式仍然成立, 只需将区间集列改为矩体集列, 即
   :math:`m^* (E) = \inf\limits_{\cup I_k \supset E} \sum\limits_{k=1}^\infty m I_k`
   (:math:`I_k` 为 :math:`\mathbb{R}^n` 中的矩体), 证明与一维完全平行:
   先对包含 :math:`E` 的开集作结构表示, 再用外测度的次可加性.

.. _ex-2-25:

25. 设 :math:`Q` 是 :math:`\mathbb{R}^2` 中的单位正方形 :math:`[0,1;0,1]`, :math:`\{E_n\}_{n \in \mathbb{N}}`
    是 :math:`Q` 中的可测集列, 且数列 :math:`\{m E_n \}_{n \in \mathbb{N}}` 有聚点 :math:`1`, 证明存在子列
    :math:`\{E_{n_k}\}_{k \in \mathbb{N}}` 使 :math:`m \left( \bigcap\limits_{k=1}^\infty E_{n_k} \right) > 0`.

.. proof:proof::

   由于数列 :math:`\{m E_n \}_{n \in \mathbb{N}}` 有聚点 :math:`1`, 那么存在子列 :math:`\{E_{n_k}\}_{k \in \mathbb{N}}`
   使得 :math:`\lim\limits_{k \to \infty} m E_{n_k} = 1`. 令基本集为单位正方形 :math:`[0,1;0,1]`,
   那么有 :math:`\lim\limits_{k \to \infty} m \mathscr{C} E_{n_k} = 0`. 那么对任意的 :math:`\varepsilon > 0`,
   可以选出 :math:`\{E_{n_k}\}_{k \in \mathbb{N}}` 的子列 :math:`\{E_{n_{k_i}}\}_{i \in \mathbb{N}}` 使得

   .. math::
      m \mathscr{C} E_{n_{k_i}} < \frac{\varepsilon}{2^i}, \quad i \in \mathbb{N}.

   那么有

   .. math::
      m \left( \bigcap_{i = 1}^{\infty} E_{n_{k_i}} \right)
      = 1 - m \left( \bigcup_{i = 1}^{\infty} \mathscr{C} E_{n_{k_i}} \right)
      \geqslant 1 - \sum_{i = 1}^{\infty} m \mathscr{C} E_{n_{k_i}} \geqslant 1 - \varepsilon.

   :math:`\varepsilon` 足够小的时候 (比如 :math:`\varepsilon < 1`), 有
   :math:`m \left( \bigcap\limits_{i=1}^\infty E_{n_{k_i}} \right) > 0`.
   所以, 子列 :math:`\{E_{n_{k_i}}\}_{i \in \mathbb{N}}` 即是题目所求.

.. _ex-2-26:

26. 设 :math:`\mathscr{S}` 表示 :math:`\mathbb{R}^2` 中由一切有限个圆的并所成的集类, :math:`Q` 为
    单位正方形. 若令

    .. math::
      \mu Q = \inf_{S \supset Q} \{ \lambda S : S \in \mathscr{S} \}, \quad
      \mu' Q = \sup_{S \subset Q} \{ \lambda S : S \in \mathscr{S} \},

    这里 :math:`\lambda S` 表示 :math:`S` 中那些有限个圆的面积的和. 问 :math:`\mu Q = 1`,
    :math:`\mu' Q = 1` 二式是否成立?

.. proof:solution::

   待写

.. _ex-2-27:

27. 设 :math:`E` 是 :math:`\mathbb{R}` 中的可测集, 证明 :math:`D(E) = \left\{ (x,y) \in \mathbb{R}^2 : x-y \in E \right\}`
    是 :math:`\mathbb{R}^2` 中的可测集.

.. proof:proof::

   由于 :math:`E` 是 :math:`\mathbb{R}` 中的可测集, 那么存在一个 :math:`F_{\sigma}` 集 :math:`F`, 即 :math:`E` 的等测核,
   使得 :math:`F \subset E` 且 :math:`m F = m E`. 记 :math:`Z = E \setminus F`, 那么 :math:`Z` 是零测集, 且

   .. math::
      E = F \cup Z

   为一个 Borel 集与零测集的不交并. 令

   .. math::
      f: \mathbb{R}^2 \to \mathbb{R}, \quad f(x, y) = x - y,

   那么 :math:`f` 是一个线性映射, 从而是连续的. 由于 :math:`F` 是 :math:`F_{\sigma}` 集, 可写
   :math:`F = \bigcup\limits_{m=1}^{\infty} F_m`, 其中诸 :math:`F_m` 为闭集; 由 :math:`f` 连续,
   每个 :math:`f^{-1} (F_m)` 都是 :math:`\mathbb{R}^2` 中的闭集, 从而
   :math:`f^{-1} (F) = \bigcup\limits_{m=1}^{\infty} f^{-1} (F_m)` 是 :math:`\mathbb{R}^2` 中的
   :math:`F_{\sigma}` 集, 特别地是 Borel 集. 由于 :math:`D(E) = f^{-1} (E) = f^{-1} (F) \cup f^{-1} (Z)`,
   其中 :math:`f^{-1} (F)` 为 :math:`\mathbb{R}^2` 中的 Borel 集, 只要证明 :math:`f^{-1} (Z)` 为
   :math:`\mathbb{R}^2` 中的零测集, 即有 :math:`D(E)` 为 :math:`\mathbb{R}^2` 中的可测集.

   下证 :math:`f^{-1} (Z)` 为 :math:`\mathbb{R}^2` 中的零测集. 事实上, :math:`f` 可以视为如下两个映射的复合:

   .. math::
      & T: \mathbb{R}^2 \to \mathbb{R}^2, \quad T(x, y) = (x - y, y), \\
      & \operatorname{pr}_1: \mathbb{R}^2 \to \mathbb{R}, \quad \operatorname{pr}_1 (x, y) = x,

   即 :math:`f = \operatorname{pr}_1 \circ T`. 由于 :math:`T` 是一个非奇异线性变换, 对任意 :math:`A \subset \mathbb{R}^2` 有
   (这个结论参见 :ref:`本节第 32 题 <ex-2-32>`)

   .. math::
      m^* (T^{-1}(A)) = \lvert \det T^{-1} \rvert m^* A,

   所以只要证明 :math:`\operatorname{pr}_1^{-1} (Z)` 为 :math:`\mathbb{R}^2` 中的零测集即可. 事实上任取
   :math:`\varepsilon > 0`, 有

   .. math::
      \operatorname{pr}_1^{-1} (Z) = \{ (x, y) \in \mathbb{R}^2 : x \in Z \}
      = Z \times \mathbb{R} \subset \bigcup_{k = 1}^{\infty} G_k \times (-k, k),

   其中 :math:`Z \subset G_k \subset \mathbb{R}` 是开集, 且 :math:`m G_k < \dfrac{\varepsilon}{k \cdot 2^{k+1}}`.
   这样的 :math:`G_k` 总可以取到, 因为 :math:`Z` 是零测集. 那么有

   .. math::
      m^* \left( \operatorname{pr}_1^{-1} (Z) \right) \leqslant \sum_{k = 1}^{\infty} m^* \left( G_k \times (-k, k) \right)
      = \sum_{k = 1}^{\infty} m G_k \cdot 2k < \sum_{k = 1}^{\infty} \frac{\varepsilon}{k \cdot 2^{k+1}} \cdot 2k
      = \varepsilon.

   由于 :math:`\varepsilon` 是任意的正数, 所以 :math:`\operatorname{pr}_1^{-1} (Z)` 为 :math:`\mathbb{R}^2` 中的零测集.

   综上所述,

   .. math::
      D(E) = f^{-1} (F) \cup f^{-1} (Z) = f^{-1} (F) \cup T^{-1} (\operatorname{pr}_1^{-1} (Z))

   为 :math:`\mathbb{R}^2` 中的可测集.

   .. note::
      可以利用一般性的结论: 设 :math:`f: \mathbb{R}^n \to \mathbb{R}` 可测, :math:`T: \mathbb{R}^n \to \mathbb{R}^n`
      为非奇异线性变换, 那么
      :math:`f \circ T` 为可测函数. 那么这题就归结为证明 :math:`\operatorname{pr}_1: \mathbb{R}^2 \to \mathbb{R}` 为可测函数,
      以及在映射 :math:`\operatorname{pr}_1` 下, 零测集的原像仍为零测集.

   .. note::
      关于 :math:`f^{-1} (F)` 为 :math:`\mathbb{R}^2` 中的 Borel 集, 也可以从
      :ref:`本节第 35 题 <ex-2-35>` 出发: 由第 35 题 (2) 知, 使 :math:`f^{-1} (B)` 为
      :math:`\mathbb{R}^2` 中的 Borel 集的那些 :math:`B \subset \mathbb{R}` 构成
      :math:`\mathbb{R}` 中的 :math:`\sigma` 代数; 又 :math:`f` 连续, :math:`\mathbb{R}` 的开集在
      :math:`f` 下的原像是开集, 因而是 :math:`\mathbb{R}^2` 中的 Borel 集, 故这个
      :math:`\sigma` 代数包含 :math:`\mathbb{R}` 的全体开集, 进而包含全体 Borel 集.
      特别地, 对 Borel 集 :math:`F`, :math:`f^{-1} (F)` 是 :math:`\mathbb{R}^2` 中的 Borel 集.

.. _ex-2-28:

28. 设 :math:`A` 为一维可测集且 :math:`m A > 0`, 证明 :math:`A` 存在不可测子集.

.. proof:proof::

   令 :math:`E_n` 为 :ref:`本章第 15 题 <ex-2-15>` 中的集列, 每个 :math:`E_n \subset [0, 1)` 都不可测, 两两互不相交,
   并且 :math:`\displaystyle \bigcup_{n=1}^{\infty} E_n = [0, 1)`. 对 :math:`n \in \mathbb{N}`, :math:`k \in \mathbb{Z}`, 令

   .. math::
      E_{n, k} = E_n + k = \{ x + k ~ : ~ x \in E_n \},

   那么 :math:`E_{n, k}` 也是不可测集, 两两互不相交, 且
   :math:`\displaystyle \bigcup_{n \in \mathbb{N}, k \in \mathbb{Z}} E_{n, k} = \mathbb{R}`.
   令 :math:`A_{n, k} = A \cap E_{n, k}`, 那么 :math:`A_{n, k}` 两两互不相交, 且
   :math:`\displaystyle \bigcup_{n \in \mathbb{N}, k \in \mathbb{Z}} A_{n, k} = A`.

   由于 :math:`m A > 0`, 那么至少存在一个 :math:`n_0 \in \mathbb{N}`, :math:`k_0 \in \mathbb{Z}`,
   使得 :math:`m A_{n_0, k_0} > 0`. 记 :math:`\{ r_n \}_{n \in \mathbb{N}}` 为
   :math:`\mathbb{Q} \cap [0, 1)` 的一个枚举. 对每个 :math:`n \in \mathbb{N}`, 令

   .. math::
      B_n = \left( A_{n_0, k_0} - k_0 + r_n \bmod 1 \right) + k_0
      = \{ x + k_0 ~ : ~ x \in A_{n_0, k_0} - k_0 + r_n \bmod 1 \},

   其中 ":math:`\bmod 1`" 表示减去不超过自身的最大整数, 使结果落在 :math:`[0, 1)` 中. 那么
   :math:`B_n` 是可测集 (由可测集 :math:`A_{n_0, k_0} - k_0` 经平移与 :math:`\bmod 1` 得到, 而
   :math:`\bmod 1` 是逐段平移), 且 :math:`m B_n = m A_{n_0, k_0} > 0`, :math:`B_n \subset [k_0, k_0+1)`.
   又 :math:`B_n \subset \left( E_{n_0, k_0} + r_n \bmod 1 \right) + k_0 = E_{a(n)} + k_0 = E_{a(n), k_0}`,
   其中 :math:`r_{a(n)} \equiv r_{n_0} + r_n \pmod 1`; 由 :math:`\{ r_n \}` 两两不同知 :math:`a` 是单射, 而
   :math:`E_{n, k_0}` 两两互不相交, 故 :math:`B_n` 两两互不相交. 于是由测度的 :math:`\sigma`-可加性知

   .. math::
      1 = m [k_0, k_0 + 1) \geqslant \sum_{n \in \mathbb{N}} m B_n
      = \sum_{n \in \mathbb{N}} m A_{n_0, k_0} = \infty,

   矛盾. 所以至少存在一个 :math:`n_0 \in \mathbb{N}`, :math:`k_0 \in \mathbb{Z}`, 使得
   :math:`A_{n_0, k_0}` 不可测.

.. _ex-2-29:

29. 设 :math:`E` 为 :math:`(0, 1)` 中正测度子集且存在常数 :math:`c > 0` 使对 :math:`(0, 1)` 中的变动区间 :math:`I` 有
    :math:`\lim\limits_{m I \to 0} m(E \cap I) / m I = c`, 证明 :math:`m E = 1`.

.. proof:proof::

   首先, 由于 :math:`E \cap I \subset I`, 所以有 :math:`m(E \cap I) \leqslant m I`, 从而有
   :math:`m(E \cap I) / m I \leqslant 1`. 由此可知必须有 :math:`c \leqslant 1`.

   由于 :math:`\lim\limits_{m I \to 0} m(E \cap I) / m I = c`, 那么任取 :math:`0 < c' < c`, 存在 :math:`\delta > 0`,
   使得当 :math:`m I < \delta` 时有 :math:`m(E \cap I) / m I > c'`, 即

   .. math::
      :label: ex-2-29-eq-1

      m(E \cap I) > c' m I.

   假设 :math:`m E < 1`, 那么 :math:`m \mathscr{C} E > 0`,
   即 :math:`\mathscr{C} E` 是具有正测度的可测集. 根据课本第二章 :math:`\S 4` 的引理
   (正测度集 :math:`F` 与 :math:`\alpha \in (0, 1)`, 必存在开区间 :math:`J` 使 :math:`m (F \cap J) > \alpha m J`),
   取 :math:`F = \mathscr{C} E`, :math:`\alpha = 1 - \dfrac{c'}{2} \in (0, 1)`,
   则存在开区间 :math:`J \subset (0, 1)`, 使得

   .. math::
      :label: ex-2-29-eq-2

      m \left( \mathscr{C} E \cap J \right) > \alpha m J = \left( 1 - \frac{c'}{2} \right) m J.

   可以假设 :math:`m J < \delta`, 否则可以将 :math:`J` 平均分割成若干个长度小于 :math:`\delta` 的开区间 (有限个区间端点对测度不影响),
   那么其中至少有一个开区间 :math:`J'` 满足 :math:`m \left( \mathscr{C} E \cap J' \right) > \alpha m J'`,
   否则上述不等式不成立. 那么由式 :eq:`ex-2-29-eq-1` 知

   .. math::
      :label: ex-2-29-eq-3

      m \left( E \cap J \right) > c' m J.

   式 :eq:`ex-2-29-eq-3` 与式 :eq:`ex-2-29-eq-2` 相加, 有

   .. math::
      m J = m \left( \mathscr{C} E \cap J \right) + m \left( E \cap J \right)
      > \left( 1 - \frac{c'}{2} \right) m J + c' m J = \left( 1 + \frac{c'}{2} \right) m J,

   从而有 :math:`c' m J < 0`, 矛盾. 所以必须有 :math:`m E = 1`.

.. _ex-2-30:

30. 设 :math:`\{E_n\}_{n \in \mathbb{N}}` 为 :math:`\mathbb{R}` 中互不相交的集列, 满足条件
    :math:`m^* \left( \bigcup\limits_{n=1}^\infty E_n \right) < \sum\limits_{n=1}^\infty m^* (E_n)`,
    证明存在最小的自然数 :math:`N` 使得 :math:`m^* \left( \bigcup\limits_{n=1}^N E_n \right) < \sum\limits_{n=1}^N m^* (E_n)`,
    并且此时 :math:`E_N` 是不可测的.

.. proof:proof::

   对所有 :math:`n \in \mathbb{N}`, 令 :math:`\displaystyle A_n = \bigcup_{k=1}^{n} E_k`, 那么
   :math:`\{A_n\}_{n \in \mathbb{N}}` 形成了一个渐张集列, 且有
   :math:`\displaystyle \bigcup_{n=1}^{\infty} A_n = \bigcup_{n=1}^{\infty} E_n`.
   由 :ref:`本章第 3 节第 14 题 <ex-2-14>` 有

   .. math::
      :label: ex-2-30-eq-1

      m^* \left( \bigcup_{n=1}^{\infty} E_n \right) = m^* \left( \bigcup_{n=1}^{\infty} A_n \right)
      = \lim_{n \to \infty} m^* A_n = \lim_{n \to \infty} m^* \left( \bigcup_{k=1}^{n} E_k \right).

   假设对所有自然数 :math:`n`, 有 :math:`m^* \left( \bigcup\limits_{k=1}^n E_k \right) = \sum\limits_{k=1}^n m^* E_k`,
   对此式两边同时取极限 :math:`n \to \infty`, 有

   .. math::
      :label: ex-2-30-eq-2

      \lim_{n \to \infty} m^* \left( \bigcup_{k=1}^{n} E_k \right)
      = \lim_{n \to \infty} \sum_{k=1}^{n} m^* E_k = \sum_{n=1}^{\infty} m^* E_n.

   式 :eq:`ex-2-30-eq-1` 与式 :eq:`ex-2-30-eq-2` 结合即得

   .. math::
      m^* \left( \bigcup_{n=1}^{\infty} E_n \right) = \sum_{n=1}^{\infty} m^* E_n,

   这与题设已知的 :math:`m^* \left( \bigcup\limits_{n=1}^\infty E_n \right) < \sum\limits_{n=1}^\infty m^* E_n` 矛盾.
   所以存在 (最小的) 自然数 :math:`N \geqslant 2` 使得

   .. math::
      m^* \left( \bigcup\limits_{n=1}^N E_n \right) < \sum\limits_{n=1}^N m^* E_n.

   假设 :math:`E_N` 是可测的, 那么由 Carathéodory 定理, 取 :math:`\displaystyle A_N = \bigcup_{k=1}^{N} E_k` 为测试集,
   再注意到 :math:`E_1, \dots, E_N` 互不相交, 有

   .. math::
      \sum_{n=1}^{N} m^* E_n > m^* A_N & = m^* \left( A_N \cap E_N \right) + m^* \left( A_N \cap \mathscr{C} E_N \right) \\
      & = m^* E_N + m^* A_{N-1}.

   上式两边同时消去 :math:`m^* E_{N}`, 有

   .. math::
      m^* \left( \bigcup\limits_{n=1}^{N-1} E_n \right) = m^* A_{N-1} < \sum\limits_{n=1}^{N-1} m^* E_n,

   这与 :math:`N` 的最小性矛盾. 所以 :math:`E_N` 是不可测的.

.. _ex-2-31:

31. 设 :math:`m` 表示 :math:`\mathbb{R}` 中外测度限制在博雷尔集上的测度, :math:`a, b` 为实数, 集合
    :math:`E` 的 :math:`T` 变换定义为 :math:`T(E) = \{ ax + b : x \in E \}`, 试证对每个博雷尔集
    :math:`E` 有 :math:`m T(E) = | a | m E`.

.. proof:proof::

   待写

.. _ex-2-32:

32. 设 :math:`T` 是 :math:`\mathbb{R}^n` 上的非奇异线性变换, 证明对任一 :math:`E \subset \mathbb{R}^n` 有

    .. math::
      m^* (T(E)) = \lvert \det T \rvert m^* E.

.. proof:proof::

   由于非奇异线性变换都可以表示为以下三类变换的复合:

   1. 某两个分量的交换: :math:`T(x_1, \dots, x_i, \dots, x_j, \dots, x_n) = (x_1, \dots, x_j, \dots, x_i, \dots, x_n)`;

   2. 某个分量的伸缩: :math:`T(x_1, \dots, x_i, \dots, x_n) = (x_1, \dots, c x_i, \dots, x_n)`, 其中 :math:`c \ne 0`;

   3. 某个分量乘以常数加到另一个分量上:
      :math:`T(x_1, \dots, x_i, \dots, x_j, \dots, x_n) = (x_1, \dots, x_i + c x_j, \dots, x_j, \dots, x_n)`.

   而又有 :math:`\det \left( T_k \circ \cdots \circ T_1 \right) = \det T_k \cdots \det T_1`, 所以只要证明对于上述三种变换, 结论成立即可.

   :math:`\mathbb{R}^n` 中点集外测度的定义为该点集的 :math:`L`-覆盖的体积和的下确界, :math:`L`-覆盖由可数多个半开闭矩体构成,
   因此只要对半开闭矩体的变换证明结论成立即可. 任取一个半开闭矩体 :math:`I = [a_1, b_1) \times \cdots \times [a_n, b_n)`,
   :math:`m I = (b_1 - a_1) \cdots (b_n - a_n)`.

   对于第一类变换,
   :math:`T(I) = [a_1, b_1) \times \cdots \times [a_j, b_j) \times \cdots \times [a_i, b_i) \times \cdots \times [a_n, b_n)`,
   :math:`\det T = -1`, 有

   .. math::
      m T(I) = (b_1 - a_1) \cdots (b_j - a_j) \cdots (b_i - a_i) \cdots (b_n - a_n) = m I = \lvert \det T \rvert m I.

   对于第二类变换, 若 :math:`c > 0`, 则
   :math:`T(I) = [a_1, b_1) \times \cdots \times [c a_i, c b_i) \times \cdots \times [a_n, b_n)`,
   :math:`\det T = c`, 若 :math:`c < 0`, 则
   :math:`T(I) = [a_1, b_1) \times \cdots \times [c b_i, c a_i) \times \cdots \times [a_n, b_n)`,
   :math:`\det T = c`. 那么有

   .. math::
      m T(I) & = (b_1 - a_1) \cdots \lvert c b_i - c a_i \rvert \cdots (b_n - a_n)
               = \lvert c \rvert (b_1 - a_1) \cdots (b_i - a_i) \cdots (b_n - a_n) \\
      & = \lvert c \rvert m I = \lvert \det T \rvert m I.

   对于第三类变换, :math:`\det T = 1`. 此时 :math:`T(I)` 一般不再是矩体 (例如 :math:`n = 2`,
   :math:`T(x_1, x_2) = (x_1 + x_2, x_2)`, :math:`I = [0, 1)^2` 时, :math:`T(I)` 是以
   :math:`(0,0), (1,0), (1,1), (2,1)` 为顶点的平行四边形), 因此需要单独估计.
   记 :math:`L = b_j - a_j`, 将 :math:`I` 沿第 :math:`j` 个坐标方向等分为 :math:`N` 份, 记第
   :math:`s` 份为 :math:`I_s`, 其第 :math:`j` 个坐标范围为
   :math:`\left[ a_j + (s-1)\frac{L}{N},\ a_j + s\frac{L}{N} \right)`, 其余坐标范围与 :math:`I` 相同.
   当 :math:`x \in I_s` 时, :math:`x_i + c x_j` 落在一个长度为
   :math:`(b_i - a_i) + \lvert c \rvert \frac{L}{N}` 的区间内, 而 :math:`x_j` 仍在原范围内, 故

   .. math::
      T(I) = \bigcup_{s=1}^{N} T(I_s) \subset \bigcup_{s=1}^{N} J_s,

   其中 :math:`J_s` 为半开闭矩体, 其第 :math:`j` 个坐标范围为
   :math:`\left[ a_j + (s-1)\frac{L}{N},\ a_j + s\frac{L}{N} \right)`, 第 :math:`i` 个坐标范围为某个
   长度为 :math:`(b_i - a_i) + \lvert c \rvert \frac{L}{N}` 的区间, 其余坐标与 :math:`I` 相同. 于是

   .. math::
      \sum_{s=1}^{N} m J_s
      & = \prod_{k \neq i, j} (b_k - a_k) \cdot L \cdot \left( (b_i - a_i) + \lvert c \rvert \frac{L}{N} \right)
      = m I + \frac{\lvert c \rvert L^2}{N} \prod_{k \neq i, j} (b_k - a_k),

   从而 :math:`m^* T(I) \leqslant \sum\limits_{s=1}^{N} m J_s`, 令 :math:`N \to \infty` 得
   :math:`m^* T(I) \leqslant m I`. 对 :math:`T^{-1}` (它也是第三类变换, 常数改为 :math:`-c`) 与
   矩体 :math:`T(I)` 应用已证的估计, 得 :math:`m I = m^* \left( T^{-1} (T(I)) \right) \leqslant m^* T(I)`.
   故对于第三类变换, 也有 :math:`m T(I) = m^* T(I) = m I = \lvert \det T \rvert m I`.

   综上所述, 对于任意的半开闭矩体 :math:`I`, 有 :math:`m^* T(I) = m T(I) = \lvert \det T \rvert m I`.
   对 :math:`E \subset \mathbb{R}^n` 的任意半开闭矩体覆盖 :math:`\{ I_k \}`, 有
   :math:`T(E) \subset \bigcup\limits_{k=1}^{\infty} T(I_k)`, 从而

   .. math::
      m^* (T(E)) \leqslant \sum_{k=1}^{\infty} m^* \left( T(I_k) \right)
      = \lvert \det T \rvert \sum_{k=1}^{\infty} m I_k,

   对覆盖取下确界得 :math:`m^* (T(E)) \leqslant \lvert \det T \rvert m^* E`; 把已证的结论用于
   :math:`T^{-1}` (它同样可分解为三类变换) 与集合 :math:`T(E)`, 得
   :math:`m^* E = m^* \left( T^{-1} (T(E)) \right) \leqslant \lvert \det T^{-1} \rvert \, m^* (T(E))`,
   即 :math:`m^* (T(E)) \geqslant \lvert \det T \rvert m^* E`. 综上,
   :math:`m^* (T(E)) = \lvert \det T \rvert m^* E`.

.. _ex-2-33:

33. 设 :math:`E` 为 :math:`\mathbb{R}^n` 中任一子集, :math:`\alpha` 为给定正数. 对任意的 :math:`\varepsilon > 0`, 令

    .. math::
      H_{\alpha, \varepsilon} (E) = \inf \sum_k d (E_k)^{\alpha},

    其中 :math:`d (E_k)` 表示 :math:`E_k` 的直径, 下确界对一切满足 :math:`E \subset \bigcup\limits_{k} E_k`
    而 :math:`d (E_k) < \varepsilon, k \in \mathbb{N}` 的集列 :math:`\{E_k\}` 而取. 再令

    .. math::
      H_{\alpha} (E) = \lim\limits_{\varepsilon \to 0} H_{\alpha, \varepsilon} (E)
      = \sup\limits_{\varepsilon > 0} H_{\alpha, \varepsilon} (E).

    试证 :math:`H_{\alpha}` 为基本集 :math:`\mathbb{R}^n` 上的外测度并满足条件: 若 :math:`H_{\alpha} (E) < \infty`,
    则当 :math:`\beta > \alpha` 时, :math:`H_{\beta} (E) = 0`.

    :math:`H_{\alpha}` 称为 :math:`E` 的带指标 :math:`\alpha` 的豪斯多夫 (Hausdorff) 测度.

.. proof:proof::

   :math:`1^{\circ}`. :math:`H_{\alpha}` 的非负性: 由于集合的直径是非负的, 而 :math:`\lim, \sup, \inf` 都具有保号性,
   所以 :math:`H_{\alpha} (E) \geqslant 0` 对于任意的 :math:`E \subset \mathbb{R}^n` 成立. 对于 :math:`E = \emptyset`,
   以及任意给定的 :math:`\varepsilon > 0`, 对任意 :math:`n \in \mathbb{N}`, 可以取到 :math:`E_n \in \mathbb{R}^n`,
   使得其直径 :math:`d (E_n) < \varepsilon / n`, 例如直径为 :math:`\varepsilon / 2n` 的闭球. 那么有 :math:`E \subset E_n`, 以及

   .. math::
      H_{\alpha, \varepsilon} (E) \leqslant \inf_{n \in \mathbb{N}} d (E_n)^{\alpha}
      \leqslant \inf_{n \in \mathbb{N}} \left( \frac{\varepsilon}{n} \right)^{\alpha} = 0,

   从而有 :math:`H_{\alpha} (\emptyset) = 0`.

   :math:`2^{\circ}`. :math:`H_{\alpha}` 的次可加性: 设 :math:`\{A_n\}_{n \in \mathbb{N}}` 为 :math:`\mathbb{R}^n` 中的集列,
   记 :math:`\displaystyle A = \bigcup_{n=1}^{\infty} A_n`, 那么依定义

   .. math::
      H_{\alpha}\left( A \right) = \sup_{\varepsilon > 0} \inf \sum_{k = 1}^{\infty} d (E_{k})^{\alpha},

   其中下确界对一切满足 :math:`A \subset \bigcup\limits_{k = 1}^{\infty} E_{k}` 且
   :math:`d (E_{k}) < \varepsilon, k \in \mathbb{N}` 的集列 :math:`\{E_{k}\}_{k \in \mathbb{N}}` 而取.
   对于每一个 :math:`A_n`, 以及给定的 :math:`\varepsilon > 0`, 假设 :math:`\{E^{(n)}_k\}_{k \in \mathbb{N}}`
   为满足 :math:`A_n \subset \bigcup\limits_{k = 1}^{\infty} E^{(n)}_k`
   且 :math:`d (E^{(n)}_k) < \varepsilon, k \in \mathbb{N}` 的集列, 那么集列 :math:`\{E^{(n)}_k\}_{n, k \in \mathbb{N}}`
   覆盖 :math:`A`, 且每一个 :math:`E^{(n)}_k` 的直径都小于 :math:`\varepsilon`. 但是覆盖集合 :math:`A`
   的满足其中每个元素的直径都小于 :math:`\varepsilon` 的集列 并不一定具有以上的 :math:`\{E^{(n)}_k\}_{n, k \in \mathbb{N}}`
   的形式, 即集合

   .. math::
      \left\{ \{E^{(n)}_k\}_{n, k \in \mathbb{N}} \ :\ A \subset
      \bigcup_{n=1}^{\infty} \bigcup_{k=1}^{\infty} E^{(n)}_k, d (E^{(n)}_k) < \varepsilon, n, k \in \mathbb{N} \right\}

   是集合

   .. math::
      \left\{ \{E_k\}_{k \in \mathbb{N}} ~ : ~
      A \subset \bigcup_{k=1}^{\infty} E_k, d (E_k) < \varepsilon, k \in \mathbb{N} \right\}

   的子集. 所以有

   .. math::
      H_{\alpha, \varepsilon} (A) \leqslant \inf \sum_{n = 1}^{\infty} \sum_{k = 1}^{\infty} d (E^{(n)}_k)^{\alpha}.

   对于不同的 :math:`n`, 即不同的 :math:`A_n`, 覆盖的选取是独立无关的, 所以实际上有

   .. math::
      \inf \sum_{n = 1}^{\infty} \sum_{k = 1}^{\infty} d (E^{(n)}_k)^{\alpha}
      = \sum_{n = 1}^{\infty} \inf \sum_{k = 1}^{\infty} d (E^{(n)}_k)^{\alpha}
      = \sum_{n = 1}^{\infty} H_{\alpha, \varepsilon} (A_n),

   即有 :math:`H_{\alpha, \varepsilon} (A) \leqslant \sum\limits_{n = 1}^{\infty} H_{\alpha, \varepsilon} (A_n)`, 进而有

   .. math::
      H_{\alpha} (A) = \sup_{\varepsilon > 0} H_{\alpha, \varepsilon} (A)
      \leqslant \sup_{\varepsilon > 0} \sum_{n = 1}^{\infty} H_{\alpha, \varepsilon} (A_n)
      \leqslant \sum_{n = 1}^{\infty} \sup_{\varepsilon > 0} H_{\alpha, \varepsilon} (A_n)
      = \sum_{n = 1}^{\infty} H_{\alpha} (A_n).

   :math:`3^{\circ}`. :math:`H_{\alpha}` 的单调性: 设 :math:`A \subset B`, 那么任何一个由直径不超过 :math:`\varepsilon`
   的集合构成的覆盖 :math:`B` 的集列 同时也是覆盖 :math:`A` 的集列, 但反过来不一定成立. 所以有

   .. math::
      H_{\alpha, \varepsilon} (A) \leqslant H_{\alpha, \varepsilon} (B).

   对 :math:`\varepsilon > 0` 取上确界, 有

   .. math::
      H_{\alpha} (A) = \sup_{\varepsilon > 0} H_{\alpha, \varepsilon} (A)
      \leqslant \sup_{\varepsilon > 0} H_{\alpha, \varepsilon} (B) = H_{\alpha} (B).

   设集列 :math:`\{E_k\}_{k \in \mathbb{N}}` 满足 :math:`d (E_k) < \varepsilon, \forall ~ k \in \mathbb{N}`.
   对于 :math:`\beta > \alpha`, 有

   .. math::
      \sum_{k} d (E_k)^{\beta} = \sum_{k} d (E_k)^{\alpha} \cdot d (E_k)^{\beta - \alpha}
      \leqslant \varepsilon^{\beta - \alpha} \sum_{k} d (E_k)^{\alpha}.

   于是有

   .. math::
      H_{\beta, \varepsilon} (E) = \inf \sum_{k} d (E_k)^{\beta}
      \leqslant \varepsilon^{\beta - \alpha} \inf \sum_{k} d (E_k)^{\alpha}
      = \varepsilon^{\beta - \alpha} H_{\alpha, \varepsilon} (E).

   由于 :math:`\lim\limits_{\varepsilon \to 0} \varepsilon^{\beta - \alpha} = 0`,
   :math:`\lim\limits_{\varepsilon \to 0} H_{\alpha, \varepsilon} (E) = H_{\alpha} (E)` 为有限值,
   所以上式右边的极限为 :math:`0`. 对上式两边同时令 :math:`\varepsilon \to 0`, 有

   .. math::
      H_{\beta} (E) = \lim_{\varepsilon \to 0} H_{\beta, \varepsilon} (E)
      \leqslant \lim_{\varepsilon \to 0} \varepsilon^{\beta - \alpha} H_{\alpha, \varepsilon} (E) = 0.

.. _ex-2-34:

34. 设 :math:`r` 为给定的正数, :math:`a, b` 为正的常数. :math:`\mathbb{R}^n` 中子集列 :math:`V_1, V_2, \dots` 满足条件:
    每个 :math:`V_k` 中含有半径 :math:`ar` 的一个球且其直径 :math:`d(V_k) \leqslant br`.
    试证任一球 :math:`B(z, r)` 与 :math:`\{\overline{V}_k\}` 中元素相交的个数小于或等于 :math:`(1+b)^n a^{-n}`.

.. proof:proof::

   **这题假设这些 :math:`V_k` 是互不相交的.**

   由于每个 :math:`V_k` 中直径 :math:`d(V_k) \leqslant br`, 所以若 :math:`B(z, r)` 与 :math:`\overline{V}_k` 相交,
   那么 :math:`B(z, r) \cup \overline{V}_k \subset B(z, (1+b)r)`. 设球 :math:`B(z, (1+b)r)` 中能容纳半径为 :math:`ar`
   的球的个数为 :math:`N`, 令 :math:`c = \dfrac{\pi^{n/2}}{\Gamma (n/2 + 1)}`, 那么有

   .. math::
      N \cdot c (ar)^n \leqslant c ((1+b)r)^n,

   从而有 :math:`N \leqslant (1+b)^n a^{-n}`.

.. _ex-2-35:

35. 设 :math:`f` 为集 :math:`X \to Y` 的任一映射, :math:`\mathscr{A}, \mathscr{B}` 分别为 :math:`X, Y`
    中的 :math:`\sigma` 代数, 证明

    .. math::
      \{ f^{-1} (B) : B \in \mathscr{B} \}, \quad \{B : f^{-1} (B) \in \mathscr{A} \}

    分别为 :math:`X, Y` 中的 :math:`\sigma` 代数.

.. proof:proof::

   (1). 首先证明 :math:`\{ f^{-1} (B) : B \in \mathscr{B} \}` 为 :math:`X` 中的 :math:`\sigma` 代数:

   :math:`1^{\circ}`. 由于 :math:`\mathscr{B}` 为 :math:`Y` 中的 :math:`\sigma` 代数, 那么 :math:`Y \in \mathscr{B}`.
   由于 :math:`f^{-1} (Y) = X`, 那么 :math:`X \in \{ f^{-1} (B) : B \in \mathscr{B} \}`.

   :math:`2^{\circ}`. 任取 :math:`A_1, A_2 \in \{ f^{-1} (B) : B \in \mathscr{B} \}`, 那么存在 :math:`B_1, B_2 \in \mathscr{B}`,
   使得 :math:`A_1 = f^{-1} (B_1), A_2 = f^{-1} (B_2)`. 那么有

   .. math::
      A_1 \setminus A_2 & = f^{-1} (B_1) \setminus f^{-1} (B_2) = f^{-1} (B_1) \cap \mathscr{C}_X f^{-1} (B_2) \\
      & = f^{-1} (B_1 \cap \mathscr{C}_Y B_2) = f^{-1} (B_1 \setminus B_2).

   由于 :math:`\mathscr{B}` 为 :math:`Y` 中的 :math:`\sigma` 代数, 那么 :math:`B_1 \setminus B_2 \in \mathscr{B}`,
   从而 :math:`A_1 \setminus A_2 \in \{ f^{-1} (B) : B \in \mathscr{B} \}`.

   :math:`3^{\circ}`. 任取 :math:`\{A_n\}_{n \in \mathbb{N}} \subset \{ f^{-1} (B) : B \in \mathscr{B} \}`,
   那么存在 :math:`\{B_n\}_{n \in \mathbb{N}} \subset \mathscr{B}`, 使得 :math:`A_n = f^{-1} (B_n), n \in \mathbb{N}`. 那么有

   .. math::
      \bigcup_{n=1}^{\infty} A_n = \bigcup_{n=1}^{\infty} f^{-1} (B_n) = f^{-1} \left( \bigcup_{n=1}^{\infty} B_n \right).

   由于 :math:`\mathscr{B}` 为 :math:`Y` 中的 :math:`\sigma` 代数, 那么
   :math:`\bigcup\limits_{n=1}^{\infty} B_n \in \mathscr{B}`,
   从而 :math:`\bigcup\limits_{n=1}^{\infty} A_n \in \{ f^{-1} (B) : B \in \mathscr{B} \}`.

   综合 :math:`1^{\circ}, 2^{\circ}, 3^{\circ}`, 有 :math:`\{ f^{-1} (B) : B \in \mathscr{B} \}` 为
   :math:`X` 中的 :math:`\sigma` 代数.

   (2). 再证明 :math:`\{B : f^{-1} (B) \in \mathscr{A} \}` 为 :math:`Y` 中的 :math:`\sigma` 代数:

   :math:`1^{\circ}`. 由于 :math:`\mathscr{A}` 为 :math:`X` 中的 :math:`\sigma` 代数, 那么
   :math:`f^{-1} (Y) = X \in \mathscr{A}`, 从而有 :math:`Y \in \{B : f^{-1} (B) \in \mathscr{A} \}`.

   :math:`2^{\circ}`. 任取 :math:`B_1, B_2 \in \{B : f^{-1} (B) \in \mathscr{A} \}`, 那么有
   :math:`f^{-1} (B_1), f^{-1} (B_2) \in \mathscr{A}`. 由于 :math:`\mathscr{A}` 为 :math:`X`
   中的 :math:`\sigma` 代数, 那么

   .. math::
      \mathscr{A} \ni f^{-1} (B_1) \setminus f^{-1} (B_2) = f^{-1} (B_1 \setminus B_2).

   从而 :math:`B_1 \setminus B_2 \in \{B : f^{-1} (B) \in \mathscr{A} \}`.

   :math:`3^{\circ}`. 任取 :math:`\{B_n\}_{n \in \mathbb{N}} \subset \{B : f^{-1} (B) \in \mathscr{A} \}`,
   那么有 :math:`\{f^{-1} (B_n)\}_{n \in \mathbb{N}} \subset \mathscr{A}`. 由于 :math:`\mathscr{A}` 为 :math:`X`
   中的 :math:`\sigma` 代数, 那么有

   .. math::
      \mathscr{A} \ni \bigcup_{n=1}^{\infty} f^{-1} (B_n) = f^{-1} \left( \bigcup_{n=1}^{\infty} B_n \right).

   从而 :math:`\bigcup\limits_{n=1}^{\infty} B_n \in \{B : f^{-1} (B) \in \mathscr{A} \}`.

   综合 :math:`1^{\circ}, 2^{\circ}, 3^{\circ}`, 有 :math:`\{B : f^{-1} (B) \in \mathscr{A} \}` 为 :math:`Y`
   中的 :math:`\sigma` 代数.

   .. note::
      也记

      .. math::
         f^{-1} (\mathscr{B}) ~ (\text{或者 } f^{*} (\mathscr{B})) = \{ f^{-1} (B) : B \in \mathscr{B} \}, \quad
         f_* (\mathscr{A}) = \{B : f^{-1} (B) \in \mathscr{A} \},

      分别称为 inverse image (或者 pull back) 与 direct image (或者 push forward).

.. _ex-2-36:

36. 设 :math:`\mathscr{A}` 为由 :math:`\mathbb{R}` 中的一切这样的可测集 :math:`E` 构成:
    或者 :math:`m E = 0` 或者 :math:`m \mathscr{C} E = 0`. 试证 :math:`\mathscr{A}` 为 :math:`\mathbb{R}` 中的
    :math:`\sigma` 代数.

.. proof:proof::

   :math:`1^{\circ}`. 由于 :math:`\emptyset = \mathscr{C} \mathbb{R}` 且 :math:`m \emptyset = 0`, 那么
   :math:`\mathbb{R} \in \mathscr{A}`.

   :math:`2^{\circ}`. 任取 :math:`A_1, A_2 \in \mathscr{A}`, 那么有 :math:`m A_1 = 0` 或者 :math:`m \mathscr{C} A_1 = 0`;
   :math:`m A_2 = 0` 或者 :math:`m \mathscr{C} A_2 = 0`. 若 :math:`m A_1 = 0`, 那么

   .. math::
      m (A_1 \setminus A_2) \leqslant m A_1 = 0;

   若 :math:`m \mathscr{C} A_1 = 0`, 那么考虑到 :math:`\mathscr{C}(A_1 \setminus A_2) = \mathscr{C} A_1 \cup A_2`,
   当 :math:`m A_2 = 0` 时有

   .. math::
      m (\mathscr{C}(A_1 \setminus A_2)) = m (\mathscr{C} A_1 \cup A_2) \leqslant m \mathscr{C} A_1 + m A_2 = 0;

   当 :math:`m \mathscr{C} A_2 = 0` 时有

   .. math::
      m (A_1 \setminus A_2) = m (A_1 \cap \mathscr{C} A_2) \leqslant m \mathscr{C} A_2 = 0.

   从而知 :math:`A_1 \setminus A_2 \in \mathscr{A}`.

   :math:`3^{\circ}`. 任取 :math:`\{A_n\}_{n \in \mathbb{N}} \subset \mathscr{A}`. 假设 :math:`m A_n = 0` 对所有
   :math:`n \in \mathbb{N}` 成立, 那么有

   .. math::
      m \left( \bigcup_{n=1}^{\infty} A_n \right) \leqslant \sum_{n=1}^{\infty} m A_n = 0.

   若存在 :math:`A_{n_0} \in \{A_n\}_{n \in \mathbb{N}}`, 使得 :math:`m \mathscr{C} A_{n_0} = 0`, 那么有

   .. math::
      m \left( \mathscr{C} \left( \bigcup_{n=1}^{\infty} A_n \right) \right)
      = m \left( \bigcap_{n=1}^{\infty} \mathscr{C} A_n \right) \leqslant m \mathscr{C} A_{n_0} = 0.

   即知 :math:`\bigcup\limits_{n=1}^{\infty} A_n \in \mathscr{A}`.

   综合 :math:`1^{\circ}, 2^{\circ}, 3^{\circ}`, 有 :math:`\mathscr{A}` 为 :math:`\mathbb{R}` 中的 :math:`\sigma` 代数.

.. _ex-2-37:

37. 设 :math:`\mathscr{S}` 为 :math:`X` 中任一非空子集族. 试证

    .. math::
      \sigma (f^{-1} (\mathscr{S})) = f^{-1} (\sigma (\mathscr{S})),

    其中 :math:`f` 为 :math:`Y \to X` 的映射, :math:`\sigma (\mathscr{S})` 为 :math:`\mathscr{S}` 生成的 :math:`\sigma` 代数.

.. proof:proof::

   沿用 :ref:`本章第 35 题 <ex-2-35>` 的记号.

   由于 :math:`\mathscr{S} \subset \sigma (\mathscr{S})`, 那么有
   :math:`f^{-1} (\mathscr{S}) \subset f^{-1} (\sigma (\mathscr{S}))`.
   由于 :math:`\sigma (f^{-1} (\mathscr{S}))` 为包含 :math:`f^{-1} (\mathscr{S})` 的最小的 :math:`\sigma` 代数,
   并且由 :ref:`本章第 35 题 <ex-2-35>` 知 :math:`f^{-1} (\sigma (\mathscr{S}))` 为 :math:`Y` 中的 :math:`\sigma` 代数,
   故 :math:`\sigma (f^{-1} (\mathscr{S})) \subset f^{-1} (\sigma (\mathscr{S}))`.

   另一方面, 依定义显然有包含关系

   .. math::
      \mathscr{S} \subset f_* (\sigma (f^{-1} (\mathscr{S}))) = \{B : f^{-1} (B) \in \sigma (f^{-1} (\mathscr{S})) \}.

   事实上, 对任意 :math:`S \in \mathscr{S}`, 由于
   :math:`f^{-1} (S) \in f^{-1} (\mathscr{S}) \subset \sigma (f^{-1} (\mathscr{S}))`,
   故 :math:`S \in f_* (\sigma (f^{-1} (\mathscr{S})))`.
   同样由 :ref:`本章第 35 题 <ex-2-35>` 知 :math:`f_* (\sigma (f^{-1} (\mathscr{S})))` 为 :math:`X` 中的 :math:`\sigma` 代数,
   故 :math:`\sigma (\mathscr{S}) \subset f_* (\sigma (f^{-1} (\mathscr{S})))`. 由此可得

   .. math::
      f^{-1} (\sigma (\mathscr{S})) \subset f^{-1} (f_* (\sigma (f^{-1} (\mathscr{S})))).

   于是只要证明

   .. math::
      :label: ex-2-37-eq-1

      f^{-1} (f_* (\sigma (f^{-1} (\mathscr{S})))) \subset \sigma (f^{-1} (\mathscr{S}))

   即可.

   .. admonition:: :eq:`ex-2-37-eq-1` 的证明
      :class: note

      任取 :math:`A \in f^{-1} (f_* (\sigma (f^{-1} (\mathscr{S}))))`, 那么存在
      :math:`B \in f_* (\sigma (f^{-1} (\mathscr{S})))`, 使得 :math:`A = f^{-1} (B)`.
      由 :math:`B \in f_* (\sigma (f^{-1} (\mathscr{S})))` 可知 :math:`f^{-1} (B) \in \sigma (f^{-1} (\mathscr{S}))`,
      即 :math:`A \in \sigma (f^{-1} (\mathscr{S}))`. 综上所述, 有
      :math:`f^{-1} (f_* (\sigma (f^{-1} (\mathscr{S})))) \subset \sigma (f^{-1} (\mathscr{S}))`.

      事实上, :eq:`ex-2-37-eq-1` 中的包含关系实际上是等号关系. 一方面, 形如
      :math:`f^{-1} (S)` (:math:`S \in \mathscr{S}`) 的集合都满足
      :math:`f^{-1} (S) = f^{-1} \left( f \left( f^{-1} (S) \right) \right)`, 且满足
      :math:`A = f^{-1} (f (A))` 的集合在取余与可数并下封闭
      (因 :math:`f^{-1}` 与 :math:`f` 都保持余运算与并运算), 故
      :math:`\sigma (f^{-1} (\mathscr{S}))` 中每个 :math:`A` 都满足 :math:`A = f^{-1} (f (A))`;
      于是取 :math:`B = f (A)`, 由 :math:`f^{-1} (B) = A \in \sigma (f^{-1} (\mathscr{S}))` 知
      :math:`B \in f_* (\sigma (f^{-1} (\mathscr{S})))`, 从而
      :math:`A \in f^{-1} (f_* (\sigma (f^{-1} (\mathscr{S}))))`. 即有

      .. math::
         f^{-1} (f_* (\sigma (f^{-1} (\mathscr{S})))) = \sigma (f^{-1} (\mathscr{S})).

.. _ex-2-38:

38. 设 :math:`\mathscr{B}` 为基本集 :math:`X` 的 :math:`\sigma` 代数, :math:`B \subset X` 但
    :math:`B \notin \mathscr{B}`. 试证由 :math:`\mathscr{B}` 与 :math:`B` 生成的 :math:`\sigma` 代数
    :math:`\sigma (\mathscr{B} \cup B)` 由一切形如

    .. math::
      (A_1 \cap B) \cup (A_2 \cap (X \setminus B)), \quad A_1, A_2 \in \mathscr{B}

    的集所成.

.. proof:proof::

   待写
