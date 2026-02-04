# Binance Futures Trading Bot

A Python application for placing orders on Binance Futures Testnet (USDT-M) with clean architecture, comprehensive logging, and robust error handling.

## Features

- ✅ Place **MARKET** and **LIMIT** orders on Binance Futures Testnet
- ✅ Support for both **BUY** and **SELL** sides
- ✅ Clean CLI interface with argument validation
- ✅ Structured, modular code architecture
- ✅ Comprehensive logging to file
- ✅ Robust error handling for API, network, and validation errors
- ✅ Clear output with order summaries

## Prerequisites

- Python 3.8 or higher
- Binance Futures Testnet account with API credentials
- Internet connection

## Setup

### 1. Clone or Download the Repository

```bash
git clone <your-repo-url>
cd trading_bot
```

Or extract the zip file if provided.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up API Credentials

You need to set your Binance Futures Testnet API credentials as environment variables.

**For Linux/Mac:**
```bash
export BINANCE_API_KEY="your_api_key_here"
export BINANCE_API_SECRET="your_api_secret_here"
```

**For Windows (Command Prompt):**
```cmd
set BINANCE_API_KEY=your_api_key_here
set BINANCE_API_SECRET=your_api_secret_here
```

**For Windows (PowerShell):**
```powershell
$env:BINANCE_API_KEY="your_api_key_here"
$env:BINANCE_API_SECRET="your_api_secret_here"
```

**Alternative: Use a .env file**
Create a file named `.env` in the project root:
```
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

Then load it before running:
```bash
# Linux/Mac
export $(cat .env | xargs)

# Or use python-dotenv (requires: pip install python-dotenv)
```

### 4. Get Testnet API Credentials

1. Go to [Binance Futures Testnet](https://testnet.binancefuture.com/)
2. Register/login with your email
3. Generate API Key and Secret from the dashboard
4. Save your credentials securely

## Usage

### Basic Command Structure

```bash
python cli.py --symbol SYMBOL --side SIDE --type TYPE --quantity QUANTITY [--price PRICE]
```

### Examples

#### 1. Place a Market Buy Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

#### 2. Place a Market Sell Order

```bash
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
```

#### 3. Place a Limit Buy Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 65000
```

#### 4. Place a Limit Sell Order

```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500
```

#### 5. Custom Log File

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --log-file my_orders.log
```

### Command-Line Arguments

| Argument | Required | Description | Example |
|----------|----------|-------------|---------|
| `--symbol` | Yes | Trading pair symbol | `BTCUSDT`, `ETHUSDT` |
| `--side` | Yes | Order side | `BUY`, `SELL` |
| `--type` | Yes | Order type | `MARKET`, `LIMIT` |
| `--quantity` | Yes | Order quantity (positive number) | `0.001`, `0.01` |
| `--price` | For LIMIT | Order price (required for LIMIT orders) | `65000`, `3500` |
| `--log-file` | No | Custom log file path | `my_orders.log` |

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py          # Package initialization
│   ├── client.py            # Binance API client wrapper
│   ├── orders.py            # Order placement logic
│   ├── validators.py        # Input validation functions
│   └── logging_config.py    # Logging configuration
├── cli.py                   # CLI entry point
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── trading_bot.log         # Generated log file (after first run)
```

## Architecture

### Separation of Concerns

1. **Client Layer (`client.py`)**: Handles all API communication with Binance
   - HTTP requests
   - Signature generation
   - Error handling for network issues

2. **Business Logic Layer (`orders.py`)**: Manages order placement
   - Market orders
   - Limit orders
   - Order formatting

3. **Validation Layer (`validators.py`)**: Validates all inputs
   - Symbol validation
   - Side validation
   - Quantity/price validation

4. **CLI Layer (`cli.py`)**: User interface
   - Argument parsing
   - User feedback
   - Coordination

### Logging

All operations are logged to `trading_bot.log` (or your custom log file) with:
- Timestamps
- Log levels (DEBUG, INFO, WARNING, ERROR)
- Detailed API requests and responses
- Error traces

**Console Output**: INFO level and above  
**File Output**: All levels (DEBUG and above)

### Error Handling

The application handles:
- ✅ Invalid API credentials
- ✅ Network timeouts and connection errors
- ✅ Invalid input parameters
- ✅ API errors (insufficient balance, invalid symbols, etc.)
- ✅ Missing required arguments

## Sample Output

### Successful Market Order

```
✓ Connected to Binance Futures Testnet

============================================================
ORDER REQUEST SUMMARY
============================================================
Symbol:          BTCUSDT
Side:            BUY
Type:            MARKET
Quantity:        0.001
============================================================


============================================================
ORDER EXECUTED SUCCESSFULLY
============================================================

Order ID:        12345678
Symbol:          BTCUSDT
Side:            BUY
Type:            MARKET
Status:          FILLED

Quantity:        0.001
Executed Qty:    0.001
Avg Price:       65432.10

Time in Force:   GTC
Update Time:     1706534532000

============================================================

✓ Order placed successfully!
✓ Order ID: 12345678

📝 Full details logged to: trading_bot.log
```

