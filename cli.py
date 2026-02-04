#!/usr/bin/env python3
"""
Command-line interface for Binance Futures Trading Bot.
"""
import argparse
import sys
import os
from typing import Optional

from bot import (
    BinanceFuturesClient,
    BinanceClientError,
    OrderManager,
    ValidationError,
    setup_logging
)

logger = setup_logging()


def get_credentials() -> tuple[str, str]:
    """
    Get API credentials from environment variables.
    
    Returns:
        Tuple of (api_key, api_secret)
        
    Raises:
        ValueError: If credentials not found
    """
    api_key = os.environ.get('BINANCE_API_KEY')
    api_secret = os.environ.get('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        raise ValueError(
            "API credentials not found. Please set BINANCE_API_KEY and "
            "BINANCE_API_SECRET environment variables."
        )
    
    return api_key, api_secret


def print_order_request(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None
):
    """Print order request summary."""
    print("\n" + "="*60)
    print("ORDER REQUEST SUMMARY")
    print("="*60)
    print(f"Symbol:          {symbol}")
    print(f"Side:            {side}")
    print(f"Type:            {order_type}")
    print(f"Quantity:        {quantity}")
    if price is not None:
        print(f"Price:           {price}")
    print("="*60 + "\n")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Binance Futures Trading Bot - Place orders on Binance Futures Testnet',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Place a market buy order
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

  # Place a limit sell order
  python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500

Environment Variables:
  BINANCE_API_KEY      Your Binance API key (required)
  BINANCE_API_SECRET   Your Binance API secret (required)
        """
    )
    
    # Required arguments
    parser.add_argument(
        '--symbol',
        type=str,
        required=True,
        help='Trading symbol (e.g., BTCUSDT, ETHUSDT)'
    )
    
    parser.add_argument(
        '--side',
        type=str,
        required=True,
        choices=['BUY', 'SELL', 'buy', 'sell'],
        help='Order side: BUY or SELL'
    )
    
    parser.add_argument(
        '--type',
        type=str,
        required=True,
        choices=['MARKET', 'LIMIT', 'market', 'limit'],
        dest='order_type',
        help='Order type: MARKET or LIMIT'
    )
    
    parser.add_argument(
        '--quantity',
        type=float,
        required=True,
        help='Order quantity (must be positive)'
    )
    
    # Optional arguments
    parser.add_argument(
        '--price',
        type=float,
        help='Order price (required for LIMIT orders)'
    )
    
    parser.add_argument(
        '--log-file',
        type=str,
        default='trading_bot.log',
        help='Log file path (default: trading_bot.log)'
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    # Update logger with custom log file
    global logger
    logger = setup_logging(args.log_file)
    
    try:
        logger.info("="*60)
        logger.info("Starting Trading Bot CLI")
        logger.info("="*60)
        
        # Get API credentials
        logger.info("Loading API credentials from environment variables")
        api_key, api_secret = get_credentials()
        logger.info("API credentials loaded successfully")
        
        # Initialize client
        logger.info("Initializing Binance Futures client")
        client = BinanceFuturesClient(api_key, api_secret)
        
        # Test connectivity
        logger.info("Testing API connectivity")
        if not client.test_connectivity():
            print("❌ Failed to connect to Binance API")
            logger.error("Connectivity test failed")
            sys.exit(1)
        print("✓ Connected to Binance Futures Testnet")
        
        # Initialize order manager
        order_manager = OrderManager(client)
        
        # Normalize inputs
        symbol = args.symbol.upper()
        side = args.side.upper()
        order_type = args.order_type.upper()
        
        # Print order request summary
        print_order_request(symbol, side, order_type, args.quantity, args.price)
        
        # Validate that price is provided for LIMIT orders
        if order_type == 'LIMIT' and args.price is None:
            print("❌ Error: Price is required for LIMIT orders")
            logger.error("LIMIT order missing price parameter")
            parser.print_help()
            sys.exit(1)
        
        # Place order
        logger.info(f"Placing {order_type} order")
        response = order_manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=args.quantity,
            price=args.price
        )
        
        # Print formatted result
        print(order_manager.format_order_summary(response))
        print(f"✓ Order placed successfully!")
        print(f"✓ Order ID: {response.get('orderId')}")
        print(f"\n📝 Full details logged to: {args.log_file}\n")
        
        logger.info("Order placement completed successfully")
        logger.info("="*60)
        
    except ValueError as e:
        print(f"\n❌ Configuration Error: {str(e)}\n")
        logger.error(f"Configuration error: {str(e)}")
        sys.exit(1)
        
    except ValidationError as e:
        print(f"\n❌ Validation Error: {str(e)}\n")
        logger.error(f"Validation error: {str(e)}")
        parser.print_help()
        sys.exit(1)
        
    except BinanceClientError as e:
        print(f"\n❌ API Error: {str(e)}\n")
        logger.error(f"Binance API error: {str(e)}")
        sys.exit(1)
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user\n")
        logger.warning("Operation cancelled by user")
        sys.exit(0)
        
    except Exception as e:
        print(f"\n❌ Unexpected Error: {str(e)}\n")
        logger.exception("Unexpected error occurred")
        sys.exit(1)


if __name__ == '__main__':
    main()
