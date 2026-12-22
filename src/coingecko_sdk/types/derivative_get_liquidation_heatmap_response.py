# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["DerivativeGetLiquidationHeatmapResponse"]


class DerivativeGetLiquidationHeatmapResponse(BaseModel):
    candles: List[List[float]]
    """Price candles as [timestamp, open, high, low, close], one per column.

    timestamp is the column's start time, UNIX timestamp in milliseconds
    """

    coin_id: str
    """Coin ID"""

    duration: Literal["12h", "24h", "3d", "7d", "30d"]
    """Time range"""

    exchange_id: str
    """Derivatives exchange ID"""

    interval_ms: int
    """Width of each time column in milliseconds"""

    model: Literal["a", "b"]
    """Liquidation model"""

    price_levels: List[float]
    """Middle price of each price level in USDT, lowest first"""

    runs: List[List[float]]
    """
    Estimated liquidations as [from_ms, to_ms, price, value] runs: from_ms and to_ms
    are when the run starts and ends, UNIX timestamps in milliseconds; price is one
    of price_levels; value runs from 0 to 1 relative to the largest value. Each run
    covers neighbouring columns where the value stays the same. Empty cells are left
    out
    """

    updated_at: Optional[int] = None
    """Time the exchange data runs up to, UNIX timestamp in milliseconds"""
