#!/usr/bin/env python3
"""
Example usage script demonstrating the trading bot functionality.

This script shows how to use the trading bot programmatically (not via CLI).
"""
import os
from bot import (
    BinanceFuturesClient,
    BinanceClientError,
    OrderManager,
    ValidationError,
    setup_logging
)

logger = setup_logging("example_usage.log")


def main():
    """Example usage of the trading bot."""
    
    print("\n" + "="*70)
    print("BINANCE FUTURES TRADING BOT - EXAMPLE USAGE")
    print("="*70 + "\n")
    
    # Get credentials from environment
    api_key = os.environ.get('BINANCE_API_KEY')
    api_secret = os.environ.get('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        print("❌ Error: Please set BINANCE_API_KEY and BINANCE_API_SECRET")
        print("   environment variables before running this example.\n")
        return
    
    try:
        # Initialize client
        print("1. Initializing Binance Futures client...")
        client = BinanceFuturesClient(api_key, api_secret)
        print("   ✓ Client initialized\n")
        
        # Test connectivity
        print("2. Testing API connectivity...")
        if client.test_connectivity():
            print("   ✓ Connected to Binance Futures Testnet\n")
        else:
            print("   ❌ Connection failed\n")
            return
        
        # Get server time
        print("3. Fetching server time...")
        server_time = client.get_server_time()
        print(f"   ✓ Server time: {server_time}\n")
        
        # Initialize order manager
        print("4. Initializing order manager...")
        order_manager = OrderManager(client)
        print("   ✓ Order manager ready\n")
        
        # Example 1: Place a MARKET order
        print("="*70)
        print("EXAMPLE 1: MARKET ORDER")
        print("="*70)
        
        try:
            print("\nPlacing MARKET BUY order for 0.001 BTCUSDT...")
            response = order_manager.place_market_order(
                symbol='BTCUSDT',
                side='BUY',
                quantity=0.001
            )
            print(order_manager.format_order_summary(response))
        except Exception as e:
            print(f"❌ Error placing MARKET order: {str(e)}\n")
        
        # Example 2: Place a LIMIT order
        print("\n" + "="*70)
        print("EXAMPLE 2: LIMIT ORDER")
        print("="*70)
        
        try:
            print("\nPlacing LIMIT SELL order for 0.001 BTCUSDT @ 70000...")
            response = order_manager.place_limit_order(
                symbol='BTCUSDT',
                side='SELL',
                quantity=0.001,
                price=70000
            )
            print(order_manager.format_order_summary(response))
        except Exception as e:
            print(f"❌ Error placing LIMIT order: {str(e)}\n")
        
        print("\n" + "="*70)
        print("EXAMPLES COMPLETED")
        print("="*70)
        print("\n📝 Check 'example_usage.log' for detailed logs\n")
        
    except BinanceClientError as e:
        print(f"❌ Binance API Error: {str(e)}\n")
    except Exception as e:
        print(f"❌ Unexpected Error: {str(e)}\n")
        logger.exception("Unexpected error in example script")


if __name__ == '__main__':
    main()
