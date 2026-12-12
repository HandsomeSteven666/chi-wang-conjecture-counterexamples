# Counterexamples to the Universal Extremal Classification in the Chi–Wang Conjecture

Xiuzhi Yang · 13 December 2026

## Abstract

Conjecture 1.4 of Chi and Wang includes a numerical formula for the largest family of subsets with matching number less than $s$, as well as a classification of every family attaining that size. At $s=2$, we give extremal families outside the proposed classification for every even $n\ge6$ and every odd $n\ge9$. These examples preserve the proposed numerical value in those cases.

## Statement and notation

For a family $\mathcal F\subseteq 2^{[n]}$, let $\nu(\mathcal F)$ be the largest number of pairwise disjoint members. Write $e(n,s)$ for the maximum cardinality under $\nu(\mathcal F)<s$. Set $n=ms+c$, $0\le c<s$, and $\ell=s-c$. The candidates in [Chi and Wang, Conjecture 1.4](https://arxiv.org/html/2607.25611v2) are
$$

\mathcal H^k(A)=\{E\subseteq[n]:k|E|+|E\cap A|\ge m(k+1)\},
\quad |A|=ms-kc-1,\quad 0\le k\le m,
$$
and $\mathcal P(B)=\{E\subseteq[n]:|E|+|E\cap B|\ge m+1\}$, with $|B|=\ell-1$. The classification asserts that every extremal family is a relabeling of a maximizing candidate.

## Two infinite families

Let $C=\{1,2,3\}$ and
$$

\mathcal G_n=\{E\subseteq[n]:2|E|+|E\cap C|\ge n+2\}.
$$
Assign weight $3$ to each point of $C$ and weight $2$ to every other point. The total is $2n+3$. Two disjoint members would have combined weight at least $2n+4$, so $\nu(\mathcal G_n)=1$. The weights of complementary sets sum to $2n+3$; exactly one in each pair meets the integer threshold $n+2$. Hence $|\mathcal G_n|=2^{n-1}=e(n,2)$, the last equality following from the same complementary-pair upper bound for all intersecting families.

For an $m$-uniform layer, union size and intersection size are invariant under permutation of the ground set.

**Even branch, $n=2m$, $m\ge3$.** The $m$-layer of $\mathcal G_n$ consists of the sets meeting $C$ in at least two points. Its union is $[n]$: any point can be included with two points of $C$, filling the remaining places when needed. Its intersection is empty: to omit a point of $C$, use the other two, and to omit an outside point, choose two points of $C$ and fill from the other outside points. There are enough outside points because $m\ge3$. The $m$-layer of any $\mathcal H^k(A)$ is the family of $m$-sets contained in $A$, whose union omits the unique point outside $A$. The $m$-layer of $\mathcal P(B)$ is the star through the unique point of $B$, so its intersection is nonempty. Neither can be isomorphic to $\mathcal G_n$.

**Odd branch, $n=2m+1$, $m\ge4$.** The $m$-layer of $\mathcal G_n$ consists of the sets containing all of $C$. Its union is $[n]$, since $m-3\ge1$. In contrast, the $m$-layer of any $\mathcal H^k(A)$ is contained in the proper subset $A$ of size $2m-k-1$; it may be empty. The $m$-layer of $\mathcal P(B)$ is empty because $B=\varnothing$. Thus neither candidate type is isomorphic to $\mathcal G_n$.

At $n=7$ the same formula is exactly $\mathcal H^2(C)$, so that case is excluded. At $n=6$ the sorted $3$-layer degrees are $(3,3,3,7,7,7)$, versus $(0,6,6,6,6,6)$ for the first type and $(4,4,4,4,4,10)$ for the second.

## Scope and provenance

For the parameters above, $\mathcal P(B)$ also has size $2^{n-1}$. In the odd case it consists of all sets of size at least $m+1$. In the even case it consists of all sets of size at least $m+1$, along with the half of the $m$-layer containing the distinguished point. Thus the examples refute the classification clause, not the numerical formula. They also do not conflict with the [large-matching theorem of Chi, Kupavskii, Sokolov and Wang](https://arxiv.org/html/2612.09792v1), which treats sufficiently large $s$ for each fixed $m\ge3$. No claim of priority is made for the classical complementary-pair argument or the underlying intersecting families.

ChatGPT assisted the derivations, checking, and preparation of this note. The note has not been peer reviewed.

ChatGPT 辅助推导、核验及本文整理。本文尚未经过同行评议。
