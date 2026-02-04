"""Binance Futures Testnet API client."""
import hashlib
import hmac
import time
from typing import Dict, Any, Optional
from urllib.parse import urlencode

import requests

from .logging_config import setup_logging

logger = setup_logging()


class BinanceClientError(Exception):
    """Custom exception for Binance client errors."""
    pass


class BinanceFuturesClient:
    """
    Client for interacting with Binance Futures Testnet API.
    """
    
    def __init__(self, api_key: str, api_secret: str):
        """
        Initialize Binance Futures client.
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = "https://testnet.binancefuture.com"
        self.session = requests.Session()
        self.session.headers.update({
            'X-MBX-APIKEY': self.api_key
        })
        
        logger.info("Binance Futures client initialized")
    
    def _generate_signature(self, params: Dict[str, Any]) -> str:
        """
        Generate HMAC SHA256 signature for request.
        
        Args:
            params: Request parameters
            
        Returns:
            Signature string
        """
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return signature
    
    def _make_request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        signed: bool = False
    ) -> Dict[str, Any]:
        """
        Make HTTP request to Binance API.
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint
            params: Request parameters
            signed: Whether request requires signature
            
        Returns:
            API response as dictionary
            
        Raises:
            BinanceClientError: If request fails
        """
        if params is None:
            params = {}
        
        url = f"{self.base_url}{endpoint}"
        
        if signed:
            params['timestamp'] = int(time.time() * 1000)
            params['signature'] = self._generate_signature(params)
        
        logger.debug(f"Making {method} request to {endpoint}")
        logger.debug(f"Parameters: {params}")
        
        try:
            if method.upper() == 'GET':
                response = self.session.get(url, params=params, timeout=10)
            elif method.upper() == 'POST':
                response = self.session.post(url, params=params, timeout=10)
            elif method.upper() == 'DELETE':
                response = self.session.delete(url, params=params, timeout=10)
            else:
                raise BinanceClientError(f"Unsupported HTTP method: {method}")
            
            logger.debug(f"Response status: {response.status_code}")
            logger.debug(f"Response body: {response.text}")
            
            # Handle HTTP errors
            if response.status_code != 200:
                error_data = response.json() if response.text else {}
                error_msg = error_data.get('msg', 'Unknown error')
                logger.error(f"API error: {error_msg}")
                raise BinanceClientError(
                    f"API request failed: {error_msg} (code: {response.status_code})"
                )
            
            return response.json()
            
        except requests.exceptions.Timeout:
            logger.error("Request timeout")
            raise BinanceClientError("Request timeout - please try again")
        except requests.exceptions.ConnectionError:
            logger.error("Connection error")
            raise BinanceClientError("Connection error - check your internet connection")
        except requests.exceptions.RequestException as e:
            logger.error(f"Request exception: {str(e)}")
            raise BinanceClientError(f"Request failed: {str(e)}")
        except ValueError as e:
            logger.error(f"JSON decode error: {str(e)}")
            raise BinanceClientError("Invalid response from API")
    
    def get_server_time(self) -> int:
        """
        Get Binance server time.
        
        Returns:
            Server timestamp in milliseconds
        """
        logger.info("Fetching server time")
        response = self._make_request('GET', '/fapi/v1/time')
        return response['serverTime']
    
    def test_connectivity(self) -> bool:
        """
        Test connectivity to Binance API.
        
        Returns:
            True if connection successful
        """
        logger.info("Testing API connectivity")
        try:
            self._make_request('GET', '/fapi/v1/ping')
            logger.info("API connectivity test successful")
            return True
        except Exception as e:
            logger.error(f"Connectivity test failed: {str(e)}")
            return False
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Get account information.
        
        Returns:
            Account information dictionary
        """
        logger.info("Fetching account information")
        return self._make_request('GET', '/fapi/v2/account', signed=True)
    
    def get_symbol_info(self, symbol: str) -> Dict[str, Any]:
        """
        Get exchange information for a specific symbol.
        
        Args:
            symbol: Trading symbol
            
        Returns:
            Symbol information
        """
        logger.info(f"Fetching symbol info for {symbol}")
        response = self._make_request('GET', '/fapi/v1/exchangeInfo')
        
        for s in response.get('symbols', []):
            if s['symbol'] == symbol:
                return s
        
        raise BinanceClientError(f"Symbol {symbol} not found")
