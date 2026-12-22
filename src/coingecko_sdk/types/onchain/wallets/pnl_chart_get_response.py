# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime

from ...._models import BaseModel

__all__ = ["PnlChartGetResponse", "Data", "DataAttributes", "DataAttributesBucket"]


class DataAttributesBucket(BaseModel):
    cumulative_realized_pnl_usd: str
    """
    All-time realized PnL in USD up to and including this day, across the requested
    networks
    """

    realized_pnl_usd: str
    """Realized PnL in USD from sells on this day, across the requested networks"""

    timestamp: datetime
    """Start of the UTC day"""

    trade_count: int
    """Number of swaps (buys and sells) by the wallet on this day"""

    volume_usd: str
    """Volume of those swaps in USD"""


class DataAttributes(BaseModel):
    buckets: List[DataAttributesBucket]
    """Daily realized PnL and trading activity, oldest first"""

    last_updated_at: datetime
    """Last updated time, from the least recently updated requested network.

    Today's bucket includes trades up to this time
    """

    wallet_address: str
    """Wallet address queried"""


class Data(BaseModel):
    id: str
    """Wallet address"""

    attributes: DataAttributes

    type: str
    """Response type"""


class PnlChartGetResponse(BaseModel):
    data: Data
