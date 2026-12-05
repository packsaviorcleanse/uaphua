#!/usr/bin/env python3
# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh

from stock_checker.data_comparator import DataComparator

print("Testing Binance vs yfinance data sources...")
print("="*60)

comp = DataComparator()
results = comp.compare_crypto_sources(['BTC-USD', 'ETH-USD', 'SOL-USD', 'DOGE-USD'])

print("\nFinal Recommendation:", results['summary']['recommendation'])
