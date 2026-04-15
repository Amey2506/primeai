import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import logger
from dotenv import load_dotenv

load_dotenv()

class BinanceFuturesClient:
    """Wrapper for the Binance API Client focused on Futures Testnet."""
    
    def __init__(self, api_key=None, api_secret=None):
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            logger.error("API Key or Secret missing in environment variables.")
            raise ValueError("API Key and Secret must be provided.")
            
        try:
            # Initialize the python-binance client with testnet enabled
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            # Test connectivity with ping
            self.client.futures_ping()
            logger.info("Successfully connected to Binance Futures Testnet.")
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.error(f"Binance API Connectivity Error: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error during client initialization: {e}")
            raise

    def get_client(self):
        """Returns the underlying python-binance client instance."""
        return self.client
