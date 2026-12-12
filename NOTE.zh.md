# Chi–Wang 猜想全参数极值族分类的反例

杨修智 · 2026 年 12 月 13 日

[英文完整证明](NOTE.md) · [复核程序](verify.py)

[Chi 和 Wang 的猜想 1.4](https://arxiv.org/html/2607.25611v2) 包含两条断言：候选族给出极值数值；所有达到极值的族均与某个最优候选同构。本文给出两支无限反例，否定第二条。

设 $\mathcal G_n=\{E\subseteq[n]:2|E|+|E\cap\{1,2,3\}|\ge n+2\}$。前三个顶点各计 $3$ 分，其余各计 $2$ 分。总分 $2n+3$，因此两个成员不可能互不相交；每一对互补子集又恰有一个成员过线。所以 $\mathcal G_n$ 是极值族，大小恰为 $e(n,2)=2^{n-1}$。

- **偶数 $n=2m\ge6$**：反例 $m$ 层的并集是全底集，交集为空。原 $\mathcal H^k$ 候选的这一层总遗漏至少一个点；原 $\mathcal P$ 候选的这一层有共同顶点。
- **奇数 $n=2m+1\ge9$**：反例 $m$ 层恰为包含前三个点的全部 $m$ 元集，并集是全底集。原 $\mathcal H^k$ 的这一层至多覆盖一个真子集；原 $\mathcal P$ 的这一层为空。

并集大小和交集大小在重标号下不变，故均不能与原候选同构。$n=7$ 时同一构造与原候选 $\mathcal H^2$ 相同，已从反例范围中排除。

这两支反例**没有否定极值数值公式**，也不与[充分大匹配参数的定理](https://arxiv.org/html/2612.09792v1)冲突。本文不对经典的互补配对论证或相交族构造主张优先权。

ChatGPT assisted the derivations, checking, and preparation of this note. The note has not been peer reviewed.

ChatGPT 辅助推导、核验及本文整理。本文尚未经过同行评议。
