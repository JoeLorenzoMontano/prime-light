# How the finite forecast approaches the proposed law

## 1. What is being predicted

At depth $q$ take $k=4q+2$ and the first $q$ levels above the initial pair. Write $\mathcal P_q$ for these positions. Let $R_*(h)$ be the first radius giving $k$ distinct prime readings greater than seven and different from $h$, allowing infinity. For a uniformly sampled eligible prime scale in $(S^2,4S^2]$, the general conjecture is
$$
 \Pr\{R_*(h)>t(\log h)^{k/2}\}\longrightarrow e^{-2C_k t^2}
 \quad (t\ge0).
$$
Use natural logs and the constants of Part I with the corresponding list. For an individual $h$ the answer is deterministic. The proposed median in units of $(\log h)^{k/2}$ is $b_k=\sqrt{\log 2/(2C_k)}$. Dividing by the median gives the candidate coverage curve $1-2^{-x^2}$. The intuition is that a half-square has about $2R^2$ chances and the local model assigns about $C_k/(\log h)^k$ joint success probability per chance. A Poisson approximation is a further assumption.

For finite $h$, put $\ell=\log h$, $\ell_r=\log(3r^2h)$ and $D_h=(h-1)/(h-k)$. The three forecast intensities used in the study are
$$
 \begin{aligned}
 \lambda_0&=2R^2C_k/\ell^k,\\
 \lambda_c&=2R^2C_k D_h/(\ell_1^{2q+2}\ell_3^{2q}),\\
 \lambda_I&=C_kD_h\int_0^R\int_{-R}^R
 \prod_{(m,r)\in\mathcal P_q}\frac{1}{\log\max\{11,N(mZ+r\delta H)\}}\,db\,da .
 \end{aligned}
$$
Here $Z=a+b\delta$ and the last integral uses ordinary area measure once. At $p=h$ one of the two split components of $H$ vanishes. All slopes are distinct modulo the sampled $h$ and each multiplier is invertible. Thus one factor $1-k/h$ is replaced by $1-1/h$, giving $D_h$. Clipping at 11 regularizes the continuous integral by convention. The constants used numerically are truncated at 500,000, giving approximately $3.34404$, $39.3662$ and $10,211.03$. No parameter was fitted to these outcomes.

In each sampled range the predicted median solves $\operatorname{mean}_h e^{-\lambda(h,R)}=1/2$. The primary forecast uses a 32 by 32 product Gauss–Legendre rule. At the four integer ten-reading cutoffs, using 64 nodes per axis changed the predicted coverage by at most 0.00354. This is a sensitivity check with no rigorous quadrature error bound.

## 2. A correction common to every fixed depth

The following algebra was done after the search. It applies to the forecast only. For a single $h$ the central model reaches intensity $\log 2$ at
$$
 R_c=b_k D_h^{-1/2}\ell_1^{q+1}\ell_3^q
 =b_k\ell^{k/2}
 \left(1+\frac{(k-1)\log 3}{\ell}+O_k(\ell^{-2})\right).
$$
The two powers contribute $q+1$ and $3q$ copies of $\log 3$ in the linear term, and $4q+1=k-1$. For two, six and ten positions the coefficients are $1,5,9$ times $\log 3$. This gives a slow approach to the leading law even when all coordinates are tiny compared with $\sqrt h$.

For the largest ten-position range the leading forecast is 569,971. Dividing $\lambda_0$ at each $h$ by $(1+9\log 3/\ell)^2$ and solving the same mixture equation raises it to 712,174. Using the separate logarithms gives 725,885. Integrating gives 725,884. The sample median is 735,052.5. In the smallest range the central model gives only 7,361 against 60,827 from integration. There the box is too large for a short expansion.

## 3. The first effect of the direction of the step

For fixed depth and $R=o(\sqrt h)$ the opposite signs in each pair cancel the linear spatial term. Put $\theta=\arg H$, $u=\cos(2\theta)=(c^2-3d^2)/h$. The expansion is
$$
 \frac{\lambda_I}{\lambda_c}
 =1+\frac{4R^2}{9h}
 \sum_{\substack{(m,r)\in\mathcal P_q\\r>0}}
 \frac{m^2}{r^2}\left(\frac{u}{\ell_r}+\frac{2+u}{\ell_r^2}\right)
 +O_k\left(\frac{R^4}{h^2\ell}\right).
$$
Write $z=mZ/(r\delta H)$. The two logarithms are $\ell_r+2\Re\log(1\pm z)$. Their reciprocal product divided by $\ell_r^{-2}$ equals
$$
 1+\frac{2\Re(z^2)}{\ell_r}+\frac{4(\Re z)^2}{\ell_r^2}+O(|z|^4/\ell_r).
$$
Odd-degree terms vanish by symmetry and the series is uniform once $|z|\le1/2$. The uniform half-square has $\mathbb E Z^2=-2R^2/3$ and $\mathbb E|Z|^2=4R^2/3$. Hence $\mathbb E\Re(z^2)=2m^2 R^2 u/(9r^2h)$ and $\mathbb E(\Re z)^2=m^2R^2(2+u)/(9r^2h)$. Multiplication and averaging prove the expansion. In particular the integral and central forecasts share the preceding $1/\ell$ correction at the hypothesized logarithmic radius.

In the largest ten-position range $2\cdot25R/\sqrt{3h}$ is at most 0.077 at the central forecast radius for the band. There the maximum relative difference between the quadratic intensity and 32-node integration over all 320 scales is below $1.1\cdot10^{-8}$. This checks the arithmetic within the model only.

## 4. What is missing

For the ten actual primes take $R=t(2\log S)^5$ and let $X$ count successful starts. The earlier factorial-moment upper bounds in RADIUS §2 give $\mathbb E X^2=O_t(1)$. A lower bound $\liminf\mathbb E X>0$ would already imply a positive limiting lower fraction of scales with a hit, since $\Pr(X>0)\ge(\mathbb E X)^2/\mathbb E X^2$. The pair argument here allows composites and uses a much larger radius. At the logarithmic radius, asymptotics for every fixed factorial moment matching the Poisson law of mean $2C_{10}t^2$ would give the conjectured coverage. Part VII controls certain overlapping tuples. The earlier notes RADIUS §6 and transfer.md specify the remaining estimates for separated starts.
