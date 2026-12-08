# Why speculative sampling preserves the target distribution

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Fix the accepted prefix. The draft distribution is $q$ and the target distribution is $p$. We want the final token to have law $p$ even when the models disagree. A particular output $x$ can arrive directly through acceptance or through a correction after rejection.

## Two disjoint events

Draw $X$ from $q$ and independently draw $U$ uniformly on $[0,1]$. Let $\alpha(x)$ be the conditional probability of accepting a proposal of $x$.

$$
E_{\mathrm{acc}}(x) \;=\; \{ X = x \;\land\; U \le \alpha(x) \}.
$$

$$
E_{\mathrm{rej}}(x) \;=\; \{ \text{rejection} \} \;\land\; \{ X' = x \},
$$

The first event requires both the proposal and a successful uniform test. In the second event the rejected token can be any token. The replacement $X'$ is what has to equal $x$.

$$
P\bigl(E_{\mathrm{acc}}(x)\bigr)=P(X{=}x)\cdot P(U\le\alpha(x)\mid X{=}x)=q(x)\,\alpha(x).
$$

$$
\pi(x)=P\bigl(E_{\mathrm{acc}}(x)\bigr)+P(\mathrm{reject})\,p_{\mathrm{resample}}(x).
$$

Expanding the conditional probability makes the factor of $q(x)$ explicit.

$$
P\bigl(E_{\mathrm{acc}}(x)\bigr)
= P(X{=}x) \cdot P(U \le \alpha(x) \mid X{=}x)
= q(x)\,\alpha(x).
$$

$$
\pi(x)
= \underbrace{P\bigl(E_{\mathrm{acc}}(x)\bigr)}_{q(x)\alpha(x)}
+ \underbrace{P(\mathrm{reject})\cdot p_{\mathrm{resample}}(x)}_{\text{resampling after rejection}}.
$$

## Accept the shared probability mass

We can keep at most the smaller of the available draft mass and the desired target mass at each token. Retaining all of that overlap minimizes rejection under this coupling.

$$
q(x)\,\alpha(x) = \min\bigl(q(x),\, p(x)\bigr).
$$

$$
\alpha(x) = \min\!\left(1,\ \frac{p(x)}{q(x)}\right).
$$

Only evaluate the ratio at a proposed token, where $q(x)>0$. A token that the draft never produces can still appear through correction.

## Allocate the missing mass

$$
p(x) - \min\bigl(q(x),p(x)\bigr) = \max\bigl(0,\, p(x) - q(x)\bigr).
$$

$$
p_{\mathrm{resample}}(x) = \frac{\max\bigl(0,\, p(x) - q(x)\bigr)}{Z}, \qquad Z = \sum_{x'} \max\bigl(0,\, p(x') - q(x')\bigr).
$$

The normalizer $Z$ is exactly the probability of rejection. If $p=q$, it vanishes and the correction branch is never taken.

$$
\min(a,b) + \max(0,\, a-b) = a.
$$

$$
P(\mathrm{reject}) = 1 - \sum_x q(x)\,\alpha(x) = 1 - \sum_x \min\bigl(q(x),p(x)\bigr) = Z.
$$

$$
\pi(x) = \underbrace{q(x)\,\alpha(x)}_{\min(q,p)} + \underbrace{P(\mathrm{reject})\cdot p_{\mathrm{resample}}(x)}_{Z \cdot \frac{\max(0,p-q)}{Z}} = \min\bigl(q(x),p(x)\bigr) + \max\bigl(0,\, p(x)-q(x)\bigr) = p(x).
$$

For example, let $q=(0.8,0.2)$ and $p=(0.5,0.5)$. Acceptance contributes $(0.5,0.2)$. The remaining 0.3 goes entirely to the second token. The combined output is exactly $(0.5,0.5)$.

Apply the same argument conditional on each accepted prefix. At the first rejection, invalidate later draft states and start again from the corrected sequence.

## Related notes

- [Speculative decoding and DSpark](../04-dspark-speculative-decoding.md)
- [Mechanism questions](../../01-overview/qa/README.md)
- [Is speculative decoding limited by memory or arithmetic?](spec-decode-compute-vs-memory-bound.md)
