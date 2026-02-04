#!/bin/bash
# Setup script for Binance Futures Trading Bot

echo "=========================================="
echo "Binance Futures Trading Bot - Setup"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python is installed"
echo ""

# Create virtual environment (optional but recommended)
read -p "Do you want to create a virtual environment? (recommended) [y/N]: " create_venv

if [[ $create_venv =~ ^[Yy]$ ]]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    
    echo "Activating virtual environment..."
    source venv/bin/activate
    
    echo "✓ Virtual environment created and activated"
    echo ""
fi

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✓ Dependencies installed successfully"
echo ""

# Setup API credentials
echo "=========================================="
echo "API Credentials Setup"
echo "=========================================="
echo ""
echo "You need Binance Futures Testnet API credentials."
echo "Get them at: https://testnet.binancefuture.com/"
echo ""

read -p "Enter your Binance API Key: " api_key
read -p "Enter your Binance API Secret: " api_secret

echo ""
echo "Creating .env file..."
cat > .env << EOF
BINANCE_API_KEY=$api_key
BINANCE_API_SECRET=$api_secret
EOF

echo "✓ API credentials saved to .env file"
echo ""

# Make scripts executable
chmod +x cli.py
chmod +x example_usage.py

echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "To use the bot:"
echo ""
echo "1. Load environment variables:"
echo "   export \$(cat .env | xargs)"
echo ""
echo "2. Run a test order:"
echo "   python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001"
echo ""
echo "3. Or try the example script:"
echo "   python example_usage.py"
echo ""

if [[ $create_venv =~ ^[Yy]$ ]]; then
    echo "Note: Remember to activate the virtual environment before running:"
    echo "   source venv/bin/activate"
    echo ""
fi

echo "For more information, see README.md"
echo ""
