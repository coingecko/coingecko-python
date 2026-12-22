# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["DerivativeGetLiquidationMapResponse", "Level"]


class Level(BaseModel):
    leverage: int
    """Assumed leverage"""

    price: float
    """Liquidation price in USDT"""

    side: Literal["long", "short"]
    """Side that would be liquidated"""

    value: float
    """
    Relative size from 0 to 1, on the same scale as the heatmap for the same
    exchange, coin, model and duration
    """


class DerivativeGetLiquidationMapResponse(BaseModel):
    coin_id: str
    """Coin ID"""

    current_price: float
    """Last price of the contract on this exchange in USDT"""

    duration: Literal["12h", "24h", "3d", "7d", "30d"]
    """Time range"""

    exchange_id: str
    """Derivatives exchange ID"""

    levels: List[Level]
    """Estimated liquidation levels still open, highest price first"""

    model: Literal["a", "b"]
    """Liquidation model"""

    updated_at: Optional[int] = None
    """Time the exchange data runs up to, UNIX timestamp in milliseconds"""
