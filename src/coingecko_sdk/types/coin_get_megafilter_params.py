# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["CoinGetMegafilterParams"]


class CoinGetMegafilterParams(TypedDict, total=False):
    vs_currency: Required[str]
    """Target currency of coins and market data.

    \\**refers to
    [`/simple/supported_vs_currencies`](/reference/simple-supported-currencies)
    """

    asset_platform_id: str
    """Filter based on asset platform ID.

    \\**refers to [`/asset_platforms`](/reference/asset-platforms-list)
    """

    category: str
    """Filter based on coins' category.

    \\**refers to [`/coins/categories/list`](/reference/coins-categories-list)
    """

    exchange_id: str
    """Filter based on exchange ID.

    \\**refers to [`/exchanges/list`](/reference/exchanges-list)
    """

    fdv_usd_max: float
    """Maximum fully diluted valuation in USD"""

    fdv_usd_min: float
    """Minimum fully diluted valuation in USD"""

    include_rehypothecated: bool
    """Include rehypothecated tokens in results.

    When true, returns `market_cap_rank_with_rehypothecated` field. Default: false
    """

    locale: Literal[
        "ar",
        "bg",
        "cs",
        "da",
        "de",
        "el",
        "en",
        "es",
        "fi",
        "fr",
        "he",
        "hi",
        "hr",
        "hu",
        "id",
        "it",
        "ja",
        "ko",
        "lt",
        "nl",
        "no",
        "pl",
        "pt",
        "ro",
        "ru",
        "sk",
        "sl",
        "sv",
        "th",
        "tr",
        "uk",
        "vi",
        "zh",
        "zh-tw",
    ]
    """Language background. Default: en"""

    market_cap_fdv_ratio_max: float
    """Maximum market cap to fully diluted valuation ratio Valid values: 0...1"""

    market_cap_fdv_ratio_min: float
    """Minimum market cap to fully diluted valuation ratio Valid values: 0...1"""

    market_cap_usd_max: float
    """Maximum market cap in USD"""

    market_cap_usd_min: float
    """Minimum market cap in USD"""

    order: Literal[
        "market_cap_desc",
        "market_cap_asc",
        "volume_desc",
        "volume_asc",
        "fdv_desc",
        "fdv_asc",
        "market_cap_fdv_ratio_desc",
        "market_cap_fdv_ratio_asc",
        "price_desc",
        "price_asc",
        "price_change_percentage_1h_desc",
        "price_change_percentage_1h_asc",
        "price_change_percentage_24h_desc",
        "price_change_percentage_24h_asc",
        "price_change_percentage_7d_desc",
        "price_change_percentage_7d_asc",
        "price_change_percentage_14d_desc",
        "price_change_percentage_14d_asc",
        "price_change_percentage_30d_desc",
        "price_change_percentage_30d_asc",
    ]
    """Sort result by field. Default: market_cap_desc"""

    page: int
    """Page through results. Default: 1"""

    precision: Literal[
        "full", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18"
    ]
    """Decimal places for currency price value"""

    price_change_percentage: str
    """
    Include price change percentage timeframe, comma-separated if querying more than
    1 timeframe. Valid values: `1h`, `24h`, `7d`, `14d`, `30d`, `200d`, `1y`
    """

    price_change_percentage_duration: Literal["1h", "24h", "7d", "14d", "30d"]
    """Timeframe for `price_change_percentage_min` and `price_change_percentage_max`.

    Required when either is set. Only used for filtering. To return price change
    fields, use `price_change_percentage`.
    """

    price_change_percentage_max: float
    """Maximum price change percentage in USD"""

    price_change_percentage_min: float
    """Minimum price change percentage in USD"""

    price_usd_max: float
    """Maximum price in USD"""

    price_usd_min: float
    """Minimum price in USD"""

    sparkline: bool
    """Include sparkline 7-day data. Default: false"""

    volume_usd_max: float
    """Maximum 24hr trading volume in USD"""

    volume_usd_min: float
    """Minimum 24hr trading volume in USD"""
