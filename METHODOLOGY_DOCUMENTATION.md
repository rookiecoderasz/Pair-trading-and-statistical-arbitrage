# Statistical Arbitrage Analysis - Mathematical Documentation

## Subtask A: Correlation Analysis

### Mathematical Framework

**Pearson Correlation Coefficient:**
```
ρ(X,Y) = Cov(X,Y) / (σ_X × σ_Y)

Where:
- Cov(X,Y) = E[(X - μ_X)(Y - μ_Y)]
- σ_X = √(E[(X - μ_X)²])
- σ_Y = √(E[(Y - μ_Y)²])
- μ_X, μ_Y = means of X and Y
```

**Implementation Formula:**
```
r = Σ(x_i - x̄)(y_i - ȳ) / √[Σ(x_i - x̄)² × Σ(y_i - ȳ)²]

Where:
- x_i, y_i = individual data points
- x̄, ȳ = sample means
- n = number of observations
```

**Interpretation:**
- r > 0.7: Strong positive correlation (suitable for statistical arbitrage)
- 0.3 < r < 0.7: Moderate correlation
- r < 0.3: Weak correlation (not suitable)

---

## Subtask B: Hierarchical Clustering

### Mathematical Framework

**Ward's Linkage Distance:**
```
d(C_i, C_j) = √(2n_i n_j / (n_i + n_j)) × ||μ_i - μ_j||

Where:
- C_i, C_j = clusters i and j
- n_i, n_j = number of points in clusters
- μ_i, μ_j = cluster centroids
- ||·|| = Euclidean norm
```

**Cluster Variance (Ward's Criterion):**
```
Var(C) = Σ ||x_k - μ_C||² for all x_k ∈ C

Total Variance = Σ Var(C_i) for all clusters C_i
```

**Distance Matrix Construction:**
```
D[i,j] = 1 - |ρ(X_i, X_j)|

Where ρ(X_i, X_j) is the correlation between stocks i and j
```

**Dendrogram Height:**
```
h_k = distance at which clusters merge at step k
```

---

## Subtask C: Mean Reversion Strategy

### Mathematical Framework

**1. Cointegration Testing (Engle-Granger):**

**Step 1 - Cointegrating Regression:**
```
Y_t = α + β × X_t + ε_t

Where:
- Y_t, X_t = price series at time t
- β = hedge ratio (cointegrating coefficient)
- ε_t = residuals (spread)
```

**Step 2 - Augmented Dickey-Fuller Test:**
```
Δε_t = γε_{t-1} + Σδ_i Δε_{t-i} + η_t

H_0: γ = 0 (unit root - no cointegration)
H_1: γ < 0 (stationary - cointegrated)
```

**2. Spread Calculation:**
```
Spread_t = Y_t - β × X_t

Where β is estimated from cointegrating regression
```

**3. Z-Score Transformation:**
```
Z_t = (Spread_t - μ_spread) / σ_spread

Where:
- μ_spread = mean of spread over lookback period
- σ_spread = standard deviation of spread over lookback period
```

**4. Trading Signals:**
```
Signal_t = {
    +1  if Z_t < -2    (buy signal - spread below 2σ)
     0  if -1 ≤ Z_t ≤ 1 (hold - spread within 1σ)
    -1  if Z_t > 2     (sell signal - spread above 2σ)
}
```

**5. Position Sizing:**
```
Position_Y = +1 unit (long position in Y)
Position_X = -β units (short position in X, hedged by β)

Net Position Value = Position_Y × P_Y + Position_X × P_X ≈ 0
```

---

## Risk Management Formulas

**1. Maximum Position Size:**
```
Max_Position = Capital × Risk_Limit / |Z_t|

Where Risk_Limit = maximum percentage of capital per trade (e.g., 5%)
```

**2. Stop Loss Level:**
```
Stop_Loss = Z_threshold × 1.5

Where Z_threshold = entry threshold (typically ±2)
```

**3. Expected Return per Trade:**
```
E[Return] = P(mean_reversion) × Expected_Gain - P(trend) × Expected_Loss

Where:
- P(mean_reversion) = probability of mean reversion
- P(trend) = probability of trend continuation
```

---

## Performance Metrics

**1. Sharpe Ratio:**
```
SR = (μ_p - r_f) / σ_p

Where:
- μ_p = mean portfolio return
- r_f = risk-free rate
- σ_p = portfolio return standard deviation
```

**2. Maximum Drawdown:**
```
MDD = max_t [(Peak_t - Trough_t) / Peak_t]

Where Peak_t = maximum portfolio value up to time t
```

**3. Calmar Ratio:**
```
CR = Annual_Return / |MDD|
```

**4. Information Ratio:**
```
IR = (R_p - R_b) / σ(R_p - R_b)

Where:
- R_p = portfolio return
- R_b = benchmark return
- σ(R_p - R_b) = tracking error
```

---

## Statistical Tests

**1. Jarque-Bera Test for Normality:**
```
JB = (n/6) × [S² + (K-3)²/4]

Where:
- S = skewness
- K = kurtosis
- n = sample size
```

**2. Ljung-Box Test for Autocorrelation:**
```
Q = n(n+2) × Σ[h²_k/(n-k)]

Where h_k = sample autocorrelation at lag k
```

**3. Variance Ratio Test:**
```
VR(k) = Var(k-period returns) / (k × Var(1-period returns))

Under random walk: VR(k) = 1
```
