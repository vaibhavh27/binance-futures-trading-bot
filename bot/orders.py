"""Order placement and management functionality."""
from typing import Dict, Any, Optional

from .client import BinanceFuturesClient, BinanceClientError
from .validators import validate_order_params, ValidationError
from .logging_config import setup_logging

logger = setup_logging()


class OrderManager:
    """
    Manages order placement on Binance Futures.
    """
    
    def __init__(self, client: BinanceFuturesClient):
        """
        Initialize order manager.
        
        Args:
            client: Binance Futures client instance
        """
        self.client = client
        logger.info("OrderManager initialized")
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ) -> Dict[str, Any]:
        """
        Place a market order.
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY/SELL)
            quantity: Order quantity
            
        Returns:
            Order response from API
            
        Raises:
            ValidationError: If parameters are invalid
            BinanceClientError: If API request fails
        """
        # Validate parameters
        symbol, side, _, quantity, _ = validate_order_params(
            symbol=symbol,
            side=side,
            order_type='MARKET',
            quantity=quantity
        )
        
        logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
        
        # Prepare order parameters
        params = {
            'symbol': symbol,
            'side': side,
            'type': 'MARKET',
            'quantity': quantity,
        }
        
        logger.debug(f"Order parameters: {params}")
        
        # Place order
        response = self.client._make_request(
            'POST',
            '/fapi/v1/order',
            params=params,
            signed=True
        )
        
        logger.info(f"MARKET order placed successfully - orderId: {response.get('orderId')}")
        logger.debug(f"Full order response: {response}")
        
        return response
    
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        time_in_force: str = 'GTC'
    ) -> Dict[str, Any]:
        """
        Place a limit order.
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY/SELL)
            quantity: Order quantity
            price: Order price
            time_in_force: Time in force (GTC, IOC, FOK)
            
        Returns:
            Order response from API
            
        Raises:
            ValidationError: If parameters are invalid
            BinanceClientError: If API request fails
        """
        # Validate parameters
        symbol, side, _, quantity, price = validate_order_params(
            symbol=symbol,
            side=side,
            order_type='LIMIT',
            quantity=quantity,
            price=price
        )
        
        logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
        
        # Prepare order parameters
        params = {
            'symbol': symbol,
            'side': side,
            'type': 'LIMIT',
            'quantity': quantity,
            'price': price,
            'timeInForce': time_in_force,
        }
        
        logger.debug(f"Order parameters: {params}")
        
        # Place order
        response = self.client._make_request(
            'POST',
            '/fapi/v1/order',
            params=params,
            signed=True
        )
        
        logger.info(f"LIMIT order placed successfully - orderId: {response.get('orderId')}")
        logger.debug(f"Full order response: {response}")
        
        return response
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        Place an order (routes to appropriate method based on type).
        
        Args:
            symbol: Trading symbol
            side: Order side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT)
            
        Returns:
            Order response from API
        """
        order_type = order_type.upper()
        
        if order_type == 'MARKET':
            return self.place_market_order(symbol, side, quantity)
        elif order_type == 'LIMIT':
            if price is None:
                raise ValidationError("Price is required for LIMIT orders")
            return self.place_limit_order(symbol, side, quantity, price)
        else:
            raise ValidationError(f"Unsupported order type: {order_type}")
    
    def format_order_summary(self, response: Dict[str, Any]) -> str:
        """
        Format order response into a readable summary.
        
        Args:
            response: Order response from API
            
        Returns:
            Formatted summary string
        """
        summary = []
        summary.append("\n" + "="*60)
        summary.append("ORDER EXECUTED SUCCESSFULLY")
        summary.append("="*60)
        
        summary.append(f"\nOrder ID:        {response.get('orderId', 'N/A')}")
        summary.append(f"Symbol:          {response.get('symbol', 'N/A')}")
        summary.append(f"Side:            {response.get('side', 'N/A')}")
        summary.append(f"Type:            {response.get('type', 'N/A')}")
        summary.append(f"Status:          {response.get('status', 'N/A')}")
        
        summary.append(f"\nQuantity:        {response.get('origQty', 'N/A')}")
        summary.append(f"Executed Qty:    {response.get('executedQty', 'N/A')}")
        
        if response.get('price'):
            summary.append(f"Price:           {response.get('price', 'N/A')}")
        
        if response.get('avgPrice'):
            summary.append(f"Avg Price:       {response.get('avgPrice', 'N/A')}")
        
        summary.append(f"\nTime in Force:   {response.get('timeInForce', 'N/A')}")
        summary.append(f"Update Time:     {response.get('updateTime', 'N/A')}")
        
        summary.append("\n" + "="*60)
        
        return "\n".join(summary)
