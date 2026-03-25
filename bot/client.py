from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import logger

class BinanceTestnetClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        
        try:
            # Initialize python-binance client with testnet=True
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            logger.info("BinanceTestnetClient initialized successfully pointing to testnet.")
        except Exception as e:
            logger.error(f"Failed to initialize Binance Client: {str(e)}")
            raise e

    def get_exchange_info(self):
        try:
            logger.info("Fetching exchange info from Binance Futures Testnet...")
            info = self.client.futures_exchange_info()
            logger.info("Successfully fetched exchange info.")
            return info
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.error(f"API Error fetching exchange info: {str(e)}")
            raise e
        except Exception as e:
            logger.error(f"Unexpected Error fetching exchange info: {str(e)}")
            raise e

    def place_futures_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        try:
            params = {
                'symbol': symbol,
                'side': side,
                'type': order_type,
                'quantity': quantity
            }
            if order_type == 'LIMIT' and price is not None:
                params['price'] = price
                params['timeInForce'] = 'GTC'  # Required for LIMIT orders

            logger.info(f"Sending futures order request: {params}")
            response = self.client.futures_create_order(**params)
            logger.info(f"Order response received: {response}")
            return response
            
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.error(f"API Error placing order: {str(e)}")
            raise e
        except Exception as e:
            logger.error(f"Unexpected Error placing order: {str(e)}")
            raise e
