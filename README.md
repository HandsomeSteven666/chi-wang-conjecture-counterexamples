# Chi–Wang Conjecture 1.4: Classification Counterexamples

Two infinite families refute the universal classification clause of [Chi and Wang, Conjecture 1.4](https://arxiv.org/html/2607.25611v2). The examples have matching parameter $s=2$ and cover every even $n\ge6$ and every odd $n\ge9$. They do not refute the numerical formula for $e(n,s)$.

- [Mathematical note and proof](NOTE.md)
- [中文说明](NOTE.zh.md)
- [Finite verification](verify.py)

Run `python3 verify.py` from the repository root (Python 3.10+, standard library only). The script enumerates the six- and nine-point instances, checks the size and pairwise intersections, distinguishes all candidates by layer invariants, checks all six-point relabelings, and verifies the seven-point control. The proof in the note establishes the infinite families independently of these checks.

## 中文

本文给出 Chi–Wang 猜想 1.4 中**极值族全参数分类**的两支无限反例：匹配参数为 $s=2$，覆盖全部偶数 $n\ge6$ 与奇数 $n\ge9$。反例不否定极值数值公式。

声明 / Disclosure: ChatGPT assisted the derivations, checking, and preparation. This note has not been peer reviewed. / ChatGPT 辅助推导、核验和整理。本文尚未经过同行评议。
