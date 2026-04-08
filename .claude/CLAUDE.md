# Pair Trading & Statistical Arbitrage

## Project Context
Statistical arbitrage strategies using cointegration, pairs trading, and mean-reversion signals.

## Active Agent Team: RenTech Pipeline
- **alpha-researcher**: Cointegration testing, spread construction, signal design
- **data-engineer**: Price data pipelines, pair universe construction
- **backtester**: Pair trading backtest with realistic costs and capacity
- **risk-manager**: Pair exposure management, correlation regime monitoring
- **quant-reviewer**: Stationarity checks, look-ahead bias, numerical stability

## Domain-Specific Rules
- Test for cointegration with Engle-Granger AND Johansen tests
- Use rolling cointegration windows (not full-sample)
- Model spread half-life for position sizing
- Account for pair breakdowns (structural breaks)
- Include short borrow costs in P&L
- Monitor eigenvalue ratios for regime detection
