# Rules
- I write all C++ under Projects/. Give hints and review; don't write or edit it unless I say "write it".
- You may edit Python scripts, build files and config, but show me the diff first.
- Never commit, push, reset, delete files or rewrite history unless I ask.
- Never read or print .env. Never commit market data.
- Explain why before syntax. Keep replies short.

# Current work: Phase 2, C++ backtest engine
- Goal: reproduce Projects/ORB/orb_trades.csv from Projects/ORB/spy_5min.csv.
- Match: same trade count and order; identical entry_time, exit_time, side and result; price and pnl within 1e-6.
- Rules are in Projects/ORB/orb_backtest.py: range 9:30-9:45, entries 9:45-16:00, $2 target, $1 stop, max 3 trades a day, stop wins if one bar hits both.
- Phase 1 (Projects/Limit_Order_Book) is closed. Don't change it without asking.
- Next: export the bars, then the Bar struct and CSV reader.