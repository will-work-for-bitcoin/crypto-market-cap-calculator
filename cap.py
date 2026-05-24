#!/usr/bin/env python3
"""
Crypto Market Cap Calculator - Calculate market capitalizations and metrics
Provides comprehensive market analysis

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""
import json
import urllib.request
import sys
from datetime import datetime

def get_market_metrics():
    """Fetch market metrics"""
    url = "https://api.coingecko.com/api/v3/global"
    req = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read())

def display_metrics():
    """Display market metrics"""
    print("=" * 70)
    print("CRYPTO MARKET CAP CALCULATOR")
    print(f"Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    try:
        data = get_market_metrics()['data']
        
        total_market_cap = data['total_market_cap']['usd']
        total_volume = data['total_volume']['usd']
        btc_dominance = data['market_cap_percentage']['btc']
        
        print(f"\nTotal Crypto Market Cap: ${total_market_cap/1e12:,.2f}T")
        print(f"24h Trading Volume: ${total_volume/1e9:,.2f}B")
        print(f"Bitcoin Dominance: {btc_dominance:.1f}%")
        print(f"Market Cap/Volume Ratio: {total_market_cap/total_volume:.1f}x")
        
        print(f"\nMarket Health Indicators:")
        print(f"  Fear/Greed Index: {data.get('fear_greed_indicator', 'N/A')}")
        print(f"  Active Cryptos: {data['active_cryptocurrencies']}")
        print(f"  Total Markets: {data['markets']}")
        
    except Exception as e:
        print(f"Error: {e}")
    
    print(f"\nBTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")

def main():
    display_metrics()

if __name__ == "__main__":
    main()
