# SYMPHONY | Q

## Exact Cuboid Construction, Inverse Metric Reconstruction, and the Limitation of Static Lattices

**Author:** Asvad Khadzhimuradov
**Research project:** SYMPHONY  
**Protocol:** Q-RD-03 | Public Research Publication 001 (Revised) | v0.0.3 
**Date:** December 17, 2026  
**ORCID:** [0009-0002-2585-4849](https://orcid.org/0009-0002-2585-4849)  
**Mathematical analysis and documentation:** AI-assisted mathematical analysis and drafting.  
**DOI:** [10.5281/zenodo.25383798](https://doi.org/10.5281/zenodo.25383798)

[English PDF](Cuboid_Construction_EN.pdf) | [Deutsche Fassung (PDF)](Quaderkonstruktion_DE.pdf)

## 1. The result: an exact cuboid

We begin with a fully specified, nondegenerate rectangular cuboid. Its three mutually perpendicular edges are 9, 10, and 11. The other four fundamental lengths are the three face diagonals and the body diagonal. Every value is given exactly, with no rounding.

![The exact 9 by 10 by 11 cuboid, with its three face diagonals, body diagonal, face centers and spatial center. Axonometric schematic.](figures/cuboid_m10.png)

| Role | Exact squared length | Exact length |
|:---|---:|---:|
| Edge `a` | 81 | 9 |
| Edge `b` | 100 | 10 |
| Edge `c` | 121 | 11 |
| Face diagonal `d` (`ab`) | 181 | `√181` |
| Face diagonal `f` (`ac`) | 202 | `√202` |
| Face diagonal `g` (`bc`) | 221 | `√221` |
| Body diagonal `h` | 302 | `√302` |

All four defining geometric equations close simultaneously:


```text
81+100-181=0,
81+121-202=0,
100+121-221=0,
81+100+121-302=0.
```


The volume and surface area are respectively


```text
Volume=9 · 10 · 11=990,     Area=2(90+99+110)=598.
```


The body diagonal direction is also exactly determined: its direction cosines are `9/√302`, `10/√302`, and `11/√302`; their squared sum is one.

The object is an exact Euclidean cuboid: eight vertices, twelve edges, six rectangular faces and a single common body-diagonal midpoint. The radicals in the table are exact algebraic numbers, not numerical errors. The construction yields seven integer **squared** lengths. This is the metric property established by the displayed solution.

The purpose of this publication is to derive the entire configuration from a unified arithmetic rule, reconstruct the three principal dimensions from aggregate measurements, and establish the precise obstruction to complete metric closure on a fixed discrete lattice. The computational system Q motivated the investigation; its proprietary equations and implementation are excluded from this publication.

## 2. How the rule is obtained and applied

### 2.1. The original arithmetic sequence

The research began with observed population and pair-count correspondences in Q. The public numerical record of the initial cycles is reproduced below. The three columns report counts, not geometric lengths.

| Cycle | Population after cycle | Pair count | New members |
|---:|---:|---:|---:|
| 1 | 11 | 55 | 0 |
| 2 | 15 | 55 | 4 |
| 3 | 15 | 105 | 0 |
| 4 | 30 | 105 | 15 |
| 5 | 30 | 435 | 0 |
| 6 | 60 | 435 | 30 |
| 7 | 60 | 1770 | 0 |
| 8 | 120 | 1770 | 60 |

The initial observation record preserves the zero-birth cycles and repeated pair counts. Its status is a search observation. The algebra that follows is an independent description of the recorded counts and subsequent geometric construction.

For a population of `N` distinct labels, the number of unordered pairs is given by C(N, 2), where C(n, k) denotes the binomial coefficient (n choose k).


```text
B(N)=C(N, 2)=(N(N-1))/(2),     2B(N)+N=N².
```


When `N` doubles, the pair count obeys the exact identity


```text
B(2N)=4B(N)+N.
```


In particular, `B(11)=55`, `B(15)=105`, `B(30)=435`, `B(60)=1770`. The value `B(120)=7140` is the pair count obtained by applying the formula to 120 labels.

The intermediate squared scales between the observed doubling states are


```text
225 → 450 → 900 → 1800 → 3600.
```


Their corresponding linear scales are `15,15√2,30,30√2,60`. For a length `L`, a forward step `L ↦ √2 L` doubles its square; a reciprocal step multiplies it by `1/√2`. At orders two, four and six, the forward multipliers are `2,4,8` and the inverse multipliers are `1/2,1/4,1/8`. These are exact mathematical intermediate scales, rather than additional measured cycles.

The recorded arithmetic admits the following decomposition:


```text
105-55=50=11+12+13+14,
50-1=49,    55+1=56,
105=50+55=49+56=28+21+56,
4+15+30=49=60-11,
675+2700=3375=15³,
2 · 7³-3 · 15²-11=0.
```


These equalities motivate the organization of the geometric address register described below. Removing one already-accounted-for pair from a counting register does not mean subtracting a unit from its geometric length.

### 2.2. Three coordinated groups and unit deviation

Partition a total of `3m` labels into groups of sizes `m-1,m,m+1`. For integer `m ≥ 2`, these are positive. Counting pairs within and between groups gives the identity


```text
C(3m, 2)=C(m-1, 2)+C(m, 2)+C(m+1, 2)
+(m-1)m+(m-1)(m+1)+m(m+1).
```


| Component | `m=5` | `m=10` | `m=20` |
|:---|---:|---:|---:|
| Group sizes | 4, 5, 6 | 9, 10, 11 | 19, 20, 21 |
| Within first | 6 | 36 | 171 |
| Within second | 10 | 45 | 190 |
| Within third | 15 | 55 | 210 |
| Between first and second | 20 | 90 | 380 |
| Between first and third | 24 | 99 | 399 |
| Between second and third | 30 | 110 | 420 |
| Total | 105 | 435 | 1770 |

The unit deviation is retained as the central parameter changes. In particular,


```text
m²-(m-1)(m+1)=1,
(m-1)²+(m+1)²-2m²=2,
(m-1)³+(m+1)³-2m³=6m.
```


The observed counts thus motivate the consecutive-edge family. Adopting the three group sizes as edge lengths defines the geometric construction; the formula is not a separate selection of three unrelated lengths.

### 2.3. The construction theorem

**Theorem 1.** For every integer `m ≥ 2`, the rule `(a,b,c)=(m-1,m,m+1)` generates a unique member of the specified consecutive-edge family, up to axis permutations and rigid motions. Its seven fundamental squared lengths are positive integers, its volume and surface area are integers, and all four Euclidean closure equations hold identically.

**Proof.** Define the cuboid by the Cartesian product `[0,a] × [0,b] × [0,c]`. The three positive lengths give mutually perpendicular coordinate edges. The distance formula gives the following explicit polynomial system:


```text
a²=m²-2m+1,
b²=m²,
c²=m²+2m+1,
d²=2m²-2m+1,
f²=2m²+2,
g²=2m²+2m+1,
h²=3m²+2.
```


All seven quantities are positive integers. Substitution proves the four identities `a²+b²=d²`, `a²+c²=f²`, `b²+c²=g²`, `a²+b²+c²=h²`. Direct multiplication and summation give


```text
Volume=m³-m,     Area=6m²-2.
```


Hence the construction is valid for every parameter in the stated domain. The explicit vertex coordinates determine the cuboid uniquely up to Euclidean congruence. `□`

**Application.** Choose any integer `m ≥ 2`, compute the seven polynomials, and take the positive square root of each. This gives the complete exact metric solution without a search over independent edge candidates.

| `m` | Edges | `(d²,f²,g²,h²)` | Volume |
|---:|:---|:---|---:|
| 2 | 1, 2, 3 | 5, 10, 13, 14 | 6 |
| 5 | 4, 5, 6 | 41, 52, 61, 77 | 120 |
| 7 | 6, 7, 8 | 85, 100, 113, 149 | 336 |
| 10 | 9, 10, 11 | 181, 202, 221, 302 | 990 |
| 20 | 19, 20, 21 | 761, 802, 841, 1202 | 7980 |

## 3. The cube root: one scale for three directions

The volume-equivalent edge is defined by the cube root of the product of all three lengths:


```text
ℓ=∛(abc)=∛(m³-m).
```


Consequently `ℓ³=abc` and


```text
(ℓ)/(m)=∛(1-(1)/(m²)).
```


For `m=10`, the original cuboid and the cube with edge `∛(990)` have exactly the same volume. For all `m ≥ 2`,


```text
m-1<ℓ<m,
```


because `m³-m<m³` and `m³-m-(m-1)³=(3m-1)(m-1)>0`. The common volumetric scale preserves volume; the consecutive-edge rule preserves the shape through `m`. The strictly increasing function `m³-m` uniquely determines the admissible integer parameter from its volume. Indeed, `(m+1)³-(m+1)-(m³-m)=3m(m+1)>0`.

Put `X=a²,Y=b²,Z=c²` and define three elementary symmetric quantities:


```text
T=X+Y+Z,    U=XY+XZ+YZ,    V=XYZ.
```


Then


```text
T=3m²+2,
U=3m⁴+1,
V=(m³-m)².
```


For `U`, use `XY+YZ=m²(2m²+2)` and `XZ=(m²-1)²`. For `V`, use `XYZ=(abc)²`. Thus the sixth-order product yields the squared volumetric scale by a cube root:


```text
∛(V)=ℓ²,     ⁶√V=ℓ.
```


The single-length identity `(L²)³=(L³)²=L⁶` links the second, third and sixth orders exactly. For example, `49³=343²` and `225³=3375²`.

## 4. The full geometric address system

### 4.1. Fifteen labels and 105 connections

Use the following normalized address set, whose elements are triples `(u,v,w)`:


```text
P={-1,1}³
 ∪ {(±1,0,0),(0,±1,0),(0,0,±1)}
 ∪ {(0,0,0)}.
```


The first set contains the eight external vertices. The next six are face centers; the last is the spatial center 000. The physical coordinate map is


```text
P(u,v,w)=1/2(au,bv,cw).
```


Thus `8+6+1=15`. Including every unordered pair of distinct address labels gives


```text
C(15, 2)=105=28+21+56.
```


The three components are `C(8, 2)=28` external pairs, `C(7, 2)=21` internal pairs (six centers plus 000), and `8 · 7=56` transition pairs. They are disjoint and exhaustive. There are also 24 surface triangles, since the two diagonals of each of the six faces divide that face into four triangles.

For every pair `i,j`, define `p=|Δ u|/2`, `q=|Δ v|/2`, `r=|Δ w|/2`. The exact squared distance is


```text
Lᵢⱼ²=p²X+q²Y+r²Z.
```


Each of `p,q,r` belongs to `{0,1/2,1}`. The following table exhausts the 105 pairs before any coincident numerical values are merged:

| Squared distance type | Multiplicity per expression | Total |
|:---|---:|---:|
| `X,Y,Z` | 5 | 15 |
| `X/4,Y/4,Z/4` | 2 | 6 |
| `X+Y,X+Z,Y+Z` | 4 | 12 |
| `(X+Y)/4,(X+Z)/4,(Y+Z)/4` | 12 | 36 |
| `T` | 4 | 4 |
| `T/4` | 8 | 8 |
| `X+(Y+Z)/4` and cyclic permutations | 8 | 24 |
| **Total** | | **105** |

To see the multiplicities directly: the eight vertices contribute 4 copies per edge and face-diagonal direction and 4 body diagonals. Opposite face centers add one copy of each full edge. The center-to-face-center pairs add two half-edges per axis. Pairs of face centers on distinct axes contribute four half-face-diagonals per coordinate pair. A vertex and an adjacent face center contribute eight more half-face-diagonals per coordinate pair; a vertex and the opposite face center contribute eight oblique distances per axis. Finally, the eight center-to-vertex pairs contribute the eight half-body-diagonals.

### 4.2. Directional balance

The nonzero coordinate support identifies seven possible directional classes:

| Support | External | Internal | Transition | Total |
|:---|---:|---:|---:|---:|
| 001 | 4 | 3 | 0 | 7 |
| 010 | 4 | 3 | 0 | 7 |
| 100 | 4 | 3 | 0 | 7 |
| 011 | 4 | 4 | 8 | 16 |
| 101 | 4 | 4 | 8 | 16 |
| 110 | 4 | 4 | 8 | 16 |
| 111 | 4 | 0 | 32 | 36 |
| Total | 28 | 21 | 56 | 105 |

Hence


```text
105=21+48+36,     21+2(48)+3(36)=225=15².
```


Along each axis, the fifteen addresses divide into three groups of five. Consequently, there are `3C(5, 2)=30` zero coordinate differences, `2 · 5²=50` half-length differences, and `5²=25` full-length differences. The total over the three axes is `315=3 · 105` coordinate components.

### 4.3. Joint motion coefficients and the 9:10:11 correspondence

For two distinct axes the joint frequency table is

| `p / q` | 0 | 1/2 | 1 | Total |
|---:|---:|---:|---:|---:|
| 0 | 7 | 14 | 9 | 30 |
| 1/2 | 14 | 28 | 8 | 50 |
| 1 | 9 | 8 | 8 | 25 |
| Total | 30 | 50 | 25 | 105 |

The table follows by counting coordinate differences over the displayed distance types. Its exact mixed sums are


```text
Σ p²q²=28/16+8/4+8/4+8=55/4,
```



```text
Σ p⁴q²=28/64+8/16+8/4+8=175/16,
```



```text
Σ p²q²r²=4+24/16+8/64=45/8.
```


The forward phase factors at orders four and six are `4` and `8`. Accordingly,


```text
4 · 55/4=55,     8 · 45/8=45.
```


The associated arithmetic relation is `55+45=100`, `55-45=10`, and `(55+45)/2=50`. The resulting ratio `45:50:55=9:10:11` connects this address geometry to the example in Section 1 and the unit-deviation family.

Its product matrix is


```text
          ⎡81   90    99⎤
M = 1/2 × ⎢90  100   110⎥
          ⎣99  110   121⎦
```


Since `M = (1/2) × (9, 10, 11)ᵀ × (9, 10, 11)`, its rank is one and all second-order minors vanish. The diagonal gives the three half-squared components; multiplying by two recovers `(81,100,121)`. This product matrix records the coordinated arithmetic proportions, rather than the Euclidean Gram matrix of the orthogonal edges.

## 5. The inverse metric reconstruction theorem

### 5.1. Derivation from all 105 connections

For `k=1,2,3`, define the even-order moments as sums over every distinct unordered address pair:


```text
S₂ₖ=Σ_(i<j)(Lᵢⱼ²)^k.
```


The one-axis frequency counts give


```text
Σ p²=75/2,    Σ p⁴=225/8,    Σ p⁶=825/32.
```


Expanding `(p²X+q²Y+r²Z)^k` and using the mixed coefficients gives


```text
S₂=75/2(X+Y+Z),
```



```text
S₄=225/8(X²+Y²+Z²)+55/2(XY+XZ+YZ),
```



```text
S₆=825/32(X³+Y³+Z³)+525/16Σ_(sym)X²Y+135/4XYZ.
```


The symmetric sum has six terms: `X²Y+X²Z+Y²X+Y²Z+Z²X+Z²Y`. Now use


```text
X²+Y²+Z²=T²-2U,
```



```text
X³+Y³+Z³=T³-3TU+3V,     Σ_(sym)X²Y=TU-3V.
```


Combining coefficients establishes the closed moment system:


```text
S₂=(75T)/(2),
S₄=(225T²-230U)/(8),
S₆=(825T³-1425TU+405V)/(32).
```


### 5.2. Inverse theorem

**Theorem 2.** The three exact moments of a cuboid in this fifteen-address model determine its three squared edge lengths, including multiplicities, up to permutation.

**Proof.** Solve the triangular system in sequence:


```text
T=(2S₂)/(75),
U=(225T²-8S₄)/(230),
V=(32S₆-825T³+1425TU)/(405).
```


The elementary symmetric quantities determine the monic cubic


```text
x³-Tx²+Ux-V=(x-X)(x-Y)(x-Z).
```


Its multiset of roots is unique. Taking the positive square roots yields the edge lengths, from which all other lengths follow. For input moments belonging to a nondegenerate cuboid, the three roots are positive real numbers. Named axes can be recovered when their permutation is retained. `□`

The second-order and fourth-order moments alone do not always suffice: the triples `(1,4,4)` and `(2,2,5)` share `T=9,U=24` but have different `V=16,20`. The sixth-order moment resolves that ambiguity. For real `X,Y,Z`, the definitions `T=X+Y+Z` and `U=XY+XZ+YZ` give the exact identity

```text
T²-3U = X²+Y²+Z²-XY-XZ-YZ
      = [(X-Y)²+(X-Z)²+(Y-Z)²]/2.
```

Consequently, `T²-3U ≥ 0`, with equality if and only if `X=Y=Z`. In that symmetric case the squared edge lengths are already uniquely determined by `T`: `X=Y=Z=T/3`. In the general case, Theorem 2 uses all three moments to recover the multiset of squared edge lengths.

### 5.3. Complete substitution of the single parameter

Substituting the three polynomials of Section 3 into the moment system gives


```text
S₂=(225m²+150)/(2),
S₄=(1335m⁴+2700m²+670)/(8),
S₆=(9855m⁶+35190m⁴+25830m²+3750)/(32).
```


The cubic factorizes exactly:


```text
x³-(3m²+2)x²+(3m⁴+1)x-(m³-m)²
   =[x-(m-1)²][x-m²][x-(m+1)²].
```


Within the known consecutive-edge family, even the second-order moment is sufficient to recover `m`:


```text
m=√((2S₂-150)/(225)),     m ≥ 2.
```


This is a constructive direct and inverse system: a specified admissible parameter produces the full metric register, and a compatible moment input recovers its dimensions.

### 5.4. Exact reconstruction of the first example

For `(a,b,c)=(9,10,11)`, the independent enumeration of the address pairs yields:

| Pair group | Number | `S₂` | `S₄` | `S₆` |
|:---|---:|---:|---:|---:|
| External | 28 | 4832 | 979248 | 223250480 |
| Internal | 21 | 1057 | `262815/4` | `79465543/16` |
| Transition | 56 | 5436 | 657632 | `181658769/2` |
| Total | 105 | 11325 | `6810335/4` | `5104743375/16` |

The inverse calculation yields `T=302`, `U=30001`, `V=980100`. Therefore


```text
x³-302x²+30001x-980100=(x-81)(x-100)(x-121).
```


The reconstructed edge squares are `(81,100,121)`; the other squares are `(181,202,221,302)`. This recovers every value shown at the beginning of the publication.

For `m=7`, the independent second example gives


```text
(S₂,S₄,S₆)=(11175/2,3338305/8,1245191505/32),
(T,U,V)=(149,7204,112896),
x³-149x²+7204x-112896=(x-36)(x-49)(x-64).
```


Its exact lengths are `(6,7,8,√85,10,√113,√149)`.

### 5.5. Symmetric reconstruction and phase scaling

For the unit cube, the distance-square distribution is:

| `L²` | Count |
|---:|---:|
| `1/4` | 6 |
| `1/2` | 36 |
| `3/4` | 8 |
| 1 | 15 |
| `3/2` | 24 |
| 2 | 12 |
| 3 | 4 |
| Total | 105 |

This produces `(S₂,S₄,S₆)=(225/2,1335/8,9855/32)`. The forward phase `L ↦ √2 L` yields `(225,1335/2,9855/4)`, and inverse extraction yields `T=6,U=12,V=8`. The cubic is `(x-2)³`, so the seven squared lengths are `(2,2,2,4,4,4,6)` and the corresponding lengths are `(√2,√2,√2,2,2,2,√6)`. The four closure equations hold exactly. Its surface area is 12 and its volume is `2√2`.

## 6. Pathology of the static lattice: exact statement and proof

The research uses the term **Pathology of Static Lattices** for the failure of universal metric closure when a fixed positive node separation is imposed on a complete Euclidean construction and its subdivisions. This concerns the representational domain, not a defect in integer arithmetic.

### 6.1. The elementary obstruction: zero and one

Consider the four integer-coordinate vertices `(0,0),(1,0),(0,1),(1,1)`. The exact side length is 1, the diagonal is `√2`, its half is `1/√2`, and the center is `(1/2,1/2)`.


```text
0,1 ∈ ℤ;     1/2,√2,(1)/(√2) ∉ ℤ.
```


The diagonal is irrational: if `√2=p/q` for coprime positive integers, then `p²=2q²` forces `p` even, and substitution forces `q` even, a contradiction. The same prime-divisibility argument with 3 proves that `√3` is irrational.

For a unit cube the seven length values are `(1,1,1,√2,√2,√2,√3)`, with squared values `(1,1,1,2,2,2,3)`. Scaling a cube with positive integer side `n` gives `(n,n,n,n√2,n√2,n√2,n√3)`. The irrational ratios remain unchanged. Thus the integer metric is not closed under the geometry generated by its own unit elements.

### 6.2. A general fixed-spacing theorem

**Theorem 3.** No set of geometric nodes with a fixed positive minimum separation can exactly represent all distances produced by repeated bisection of a nonzero edge of a cuboid. In particular, it cannot retain the entire metric refinement or continuous collapse trajectory as distances between its nodes.

**Proof.** Let `ε>0` be a lower bound on the separation of distinct nodes. Take a nonzero edge of length `A` represented by its endpoints. Repeated bisection produces exact positive distances


```text
Aₙ=(A)/(2ⁿ),     n=0,1,2,….
```


Select an integer `n>log₂(A/ε)` with `n ≥ 1`. Then `0<Aₙ<ε`. It cannot be the distance between two distinct nodes by the separation hypothesis, and it cannot be the distance from a node to itself because it is positive. This proves the obstruction for every fixed `ε>0` and every positive `A`. `□`

The same argument holds for the exact example in Section 1, with `A=9`, or for any of its three edges. Increasing the resolution merely changes `ε`; a further subdivision produces the same obstruction. The underlying cuboid continues to exist as an exact Euclidean object throughout the admissible geometric construction. The proof does not rely on approximations or on a failed numerical search.

A Cartesian integer grid can place the eight vertices of the 9-by-10-by-11 cuboid at integer coordinates and encode its algebraic distances symbolically. The obstruction is to **universal exact node-distance closure**, not to the ability to label vertices or calculate distances. This distinction is essential to the statement of the result.

### 6.3. Reciprocal motion and collapse without loss of the product

An additional exact obstruction comes from the reciprocal arithmetic branch of the research. Set


```text
u₀=50,     v₀=121/2,     u₀v₀=55²=3025.
```


With forward and reciprocal steps,


```text
uₜ=50 2^(-t),     vₜ=(121/2) 2^t.
```


For every integer `t` their product remains 3025. The cross-relations are


```text
√(u₋ₜvₜ)=55 2^t,    √(uₜv₋ₜ)=55 2^(-t),
```



```text
u₋ₜuₜ=2500,     v₋ₜvₜ=(121/2)².
```


The same product admits an exact rational approach to equilibrium. For every positive integer `n`, define


```text
uₙ=55(n)/(n+1),     vₙ=55(n+1)/(n).
```


These form a separate parametrization of the invariant curve `uv=3025`. The distance-like difference is


```text
Aₙ=2(vₙ-uₙ)=(110(2n+1))/(n(n+1)).
```


Since `0<Aₙ<220/n`, for every fixed positive `ε` there is an integer `n>220/ε` for which `Aₙ` is positive and smaller than `ε`. Nevertheless `uₙvₙ=3025` exactly for the entire sequence. At equilibrium `u=v=55`, the difference becomes zero while the product remains nonzero.

For either positive branch define the three triangle lengths `a=2|v-u|`, `b=220`, `d=2(u+v)`. Then


```text
d²-a²=16uv=16 · 3025=220²=b².
```


At `n=10`, the rational branch gives `(u,v)=(50,121/2)` and `(a,b,d)=(21,220,221)`. Thus `21²+220²=221²` exactly. At `t=1,2` the dyadic branch gives `(192,220,292)` and `(459,220,509)`. The limiting configuration is `(0,220,220)`, and returning to the finite parameter recovers the nonzero lengths exactly. A fixed minimum spacing cannot retain the whole approach to equilibrium, even though the identity holds everywhere and selected states are integer-valued.

## 7. The 000 principle: conservation of labeled relationships

The 000 principle is the project name for the following structural rule: metric contraction can merge positions and eliminate distances without requiring removal of their original address labels. In the spatial map 000 is the center; in the reciprocal-motion record it also denotes the chosen initial reference state. These are distinct uses of the same project notation.

### 7.1. Exact dimensional transitions

Define the family of metric maps `P(u,v,w)=(au,bv,cw)/2`. When one or more dimensions are set to zero, some addresses map to identical physical positions. Keep every original label and all 105 unordered label pairs.

![The 15-address map under successive axis projections. Numbers beside coincident positions denote the multiplicity of original labels.](figures/collapse.png)

| State | Nonzero axes | Positions | Nonzero pairs | Zero pairs |
|:---|---:|---:|---:|---:|
| 3D | 3 | 15 | 105 | 0 |
| 2D | 2 | 9 | 98 | 7 |
| 1D | 1 | 3 | 75 | 30 |
| 000 | 0 | 1 | 0 | 105 |

**Proof of the counts.** In 2D the four projected corners have multiplicity 2, the center has multiplicity 3, and four side centers each have multiplicity 1. Thus there are `4+1+4=9` positions and `4C(2, 2)+C(3, 2)=7` zero pairs. In 1D each of three positions has five labels, giving `3C(5, 2)=30` zero pairs. In the fully collapsed state all 15 labels share one position, giving `C(15, 2)=105` zero pairs. Subtracting each zero count from 105 proves the remaining entries.


```text
15 → 9 → 3 → 1,    105=98+7=75+30=0+105.
```


In 1D the three groups of five give 50 half-edge pairs, 25 full-edge pairs and 30 zero pairs. Hence the initial numerical identity returns from the geometry itself:


```text
105=50+25+30=50+55.
```


The 105-pair register is preserved as a labeled combinatorial object. Its metric realization changes.

### 7.2. Exact algebraic collapse criterion

**Theorem 4.** For any nonnegative squared dimensions `X,Y,Z` in the fifteen-address model,


```text
S₂²-50S₄=2875/2(XY+XZ+YZ).
```


**Proof.** Substitute the formulas in Section 5:


```text
S₂²-50S₄=(5625T²)/(4)-(50(225T²-230U))/(8)
=2875/2U.
```


For nonnegative `X,Y,Z`, the right-hand side vanishes if and only if `XY=XZ=YZ=0`. Hence at most one direction remains nonzero. If `S₂>0`, exactly one axis remains; if `S₂=0`, all three vanish. `□`

For a single surviving edge of length `A>0` the 1D register also gives


```text
S₂=25A²+50(A/2)²=75A²/2,
S₄=25A⁴+50(A/2)⁴=225A⁴/8.
```


The normalized criterion is therefore independent of the surviving scale:


```text
(S₄)/(S₂²)=1/50,     (√(S₄))/(S₂)=(√2)/(10).
```


At complete 000 the moments are all zero, so the ratio itself is undefined; the polynomial identity still holds. The criterion is exact and does not require a numerical tolerance.

### 7.3. Direct and inverse motion

For a common positive scale `λ`, all distances transform as `L ↦ λ L`. Consequently `S₂ₖ ↦ λ^(2k)S₂ₖ`, and division by the nonzero factor reconstructs the original moments. For the dyadic inverse branch, `λₙ=2^(-n/2)`, so


```text
2ⁿ S_(2,n)=S_(2,0),    2²ⁿS_(4,n)=S_(4,0),    2³ⁿS_(6,n)=S_(6,0).
```


At full collapse the labeled register can be retained, together with the original parameter `m` (or the original moments and the necessary axis information). The constructive rule then recovers the original configuration. Exact reversal through the singular state uses the preserved metric information; zero distances alone do not distinguish the different initial dimensions. This is the explicit mathematical specification of address preservation and inverse reconstruction.

## 8. Planes, joints and angular collapse

### 8.1. The complete 23-plane register

Consider distinct planes containing at least four of the fifteen normalized addresses. Their equations, address counts and pair incidences are:

| Plane family | Equations | Planes | Labels/plane | Pair incidences |
|:---|:---|---:|---:|---:|
| External faces | `u,v,w=±1`, one axis at a time | 6 | 5 | 60 |
| Central rhombi | `u=0,v=0,w=0` | 3 | 5 | 30 |
| Diagonal sections | `u=± v,u=± w,v=± w` | 6 | 7 | 126 |
| Oblique sections | `± u± v± w=1` | 8 | 6 | 120 |
| Total | | 23 | | 336 |

Completeness can be checked by the finite exact algorithm: take each of the `C(15, 3)=455` unordered triples; discard collinear triples; form a plane normal by the cross product of two difference vectors; reduce the integer plane coefficients by their greatest common divisor and fix the leading sign. Count the addresses satisfying each distinct equation and retain those with at least four. The included verifier implements these operations directly. Any qualifying plane contains three noncollinear addresses: a line in the normalized set contains at most three points (each coordinate takes at most three distinct values, and a nonconstant coordinate is injective along the line). Thus no qualifying plane is omitted. The result is exactly the displayed four families. For positive dimensions the physical map is an invertible diagonal linear map, which preserves these incidences.

The pair incidence balance is


```text
336=24 · 2+36 · 3+45 · 4.
```


There are 24 distinct pairs appearing in two planes, 36 in three, and 45 in four. Counting each pair once gives `24+36+45=105`. The planes themselves have `C(23, 2)=253` pairwise relations:

| Shared address count | Plane pairs | Shared address-pair incidences |
|---:|---:|---:|
| 0 (parallel planes) | 13 | 0 |
| 1 | 42 | 0 |
| 2 | 96 | 96 |
| 3 | 102 | 306 |
| Total | 253 | 402 |

The double-counting identity is


```text
402=96+3 · 102=24C(2, 2)+36C(3, 2)+45C(4, 2).
```


Here a shared address pair means a pair of original labels, not a claim that all infinite plane intersections are physical edges. The full planes and intersection registers are published in the data directory.

### 8.2. The initial planar angular structure

A square with its four corners, side midpoints and center yields nine positions. The diamond connecting the four side midpoints and the central horizontal and vertical lines subdivide the square into eight right isosceles triangles. The triangular angles consist of sixteen `45°` angles and eight `90°` angles:


```text
16 · 45°+8 · 90°=1440°=8 · 180°.
```


There are 36 unordered point pairs and `9C(8, 2)=252` unordered pairs of outgoing rays. The 24 triangular angles counted above are a particular subset, not the entire ray-pair register.

### 8.3. Exact angular computation in the cuboid

Each of the fifteen addresses has fourteen outgoing labeled rays. Taking unordered pairs of distinct rays at every center gives


```text
15C(14, 2)=1365.
```


For two nonzero normalized difference vectors `u,v`, let


```text
Q(u)=Xuₓ²+Yu_y²+Zu_z².
```


The common factor `1/4` in the physical metric cancels, giving


```text
cosθ=(Xuₓvₓ+Yu_yv_y+Zu_zv_z)/(√(Q(u)Q(v))).
```


Each angle can be classified exactly by the sign of its weighted scalar product and the rational value of `cos²θ`, without approximating inverse trigonometric functions. For equal positive edges, there are exactly 17 classes:

| Sign of cosine | `cos²θ` | Count |
|:---:|---:|---:|
| + | 1 | 38 |
| + | 8/9 | 48 |
| + | 3/4 | 144 |
| + | 25/36 | 24 |
| + | 2/3 | 168 |
| + | 1/2 | 144 |
| + | 4/9 | 24 |
| + | 1/3 | 144 |
| + | 1/4 | 168 |
| + | 1/6 | 48 |
| + | 1/9 | 24 |
| + | 1/12 | 48 |
| 0 | 0 | 216 |
| - | 1/9 | 12 |
| - | 1/4 | 48 |
| - | 1/3 | 48 |
| - | 1 | 19 |
| Total | | 1365 |

The full register includes collinear ray pairs (`0°` and `180°`). The square-root and cosine expressions give exact angles; the counts are obtained by the same integer address enumeration as the metric moments.

### 8.4. Collapse of an angular joint

For the two planar rays `(a,b)` and `(a,-b)`, the general formula becomes


```text
cosθ=(a²-b²)/(a²+b²),     sin²θ=(4a²b²)/((a²+b²)²).
```


For `a,b>0`, equivalently `θ=2arctan(b/a)`. At `a=b` the angle is `90°`. For fixed positive `a`, contraction `b → 0` gives `θ → 0°`. For fixed positive `b`, contraction `a → 0` gives `θ → 180°`. If one of the individual ray vectors vanishes, its angle with another ray is undefined. Thus angular change and loss of angular definition follow from the exact same metric transformation that governs pair distances.

### 8.5. Conservation of the complete angular register

If an address belongs to a position of multiplicity `k`, then it has `15-k` nonzero outgoing rays, hence `C(15-k, 2)` defined angle combinations. In 2D this yields `8C(13, 2)+3C(12, 2)+4C(14, 2)=1186`. In 1D it yields `15C(10, 2)=675`. In 000 it yields zero. The original address combinations are retained:

| Original groups | 3D | 2D | 1D | 000 |
|:---|---:|---:|---:|---:|
| Defined angles | 1365 | 1186 | 675 | 0 |
| Undefined angles | 0 | 179 | 690 | 1365 |
| Rank-2 plane images | 23 | 15 | 0 | 0 |
| Rank-1 line images | 0 | 8 | 20 | 0 |
| Rank-0 point images | 0 | 0 | 3 | 23 |


```text
1365=1186+179=675+690=0+1365.
```


The plane image counts follow by projecting the complete plane address sets and computing the rank of their difference vectors. The verifier publishes the exact collapse register. This preserves the 23 original plane groups, even when several images coincide.

## 9. Arithmetic classification of the constructed family

The exact construction establishes integer squared lengths for every integer `m ≥ 2`. The arithmetic of the seven lengths themselves can also be classified in part by a single inequality. In particular, the two face diagonals `d` and `g` cannot both be integers in this family.

**Theorem 5.** For every integer `m ≥ 2`, the consecutive-edge family has no member in which all seven lengths are integers.

**Proof.** The relevant squared diagonals are `d²=2m²-2m+1` and `g²=2m²+2m+1`. Direct comparison with `m²` and `4m²` gives `m<d,g<2m` for `m ≥ 2`. Therefore `2m<g+d<4m`. Since `g²-d²=4m`,


```text
1<g-d=(4m)/(g+d)<2.
```


The difference of two integers cannot lie strictly between 1 and 2. Thus at least one of `d,g` is noninteger for every admissible parameter. `□`

This conclusion is an exhaustive algebraic classification of the specified family with respect to the historical perfect-cuboid condition of seven positive integer lengths. It is independent of how large the parameter is or how many candidates are enumerated. The exact cuboid construction, the fixed-spacing obstruction and the collapse criterion concern the distinct geometric and metric properties established in Theorems 1–4.

## 10. Verification and reproducibility

The public verifier uses only Python's standard library, integer arithmetic and rational fractions. It contains the normalized address coordinates, the explicit geometric distance rule and direct independent enumeration. It does not call Q, import Q source code or implement the private Q dynamics.

From the repository root, run:

```sh
python verify.py --limit 1000
```

This command regenerates the ten public data files in `data/`. To reproduce them without modifying the publication files, use a separate output directory and compare the results:

```sh
python verify.py --limit 1000 --out /tmp/symphony-verification
diff -r data /tmp/symphony-verification
sha256sum -c SHA256SUMS.txt
```

An empty `diff` output indicates identical generated files. All listed SHA-256 checks must pass against the distributed publication files. Run the verifier without Python's `-O` option, so that its assertions remain enabled.

The verification executed for this publication checks all 999 integer parameter values from 2 through 1000 inclusive and all 64 squared-dimension triples in `{0,1,2,3}³`. It checks the expanded polynomial formulas against direct enumeration of 105 pair distances, inverts the moments, checks the symmetric equality condition of Section 5.2 and the example of moment ambiguity, verifies the collapse criterion, classifies the planes and angles, and checks the family-specific diagonal inequality using exact squares. Every check passed. The finite test corroborates the implementation; the algebraic proofs establish the general statements for their entire stated domains.

| File | Contents |
|:---|:---|
| `data/points.csv` | Fifteen normalized addresses |
| `data/segments_m10.csv` | All 105 pair records, exact powers and plane multiplicities for the first example |
| `data/planes.csv` | Twenty-three plane equations and memberships |
| `data/plane_junctions.csv` | All 253 plane-pair incidences |
| `data/angles_cube.csv` | All 1365 angles in the symmetric model |
| `data/angles_m10.csv` | All 1365 angles in the first example |
| `data/angle_classes.csv` | Exact 17-class distribution |
| `data/collapse.csv` | Dimensional, metric and angular counts |
| `data/parameter_cases.csv` | 999 parameter examples and exact moments |
| `data/verification.json` | Machine-readable verification summary |

## 11. Research conclusion

The unified parameter rule constructs the full cuboid from one integer parameter. The 15-address system specifies all 105 relationships, the three metric moments determine the squared edge dimensions uniquely up to permutation, and the cube root gives the common volume-equivalent scale. The exact criterion `S₂²-50S₄=(2875/2)U` identifies dimensional collapse to at most one nonzero axis. The 000 principle retains the original address and angular registers through changes of metric rank. The fixed-spacing theorem establishes that a static discrete lattice with positive minimum node separation cannot retain the entire exact geometric refinement or collapse trajectory, even for a single cuboid.

**A restriction of metric representation is not a restriction on the existence of the Euclidean object.** The exact constructions and proofs in this publication express that distinction in explicit arithmetic, rather than treating noninteger distances as calculation errors.

## Research provenance and disclosure

This public mathematical report consolidates the recorded work in the following SYMPHONY protocols and the subsequent single-parameter construction developed on December 17, 2026:

- Q–OBS–01, *Q Cuboid: Observation Protocol*, December 16, 2026, sections 1–3 (recorded count sequence).
- Q–MATH–01, *Q Cuboid: Scaling Law*, December 16, 2026, sections 1–4 (exact scale correspondences).
- Q–MATH–02, *Q Cuboid Structure: Correspondence 24*, December 16, 2026, sections 2–6 (address structure and reciprocal transformation).
- Q–RD–02, *Q: Complete Map of the Cuboid Structure*, December 17, 2026, pages 2–14 (counts, joint coefficients, moment derivation and symmetric solution).
- Q–RD–03, public parameter-family and collapse calculations, December 17, 2026 (consolidated in this publication).

The sources above are identified for provenance. The proprietary Q equations, computational architecture, implementation, private reports and raw experimental records are not part of the public repository. The mathematical definitions, proofs, exact datasets and independent verification required to reproduce the public results are included here.

**Asvad Khadzhimuradov**  
SYMPHONY Research Project | Q–000  
December 17, 2026

## 12. Scope and public note

Theorem 5 closes the consecutive-edge family `(m-1, m, m+1)` for every integer `m ≥ 2` with respect to the seven-integer-length condition. It neither asserts nor implies that a perfect cuboid cannot exist outside this family. The general perfect-cuboid existence question over arbitrary positive integer triples `(a,b,c)` remains open (see [Perfect Cuboid, Wolfram MathWorld](https://mathworld.wolfram.com/PerfectCuboid.html), accessed December 18, 2026).

Theorem 3 concerns a fixed positive minimum separation between geometric nodes and the impossibility of representing an entire exact refinement or continuous collapse trajectory as distances between those nodes. It is not a general nonexistence theorem for integer cuboids, and it does not rule out symbolic arithmetic or searches over arbitrary integer triples.

**Public note.** Another few quintillion candidates, or even millions of years of searching, would not alter the algebraic conclusion for the family in Theorem 5 or the fixed-spacing obstruction in Theorem 3. This is a rhetorical observation about the independence of the proofs from the size of an enumeration, not a measured search total, a runtime estimate, or a claim that searches outside the stated family are futile.

**Edition note.** Release v0.0.3 includes the English and German PDF editions linked above. This README preserves the detailed mathematical exposition from v0.0.2.
