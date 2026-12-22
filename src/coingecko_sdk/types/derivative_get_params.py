# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["DerivativeGetParams"]


class DerivativeGetParams(TypedDict, total=False):
    coin_ids: str
    """Coins' IDs, comma-separated if querying more than 1 coin.

    \\**refers to [`/coins/list`](/reference/coins-list)
    """

    contract_type: Literal["perpetual", "futures"]
    """Filter by contract type."""

    exchange_ids: str
    """Derivatives exchanges' IDs, comma-separated if querying more than 1 exchange.

    \\**refers to
    [`/derivatives/exchanges/list`](/reference/derivatives-exchanges-list)
    """

    order: Literal["open_interest_desc", "open_interest_asc", "volume_desc", "volume_asc"]
    """Sort result by field."""

    page: int
    """Page through results. Default: 1"""

    per_page: int
    """Total results per page. Default: 100 Valid values: 1...250"""

    rwa_ids: str
    """RWAs' IDs, comma-separated if querying more than 1 RWA.

    \\**refers to [`/rwas/list`](/reference/rwas-list)
    """