### Successful Limit Order

```
✓ Connected to Binance Futures Testnet

============================================================
ORDER REQUEST SUMMARY
============================================================
Symbol:          ETHUSDT
Side:            SELL
Type:            LIMIT
Quantity:        0.01
Price:           3500
============================================================


============================================================
ORDER EXECUTED SUCCESSFULLY
============================================================

Order ID:        87654321
Symbol:          ETHUSDT
Side:            SELL
Type:            LIMIT
Status:          NEW

Quantity:        0.01
Executed Qty:    0.000
Price:           3500.00

Time in Force:   GTC
Update Time:     1706534598000

============================================================

✓ Order placed successfully!
✓ Order ID: 87654321

📝 Full details logged to: trading_bot.log
```

## Log File Contents

The log file contains detailed information about each operation:

```
2024-02-05 10:30:15 - trading_bot - INFO - ============================================================
2024-02-05 10:30:15 - trading_bot - INFO - Starting Trading Bot CLI
2024-02-05 10:30:15 - trading_bot - INFO - ============================================================
2024-02-05 10:30:15 - trading_bot - INFO - Loading API credentials from environment variables
2024-02-05 10:30:15 - trading_bot - INFO - API credentials loaded successfully
2024-02-05 10:30:15 - trading_bot - INFO - Initializing Binance Futures client
2024-02-05 10:30:15 - trading_bot - INFO - Binance Futures client initialized
2024-02-05 10:30:15 - trading_bot - INFO - Testing API connectivity
2024-02-05 10:30:15 - trading_bot - DEBUG - Making GET request to /fapi/v1/ping
2024-02-05 10:30:16 - trading_bot - DEBUG - Response status: 200
2024-02-05 10:30:16 - trading_bot - INFO - API connectivity test successful
2024-02-05 10:30:16 - trading_bot - INFO - OrderManager initialized
2024-02-05 10:30:16 - trading_bot - INFO - Placing MARKET order
2024-02-05 10:30:16 - trading_bot - INFO - Placing MARKET order: BUY 0.001 BTCUSDT
2024-02-05 10:30:16 - trading_bot - DEBUG - Order parameters: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}
2024-02-05 10:30:16 - trading_bot - DEBUG - Making POST request to /fapi/v1/order
2024-02-05 10:30:17 - trading_bot - DEBUG - Response status: 200
2024-02-05 10:30:17 - trading_bot - DEBUG - Response body: {"orderId":12345678, ...}
2024-02-05 10:30:17 - trading_bot - INFO - MARKET order placed successfully - orderId: 12345678
2024-02-05 10:30:17 - trading_bot - INFO - Order placement completed successfully
```

## Assumptions

1. **Testnet Environment**: This bot is configured for Binance Futures **Testnet only**
2. **USDT-M Futures**: Supports USDT-Margined futures pairs
3. **Environment Variables**: API credentials are set via environment variables
4. **Symbol Format**: All symbols must end with "USDT" (e.g., BTCUSDT, ETHUSDT)
5. **Default Time in Force**: LIMIT orders use GTC (Good-Till-Cancel) by default
6. **Connectivity**: Requires stable internet connection
7. **Python Version**: Tested on Python 3.8+

## Troubleshooting

### Error: API credentials not found
- Ensure `BINANCE_API_KEY` and `BINANCE_API_SECRET` environment variables are set
- Check for typos in variable names
- On Windows, try restarting your terminal after setting variables

### Error: Connection error
- Check your internet connection
- Verify the Binance Futures Testnet is accessible
- Check if a firewall is blocking connections

### Error: Invalid symbol
- Ensure the symbol is valid on Binance Futures (e.g., BTCUSDT, ETHUSDT)
- Symbol must end with USDT
- Use uppercase for symbol names

### Error: Insufficient balance
- This is a testnet - ensure you have test funds in your testnet account
- Go to Binance Futures Testnet dashboard and add test balance

### Order shows status NEW instead of FILLED (LIMIT orders)
- This is normal for LIMIT orders - they remain NEW until the market price reaches your limit price
- MARKET orders typically fill immediately (status: FILLED)

## Testing Checklist

- [x] MARKET order - BUY
- [x] MARKET order - SELL
- [x] LIMIT order - BUY
- [x] LIMIT order - SELL
- [x] Input validation (invalid symbol, side, quantity, price)
- [x] Error handling (network errors, API errors)
- [x] Logging (file and console)
- [x] CLI argument parsing
- [x] Order response formatting

## Future Enhancements (Optional)

- Support for additional order types (Stop-Loss, Take-Profit)
- Position management features
- Order cancellation
- Order status checking
- Multiple order placement
- Web-based dashboard

## License

This project is for educational purposes as part of a job application task.

## Contact

For questions or issues, please contact the development team at the provided email addresses.
