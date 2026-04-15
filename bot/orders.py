from typing import Optional, Dict, Any
from bot.client import BinanceFuturesClient
from bot.logging_config import logger
from binance.exceptions import BinanceAPIException, BinanceRequestException

def place_order(
    client_wrapper: BinanceFuturesClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None
) -> Dict[str, Any]:
    """Places a futures order and returns a structured response summary."""
    
    client = client_wrapper.get_client()
    
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }
    
    if order_type == "LIMIT":
        params["price"] = str(price)
        params["timeInForce"] = "GTC"  # Good Till Cancelled is standard for limit orders

    logger.info(f"Initiating {order_type} {side} order: {quantity} {symbol}")
    logger.debug(f"Order Parameters: {params}")

    try:
        response = client.futures_create_order(**params)
        logger.info(f"Order successful. OrderID: {response.get('orderId')}")
        logger.debug(f"API Full Response: {response}")
        
        # Structure the summary according to requirements
        summary = {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice") or response.get("price"),
            "symbol": response.get("symbol"),
            "side": response.get("side"),
            "type": response.get("type"),
        }
        return summary

    except (BinanceAPIException, BinanceRequestException) as e:
        logger.error(f"Binance Order Execution Error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error in order placement: {e}")
        raise
