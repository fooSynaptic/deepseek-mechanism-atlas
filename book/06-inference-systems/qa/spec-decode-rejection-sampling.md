# Why speculative sampling preserves the target distribution

> [← Atlas contents](../../00-introduction/02-guide.md)

Suppose the draft model favors a token more often than the target would. How do we correct that bias without throwing away every proposal? Hold the accepted prefix fixed and call the draft distribution $q$ and the target distribution $p$. To recover $p$, we’ll count the two ways a token $x$ can reach the output. Either we accept it directly or we draw it as a replacement after a rejection.

## Two disjoint events

Draw $X$ from $q$ and independently draw $U$ uniformly on $[0,1]$. Let $\alpha(x)$ be the conditional probability of accepting a proposal of $x$.

$$
E_{\mathrm{acc}}(x) \;=\; \{ X = x \;\land\; U \le \alpha(x) \}.
$$

$$
E_{\mathrm{rej}}(x) \;=\; \{ \text{rejection} \} \;\land\; \{ X' = x \},
$$

In the first event, the draft has to propose $x$ and pass the acceptance test. In the second, we don’t care which token failed the test. We only need the replacement $X'$ to equal $x$.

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

Take a draft that chooses the first of two tokens 80% of the time, $q=(0.8,0.2)$, when the target wants an even split, $p=(0.5,0.5)$. Out of 100 proposals on average, we keep 50 copies of the first token and all 20 of the second. That accounts for $(0.5,0.2)$ of the output probability. The remaining $0.3$ goes entirely to the second token through replacements, bringing us back to $(0.5,0.5)$.

Apply the same argument conditional on each accepted prefix. At the first rejection, invalidate later draft states and start again from the corrected sequence.