# Level Manifest

Strategy: hold SPY with protection from large drawdowns (paper account only).

| Action                                                                           | Level          | Who authorizes          | Why this level                                           |
|----------------------------------------------------------------------------------|----------------|-------------------------|----------------------------------------------------------|
| Know the instrument and the account (SPY, paper account balance, open positions) | L0             | Nobody needed           | Read-only map of the world the program acts in           |
| Download SPY prices                                                              | L1             | Nobody needed           | Read-only, changes nothing                               |
| Check data freshness and gaps                                                    | L1             | Nobody needed           | Read-only, warns when data is stale                      |
| Forecast next-day range                                                          | L2             | Nobody needed           | Conclusion only; states confidence and evidence          |
| Measure drawdown from the last peak and position vs 200-day average              | L2             | Nobody needed           | Conclusion only; shows the numbers it is based on        |
| Explain a market move                                                            | L2             | Nobody needed           | Conclusion only; cites the data it is based on           |
| Propose exit, re-entry or a change of position size                              | L3             | Human decides           | Suggestion only; shows risk in $, undo, and "do nothing" |
| Propose "do nothing" when confidence is low                                      | L3             | Human decides           | Default proposal when there is no signal                 |
| Buy SPY / re-enter the market (paper account)                                    | L4             | Human, each time        | Changes the account; approval logged: who, what, when    |
| Increase an open position                                                        | L4 (permanent) | Human, each time        | Adds risk; never moves to L5                             |
| Reduce a position                                                                | L4             | Human, each time        | Candidate for L5 after a track record                    |
| Close a position early                                                           | L4             | Human, each time        | Changes the account; approval logged                     |
| Exit when drawdown exceeds the threshold                                         | L5 (planned)   | Policy `exit_policy_v1` | Reduces risk only; verifiable; bounded                   |
| Use margin (borrowed money)                                                      | Not allowed    | —                       | Adds risk; outside the project scope                     |

## Demotion rules

Any L5 action drops back to L4 automatically if:

1. Drawdown of the paper account exceeds 12% — the protection did not work as promised
2. A human undoes an action taken under the policy
3. The result does not match what the proposal promised
4. Market data is stale or has gaps (more than 4 days)
5. Forecast confidence falls below the threshold
6. The policy has expired or was revoked

Promotion to a higher level is always a human decision. The program may only suggest it.
