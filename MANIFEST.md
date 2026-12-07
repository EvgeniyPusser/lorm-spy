# Level Manifest

| Action                                                                           | Level          | Who authorizes          | Why this level                                           |
|----------------------------------------------------------------------------------|----------------|-------------------------|----------------------------------------------------------|
| Know the instrument and the account (SPY, paper account balance, open positions) | L0             | Nobody needed           | Read-only map of the world the program acts in           ||
| Download SPY prices                                                              | L1             | Nobody needed           | Read-only, changes nothing                               |
| Check data freshness and gaps                                                    | L1             | Nobody needed           | Read-only, warns when data is stale                      |
| Forecast next-day range                                                          | L2             | Nobody needed           | Conclusion only; states confidence and evidence          |
| Estimate probability SPY rises in 5 days                                         | L2             | Nobody needed           | Conclusion only; shows calibration of past forecasts     |
| Explain a market move                                                            | L2             | Nobody needed           | Conclusion only; cites the data it is based on           |
| Propose a trade (entry, stop, position size)                                     | L3             | Human decides           | Suggestion only; shows risk in $, undo, and "do nothing" |
| Propose "do nothing" when confidence is low                                      | L3             | Human decides           | Default proposal when there is no signal                 |
| Open a position in SPY (paper account)                                           | L4             | Human, each time        | Changes the account; approval logged: who, what, when    |
| Increase an open position                                                        | L4 (permanent) | Human, each time        | Adds risk; never moves to L5                             |
| Close a position early                                                           | L4             | Human, each time        | Changes the account; approval logged                     |
| Move stop-loss to breakeven                                                      | L4             | Human, each time        | Candidate for L5 after a track record                    |
| Close a position when the stop-loss is hit                                       | L5 (planned)   | Policy `stop_policy_v1` | Reversible, verifiable, bounded; reduces risk only       |
## Demotion rules

Any L5 action drops back to L4 automatically if:

1. Drawdown of the paper account exceeds 5%
2. A human undoes an action taken under the policy
3. The result does not match what the proposal promised
4. Market data is stale or has gaps (more than 4 days)
5. Forecast confidence falls below the threshold
6. The policy has expired or was revoked

Promotion to a higher level is always a human decision. The program may only suggest it.