# Extremal counts for overlapping consecutive permutation patterns

[Original question / 原题](https://arxiv.org/html/2610.29846v1#S7)

Research note for verification · 2 December 2026

For a permutation pattern of length eight, requiring occurrences at positions 1 and 6 gives 45 host permutations for `13478256` and 40 for `13578246`. The latter has the endpoints proposed in Conjecture 7.1 of Blitvić, Kammoun and Steingrímsson. This example extends to infinite families with strict overlap. For any fixed number of windows, we also determine the exact exponential growth rate of the maximum as the overlap grows near half the pattern length.

## Setting and prior work

Write \(N_{\pi,m}(j)\) for the number of permutations of length \(K+(j-1)(K-m)\) whose length-\(K\) windows starting at \(1+t(K-m)\), \(0\le t<j\), are order-isomorphic to \(\pi\). Additional occurrences are allowed. Specifying the increasing order of the positions in each prescribed window gives a partial order whenever these constraints are consistent. Its linear extensions correspond bijectively to host permutations by successive assignment of the ranks \(1,2,\ldots\). The original conjecture proposes that for \(2m\le K\) a maximizer has prefix \(1,3,\ldots,2m-1\) and suffix \(2,4,\ldots,2m\). [Original definitions and Remark 2.7](https://arxiv.org/html/2610.29846v1#S2.SS1) · [Conjecture 7.1](https://arxiv.org/html/2610.29846v1#S7.Thmtheorem1)

The trureturing project had already refuted the conjecture at \(K=8,m=4,j=2\), obtaining 9 against 8. Its published account explicitly leaves the strict range \(2m<K\) unsettled. A search on 2 December 2026 by author names, conjecture number, strict overlap, two-window maxima and extremal growth located that boundary result and the authors’ companion paper. We found no published statement of the strict families or growth-rate theorem below. This establishes only the scope of the literature check. [Prior counterexample and stated scope](https://the-omega-institute.github.io/trureturing-mdbook/Library/PermutationPatterns/blitvickammounsteingrimsson2026patterns.html) · [Companion paper](https://arxiv.org/abs/2611.12829)

## A two-window counterexample throughout the strict range for \(m\ge4\)

**Proposition 1.** Put \(L=K-2m\). The proposed endpoints fail to attain the maximum with two windows whenever \(m\ge3,\ L\ge2\), or \(m\ge4,\ L=1\).

Let \(p_1<\cdots<p_m\) and \(s_1<\cdots<s_m\) be the ranks in an increasing prefix and suffix. Set \(p_0=s_0=0\), \(p_{m+1}=s_{m+1}=K+1\), \(a_i=p_{i+1}-p_i-1\), and \(b_i=s_{i+1}-s_i-1\). The two windows identify the suffix of the first with the prefix of the second. The \(m\) shared positions form a chain. Its \(m+1\) gaps each hold two chains with lengths \(a_i,b_i\), one from each window. Their orders can be interleaved independently within each gap. Hence

\[
N_{\pi,m}(2)=\prod_{i=0}^m\binom{a_i+b_i}{a_i}.
\tag{1}
\]

The proposed endpoints give \(2^{m-1}\binom{2L+1}{L}\) for every ordering of the middle ranks. For a competing pattern, put \(t=m-3\). Use the first \(2t\) ranks alternately in the prefix and suffix, odds in the prefix. Append \(2t+(1,3,4)\) to the prefix and \(2t+(2,5,6)\) to the suffix, adding \(2t\) to each entry. Use the remaining ranks in the middle in increasing order. Formula (1) gives \(3\cdot2^{m-3}\binom{2L+2}{L}\). The ratio to the proposed count is

\[
\frac{3(L+1)}{2(L+2)}>1\quad(L\ge2).
\]

At \(L=1,m=4\), use prefix \((1,3,4,8)\) and suffix \((2,5,6,9)\), with middle rank 7. Formula (1) gives 30 against 24. To increase \(m\) by one at the same \(L\), raise every endpoint rank by 2 and prepend 1 to the prefix and 2 to the suffix. In this family the old first prefix and suffix ranks are 1 and 2. Their old initial gap contributed 1. The two new gaps contribute \(1\cdot2\), and the remaining gaps retain their factors. The same calculation applies to the proposed endpoints. This proves the second range for every \(m\ge4\).

## The exact exponential growth rate for any fixed number of windows

**Theorem 2.** Fix \(j\ge2\) and \(L\ge0\), and let \(K=2m+L\). Define \(M_j(m,L)=\max_{\pi\in S_K}N_{\pi,m}(j)\). Let \(n=j+1\), \(e=\lceil n/2\rceil\), and \(o=\lfloor n/2\rfloor\). Then

\[
\lim_{m\to\infty} M_j(m,L)^{1/m}=e^e o^o.
\]

In particular, two, three and four windows have respective exponential growth rates 4, 16 and 108. The theorem concerns fixed \(j,L\). The exact finite maximum is a separate question.

**Upper bound.** Along the host, partition the positions into \(n\) endpoint groups \(E_0,\ldots,E_j\), each of size \(m\), with a set of \(L\) private positions between consecutive groups. Window \(i\) contains \(E_i,E_{i+1}\) and their intervening private positions. Delete all \(jL\) private positions. In any consistent pattern each endpoint group is totally ordered and so is the union of any adjacent pair. The word of group indices in a linear extension uniquely determines its order of endpoint positions.

At any partial extension there is at most one available position in a given group, and consecutive groups cannot both be available. Thus the available group indices form an independent set in the path on \(n\) vertices. Give even groups weight \(1/e\) and odd groups weight \(1/o\). Any independent set has total weight at most 1. For even \(n\) all weights equal \(2/n\). For odd \(n\), the even vertices constitute the unique independent set of size \(e\), and every other set has at most \(o\) vertices of weight at most \(1/o\).

In the tree of partial extensions, give each outgoing edge the weight of its group. The sum of the products of edge weights over paths to full extensions is at most 1 by induction. Every such path has weight \(e^{-em}o^{-om}\). The number of endpoint extensions is therefore at most \((e^e o^o)^m\). A fixed endpoint order permits at most \((nm+jL)!/(nm)!\) ways to restore the distinct private positions. For fixed \(j,L\) this factor grows polynomially in \(m\), proving the upper bound on the exponential rate.

**Construction for the lower bound.** Set \(h=\lfloor\sqrt m\rfloor\), \(g=\lfloor m/h\rfloor\), and \(u=m-gh\). Assign the lowest \(2m\) ranks to the prefix and suffix by reading

\[
(PS)^u(P^hS^h)^g
\]

from left to right in increasing rank order. List all prefix ranks increasingly in the prefix, all suffix ranks increasingly in the suffix, and put the \(L\) largest ranks increasingly in the middle. Each endpoint group has \(u\) initial elements and \(g\) successive blocks of \(h\) elements. Write \(B_{i,k}\) for block \(k\) of group \(i\), \(0\le i\le j,\ 1\le k\le g\). Within each pair of adjacent endpoint groups, the prescribed block order is

\[
B_{i,1}<B_{i+1,1}<B_{i,2}<B_{i+1,2}<\cdots<B_{i,g}<B_{i+1,g}.
\]

Here \(A<B\) places every element of \(A\) before every element of \(B\). First place all \(u\) initial elements of each group in an order consistent with the alternating prefix pairs. For example, process these initial elements in increasing order of \(2k+i\) for initial index \(1\le k\le u\), breaking ties by group index. Then process the full blocks by increasing layer \(t=2k+i\). All required comparisons between distinct blocks strictly increase \(t\). Blocks in one layer can therefore be interleaved arbitrarily, preserving the order within each block. Append the private high-rank positions, in their required order within each window. Every resulting ordering gives a distinct packing.

For \(j+2\le t\le2g\), each group of the same parity as \(t\) has exactly one block in that layer. There are \(g-O(j)\) full layers of each parity as \(m\) grows. A full layer with \(d\) blocks has \((dh)!/(h!)^d\) interleavings. For fixed \(d\), the logarithm of this number is \(dh\log d+O_d(\log(h+1))\) by Stirling’s formula, also valid for \(d=1\). Since \(gh/m\to1\) and \(g\log(h+1)/m\to0\), multiplying the contributions of the layers gives

\[
\liminf_{m\to\infty}\frac{\log M_j(m,L)}m
\ \ge\ e\log e+o\log o .
\]

Together with the upper bound this proves the theorem.

## Exponential loss for the proposed endpoints

**Corollary 3.** Fix \(j\ge2\) and \(L\ge0\). Let \(A_j(m,L)\) be the maximum over patterns with the prefix and suffix from Conjecture 7.1, allowing any order of the private ranks. Then \(\limsup_{m\to\infty} A_j(m,L)^{1/m}<e^e o^o\).

For these endpoints, deleting the private positions leaves each adjacent pair of endpoint groups interleaved one element at a time, starting with the smaller group index. Let \(v_i\) be the number taken from \(E_i\) and let \(\delta_i=v_i-v_{i+1}\) for \(0\le i<j\). Then \(\delta_i\in\{0,1\}\). Ignore the caps \(v_i\le m\) to obtain a finite walk on \(j\) bits containing all valid endpoint words. Taking from group 0 inserts a 1 into the first bit if it is 0. An interior group changes its adjacent bits from \(10\) to \(01\). Group \(j\) removes a final 1.

At any state the eligible groups are an independent set in the same path, so their transition weights sum to at most 1. At the all-zero state only group 0 is eligible, of weight \(1/e<1\). From any state all bits can be cleared in at most \(T=j(j+1)/2\) moves by moving the rightmost 1 to the end and removing it, and repeating. Each such move has weight at least \(1/e\). Treat each missing portion of outgoing weight as a transition to a dead state. From any live state the probability of reaching the dead state within \(T+1\) steps is at least \(\epsilon=e^{-T}(1-1/e)>0\). Thus the weight of endpoint words of length \(nm\) is at most \((1-\epsilon)^{\lfloor nm/(T+1)\rfloor}\). Each full endpoint word has weight \(e^{-em}o^{-om}\). Restoring the private positions adds the same polynomial factor as in Theorem 2. Taking \(m\)-th roots gives the claimed strict inequality.

## Reproduction

The companion script `batch1-permutation-check.py` uses only the Python standard library. It builds the order constraints directly from the prescribed windows and counts linear extensions by dynamic programming. It checks the known boundary example, the strict counterexample families on a finite grid, and small instances of the layer construction. The asymptotic statements follow from the proofs above.


## Reproduce

- `python batch1-permutation-check.py`
