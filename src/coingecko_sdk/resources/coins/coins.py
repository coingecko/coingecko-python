# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from .list import (
    ListResource,
    AsyncListResource,
    ListResourceWithRawResponse,
    AsyncListResourceWithRawResponse,
    ListResourceWithStreamingResponse,
    AsyncListResourceWithStreamingResponse,
)
from .ohlc import (
    OhlcResource,
    AsyncOhlcResource,
    OhlcResourceWithRawResponse,
    AsyncOhlcResourceWithRawResponse,
    OhlcResourceWithStreamingResponse,
    AsyncOhlcResourceWithStreamingResponse,
)
from ...types import coin_get_id_params, coin_get_megafilter_params
from .history import (
    HistoryResource,
    AsyncHistoryResource,
    HistoryResourceWithRawResponse,
    AsyncHistoryResourceWithRawResponse,
    HistoryResourceWithStreamingResponse,
    AsyncHistoryResourceWithStreamingResponse,
)
from .markets import (
    MarketsResource,
    AsyncMarketsResource,
    MarketsResourceWithRawResponse,
    AsyncMarketsResourceWithRawResponse,
    MarketsResourceWithStreamingResponse,
    AsyncMarketsResourceWithStreamingResponse,
)
from .tickers import (
    TickersResource,
    AsyncTickersResource,
    TickersResourceWithRawResponse,
    AsyncTickersResourceWithRawResponse,
    TickersResourceWithStreamingResponse,
    AsyncTickersResourceWithStreamingResponse,
)
from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from .categories import (
    CategoriesResource,
    AsyncCategoriesResource,
    CategoriesResourceWithRawResponse,
    AsyncCategoriesResourceWithRawResponse,
    CategoriesResourceWithStreamingResponse,
    AsyncCategoriesResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .market_chart import (
    MarketChartResource,
    AsyncMarketChartResource,
    MarketChartResourceWithRawResponse,
    AsyncMarketChartResourceWithRawResponse,
    MarketChartResourceWithStreamingResponse,
    AsyncMarketChartResourceWithStreamingResponse,
)
from ..._base_client import make_request_options
from .supply_breakdown import (
    SupplyBreakdownResource,
    AsyncSupplyBreakdownResource,
    SupplyBreakdownResourceWithRawResponse,
    AsyncSupplyBreakdownResourceWithRawResponse,
    SupplyBreakdownResourceWithStreamingResponse,
    AsyncSupplyBreakdownResourceWithStreamingResponse,
)
from .contract.contract import (
    ContractResource,
    AsyncContractResource,
    ContractResourceWithRawResponse,
    AsyncContractResourceWithRawResponse,
    ContractResourceWithStreamingResponse,
    AsyncContractResourceWithStreamingResponse,
)
from .top_gainers_losers import (
    TopGainersLosersResource,
    AsyncTopGainersLosersResource,
    TopGainersLosersResourceWithRawResponse,
    AsyncTopGainersLosersResourceWithRawResponse,
    TopGainersLosersResourceWithStreamingResponse,
    AsyncTopGainersLosersResourceWithStreamingResponse,
)
from .total_supply_chart import (
    TotalSupplyChartResource,
    AsyncTotalSupplyChartResource,
    TotalSupplyChartResourceWithRawResponse,
    AsyncTotalSupplyChartResourceWithRawResponse,
    TotalSupplyChartResourceWithStreamingResponse,
    AsyncTotalSupplyChartResourceWithStreamingResponse,
)
from .circulating_supply_chart import (
    CirculatingSupplyChartResource,
    AsyncCirculatingSupplyChartResource,
    CirculatingSupplyChartResourceWithRawResponse,
    AsyncCirculatingSupplyChartResourceWithRawResponse,
    CirculatingSupplyChartResourceWithStreamingResponse,
    AsyncCirculatingSupplyChartResourceWithStreamingResponse,
)
from ...types.coin_get_id_response import CoinGetIDResponse
from ...types.coin_get_megafilter_response import CoinGetMegafilterResponse

__all__ = ["CoinsResource", "AsyncCoinsResource"]


class CoinsResource(SyncAPIResource):
    @cached_property
    def categories(self) -> CategoriesResource:
        return CategoriesResource(self._client)

    @cached_property
    def circulating_supply_chart(self) -> CirculatingSupplyChartResource:
        return CirculatingSupplyChartResource(self._client)

    @cached_property
    def contract(self) -> ContractResource:
        return ContractResource(self._client)

    @cached_property
    def history(self) -> HistoryResource:
        return HistoryResource(self._client)

    @cached_property
    def list(self) -> ListResource:
        return ListResource(self._client)

    @cached_property
    def market_chart(self) -> MarketChartResource:
        return MarketChartResource(self._client)

    @cached_property
    def markets(self) -> MarketsResource:
        return MarketsResource(self._client)

    @cached_property
    def ohlc(self) -> OhlcResource:
        return OhlcResource(self._client)

    @cached_property
    def supply_breakdown(self) -> SupplyBreakdownResource:
        return SupplyBreakdownResource(self._client)

    @cached_property
    def tickers(self) -> TickersResource:
        return TickersResource(self._client)

    @cached_property
    def top_gainers_losers(self) -> TopGainersLosersResource:
        return TopGainersLosersResource(self._client)

    @cached_property
    def total_supply_chart(self) -> TotalSupplyChartResource:
        return TotalSupplyChartResource(self._client)

    @cached_property
    def with_raw_response(self) -> CoinsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/coingecko/coingecko-python#accessing-raw-response-data-eg-headers
        """
        return CoinsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CoinsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/coingecko/coingecko-python#with_streaming_response
        """
        return CoinsResourceWithStreamingResponse(self)

    def get_id(
        self,
        id: str,
        *,
        community_data: bool | Omit = omit,
        developer_data: bool | Omit = omit,
        dex_pair_format: Literal["contract_address", "symbol"] | Omit = omit,
        include_categories_details: bool | Omit = omit,
        localization: bool | Omit = omit,
        market_data: bool | Omit = omit,
        sparkline: bool | Omit = omit,
        tickers: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CoinGetIDResponse:
        """
        To query all the metadata (image, websites, socials, description, contract
        address, etc.) and market data (price, ATH, exchange tickers, etc.) of a coin
        based on a particular coin ID

        Args:
          community_data: Include community data. Deprecated: has no effect as of 28 August 2026; the
              `community_data` object is no longer returned.

          developer_data: Include developer data. Deprecated: has no effect as of 28 August 2026; the
              `developer_data` object is no longer returned.

          dex_pair_format:
              Set to `symbol` to display DEX pair base and target as symbols. Default:
              `contract_address`

          include_categories_details: Include categories details. Default: false

          localization: Include all localized languages in the response. Default: true

          market_data: Include market data. Default: true

          sparkline: Include sparkline 7-day data. Default: false

          tickers: Include tickers data. Default: true

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/coins/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "community_data": community_data,
                        "developer_data": developer_data,
                        "dex_pair_format": dex_pair_format,
                        "include_categories_details": include_categories_details,
                        "localization": localization,
                        "market_data": market_data,
                        "sparkline": sparkline,
                        "tickers": tickers,
                    },
                    coin_get_id_params.CoinGetIDParams,
                ),
            ),
            cast_to=CoinGetIDResponse,
        )

    def get_megafilter(
        self,
        *,
        vs_currency: str,
        asset_platform_id: str | Omit = omit,
        category: str | Omit = omit,
        exchange_id: str | Omit = omit,
        fdv_usd_max: float | Omit = omit,
        fdv_usd_min: float | Omit = omit,
        include_rehypothecated: bool | Omit = omit,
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
        | Omit = omit,
        market_cap_fdv_ratio_max: float | Omit = omit,
        market_cap_fdv_ratio_min: float | Omit = omit,
        market_cap_usd_max: float | Omit = omit,
        market_cap_usd_min: float | Omit = omit,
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
        | Omit = omit,
        page: int | Omit = omit,
        precision: Literal[
            "full",
            "0",
            "1",
            "2",
            "3",
            "4",
            "5",
            "6",
            "7",
            "8",
            "9",
            "10",
            "11",
            "12",
            "13",
            "14",
            "15",
            "16",
            "17",
            "18",
        ]
        | Omit = omit,
        price_change_percentage: str | Omit = omit,
        price_change_percentage_duration: Literal["1h", "24h", "7d", "14d", "30d"] | Omit = omit,
        price_change_percentage_max: float | Omit = omit,
        price_change_percentage_min: float | Omit = omit,
        price_usd_max: float | Omit = omit,
        price_usd_min: float | Omit = omit,
        sparkline: bool | Omit = omit,
        volume_usd_max: float | Omit = omit,
        volume_usd_min: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CoinGetMegafilterResponse:
        """
        To query all the supported coins based on various filters across categories,
        exchanges and market metrics

        Args:
          vs_currency: Target currency of coins and market data. \\**refers to
              [`/simple/supported_vs_currencies`](/reference/simple-supported-currencies)

          asset_platform_id: Filter based on asset platform ID. \\**refers to
              [`/asset_platforms`](/reference/asset-platforms-list)

          category: Filter based on coins' category. \\**refers to
              [`/coins/categories/list`](/reference/coins-categories-list)

          exchange_id: Filter based on exchange ID. \\**refers to
              [`/exchanges/list`](/reference/exchanges-list)

          fdv_usd_max: Maximum fully diluted valuation in USD

          fdv_usd_min: Minimum fully diluted valuation in USD

          include_rehypothecated: Include rehypothecated tokens in results. When true, returns
              `market_cap_rank_with_rehypothecated` field. Default: false

          locale: Language background. Default: en

          market_cap_fdv_ratio_max: Maximum market cap to fully diluted valuation ratio Valid values: 0...1

          market_cap_fdv_ratio_min: Minimum market cap to fully diluted valuation ratio Valid values: 0...1

          market_cap_usd_max: Maximum market cap in USD

          market_cap_usd_min: Minimum market cap in USD

          order: Sort result by field. Default: market_cap_desc

          page: Page through results. Default: 1

          precision: Decimal places for currency price value

          price_change_percentage: Include price change percentage timeframe, comma-separated if querying more than
              1 timeframe. Valid values: `1h`, `24h`, `7d`, `14d`, `30d`, `200d`, `1y`

          price_change_percentage_duration: Timeframe for `price_change_percentage_min` and `price_change_percentage_max`.
              Required when either is set. Only used for filtering. To return price change
              fields, use `price_change_percentage`.

          price_change_percentage_max: Maximum price change percentage in USD

          price_change_percentage_min: Minimum price change percentage in USD

          price_usd_max: Maximum price in USD

          price_usd_min: Minimum price in USD

          sparkline: Include sparkline 7-day data. Default: false

          volume_usd_max: Maximum 24hr trading volume in USD

          volume_usd_min: Minimum 24hr trading volume in USD

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/coins/megafilter",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "vs_currency": vs_currency,
                        "asset_platform_id": asset_platform_id,
                        "category": category,
                        "exchange_id": exchange_id,
                        "fdv_usd_max": fdv_usd_max,
                        "fdv_usd_min": fdv_usd_min,
                        "include_rehypothecated": include_rehypothecated,
                        "locale": locale,
                        "market_cap_fdv_ratio_max": market_cap_fdv_ratio_max,
                        "market_cap_fdv_ratio_min": market_cap_fdv_ratio_min,
                        "market_cap_usd_max": market_cap_usd_max,
                        "market_cap_usd_min": market_cap_usd_min,
                        "order": order,
                        "page": page,
                        "precision": precision,
                        "price_change_percentage": price_change_percentage,
                        "price_change_percentage_duration": price_change_percentage_duration,
                        "price_change_percentage_max": price_change_percentage_max,
                        "price_change_percentage_min": price_change_percentage_min,
                        "price_usd_max": price_usd_max,
                        "price_usd_min": price_usd_min,
                        "sparkline": sparkline,
                        "volume_usd_max": volume_usd_max,
                        "volume_usd_min": volume_usd_min,
                    },
                    coin_get_megafilter_params.CoinGetMegafilterParams,
                ),
            ),
            cast_to=CoinGetMegafilterResponse,
        )


class AsyncCoinsResource(AsyncAPIResource):
    @cached_property
    def categories(self) -> AsyncCategoriesResource:
        return AsyncCategoriesResource(self._client)

    @cached_property
    def circulating_supply_chart(self) -> AsyncCirculatingSupplyChartResource:
        return AsyncCirculatingSupplyChartResource(self._client)

    @cached_property
    def contract(self) -> AsyncContractResource:
        return AsyncContractResource(self._client)

    @cached_property
    def history(self) -> AsyncHistoryResource:
        return AsyncHistoryResource(self._client)

    @cached_property
    def list(self) -> AsyncListResource:
        return AsyncListResource(self._client)

    @cached_property
    def market_chart(self) -> AsyncMarketChartResource:
        return AsyncMarketChartResource(self._client)

    @cached_property
    def markets(self) -> AsyncMarketsResource:
        return AsyncMarketsResource(self._client)

    @cached_property
    def ohlc(self) -> AsyncOhlcResource:
        return AsyncOhlcResource(self._client)

    @cached_property
    def supply_breakdown(self) -> AsyncSupplyBreakdownResource:
        return AsyncSupplyBreakdownResource(self._client)

    @cached_property
    def tickers(self) -> AsyncTickersResource:
        return AsyncTickersResource(self._client)

    @cached_property
    def top_gainers_losers(self) -> AsyncTopGainersLosersResource:
        return AsyncTopGainersLosersResource(self._client)

    @cached_property
    def total_supply_chart(self) -> AsyncTotalSupplyChartResource:
        return AsyncTotalSupplyChartResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncCoinsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/coingecko/coingecko-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCoinsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCoinsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/coingecko/coingecko-python#with_streaming_response
        """
        return AsyncCoinsResourceWithStreamingResponse(self)

    async def get_id(
        self,
        id: str,
        *,
        community_data: bool | Omit = omit,
        developer_data: bool | Omit = omit,
        dex_pair_format: Literal["contract_address", "symbol"] | Omit = omit,
        include_categories_details: bool | Omit = omit,
        localization: bool | Omit = omit,
        market_data: bool | Omit = omit,
        sparkline: bool | Omit = omit,
        tickers: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CoinGetIDResponse:
        """
        To query all the metadata (image, websites, socials, description, contract
        address, etc.) and market data (price, ATH, exchange tickers, etc.) of a coin
        based on a particular coin ID

        Args:
          community_data: Include community data. Deprecated: has no effect as of 28 August 2026; the
              `community_data` object is no longer returned.

          developer_data: Include developer data. Deprecated: has no effect as of 28 August 2026; the
              `developer_data` object is no longer returned.

          dex_pair_format:
              Set to `symbol` to display DEX pair base and target as symbols. Default:
              `contract_address`

          include_categories_details: Include categories details. Default: false

          localization: Include all localized languages in the response. Default: true

          market_data: Include market data. Default: true

          sparkline: Include sparkline 7-day data. Default: false

          tickers: Include tickers data. Default: true

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/coins/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "community_data": community_data,
                        "developer_data": developer_data,
                        "dex_pair_format": dex_pair_format,
                        "include_categories_details": include_categories_details,
                        "localization": localization,
                        "market_data": market_data,
                        "sparkline": sparkline,
                        "tickers": tickers,
                    },
                    coin_get_id_params.CoinGetIDParams,
                ),
            ),
            cast_to=CoinGetIDResponse,
        )

    async def get_megafilter(
        self,
        *,
        vs_currency: str,
        asset_platform_id: str | Omit = omit,
        category: str | Omit = omit,
        exchange_id: str | Omit = omit,
        fdv_usd_max: float | Omit = omit,
        fdv_usd_min: float | Omit = omit,
        include_rehypothecated: bool | Omit = omit,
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
        | Omit = omit,
        market_cap_fdv_ratio_max: float | Omit = omit,
        market_cap_fdv_ratio_min: float | Omit = omit,
        market_cap_usd_max: float | Omit = omit,
        market_cap_usd_min: float | Omit = omit,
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
        | Omit = omit,
        page: int | Omit = omit,
        precision: Literal[
            "full",
            "0",
            "1",
            "2",
            "3",
            "4",
            "5",
            "6",
            "7",
            "8",
            "9",
            "10",
            "11",
            "12",
            "13",
            "14",
            "15",
            "16",
            "17",
            "18",
        ]
        | Omit = omit,
        price_change_percentage: str | Omit = omit,
        price_change_percentage_duration: Literal["1h", "24h", "7d", "14d", "30d"] | Omit = omit,
        price_change_percentage_max: float | Omit = omit,
        price_change_percentage_min: float | Omit = omit,
        price_usd_max: float | Omit = omit,
        price_usd_min: float | Omit = omit,
        sparkline: bool | Omit = omit,
        volume_usd_max: float | Omit = omit,
        volume_usd_min: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CoinGetMegafilterResponse:
        """
        To query all the supported coins based on various filters across categories,
        exchanges and market metrics

        Args:
          vs_currency: Target currency of coins and market data. \\**refers to
              [`/simple/supported_vs_currencies`](/reference/simple-supported-currencies)

          asset_platform_id: Filter based on asset platform ID. \\**refers to
              [`/asset_platforms`](/reference/asset-platforms-list)

          category: Filter based on coins' category. \\**refers to
              [`/coins/categories/list`](/reference/coins-categories-list)

          exchange_id: Filter based on exchange ID. \\**refers to
              [`/exchanges/list`](/reference/exchanges-list)

          fdv_usd_max: Maximum fully diluted valuation in USD

          fdv_usd_min: Minimum fully diluted valuation in USD

          include_rehypothecated: Include rehypothecated tokens in results. When true, returns
              `market_cap_rank_with_rehypothecated` field. Default: false

          locale: Language background. Default: en

          market_cap_fdv_ratio_max: Maximum market cap to fully diluted valuation ratio Valid values: 0...1

          market_cap_fdv_ratio_min: Minimum market cap to fully diluted valuation ratio Valid values: 0...1

          market_cap_usd_max: Maximum market cap in USD

          market_cap_usd_min: Minimum market cap in USD

          order: Sort result by field. Default: market_cap_desc

          page: Page through results. Default: 1

          precision: Decimal places for currency price value

          price_change_percentage: Include price change percentage timeframe, comma-separated if querying more than
              1 timeframe. Valid values: `1h`, `24h`, `7d`, `14d`, `30d`, `200d`, `1y`

          price_change_percentage_duration: Timeframe for `price_change_percentage_min` and `price_change_percentage_max`.
              Required when either is set. Only used for filtering. To return price change
              fields, use `price_change_percentage`.

          price_change_percentage_max: Maximum price change percentage in USD

          price_change_percentage_min: Minimum price change percentage in USD

          price_usd_max: Maximum price in USD

          price_usd_min: Minimum price in USD

          sparkline: Include sparkline 7-day data. Default: false

          volume_usd_max: Maximum 24hr trading volume in USD

          volume_usd_min: Minimum 24hr trading volume in USD

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/coins/megafilter",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "vs_currency": vs_currency,
                        "asset_platform_id": asset_platform_id,
                        "category": category,
                        "exchange_id": exchange_id,
                        "fdv_usd_max": fdv_usd_max,
                        "fdv_usd_min": fdv_usd_min,
                        "include_rehypothecated": include_rehypothecated,
                        "locale": locale,
                        "market_cap_fdv_ratio_max": market_cap_fdv_ratio_max,
                        "market_cap_fdv_ratio_min": market_cap_fdv_ratio_min,
                        "market_cap_usd_max": market_cap_usd_max,
                        "market_cap_usd_min": market_cap_usd_min,
                        "order": order,
                        "page": page,
                        "precision": precision,
                        "price_change_percentage": price_change_percentage,
                        "price_change_percentage_duration": price_change_percentage_duration,
                        "price_change_percentage_max": price_change_percentage_max,
                        "price_change_percentage_min": price_change_percentage_min,
                        "price_usd_max": price_usd_max,
                        "price_usd_min": price_usd_min,
                        "sparkline": sparkline,
                        "volume_usd_max": volume_usd_max,
                        "volume_usd_min": volume_usd_min,
                    },
                    coin_get_megafilter_params.CoinGetMegafilterParams,
                ),
            ),
            cast_to=CoinGetMegafilterResponse,
        )


class CoinsResourceWithRawResponse:
    def __init__(self, coins: CoinsResource) -> None:
        self._coins = coins

        self.get_id = to_raw_response_wrapper(
            coins.get_id,
        )
        self.get_megafilter = to_raw_response_wrapper(
            coins.get_megafilter,
        )

    @cached_property
    def categories(self) -> CategoriesResourceWithRawResponse:
        return CategoriesResourceWithRawResponse(self._coins.categories)

    @cached_property
    def circulating_supply_chart(self) -> CirculatingSupplyChartResourceWithRawResponse:
        return CirculatingSupplyChartResourceWithRawResponse(self._coins.circulating_supply_chart)

    @cached_property
    def contract(self) -> ContractResourceWithRawResponse:
        return ContractResourceWithRawResponse(self._coins.contract)

    @cached_property
    def history(self) -> HistoryResourceWithRawResponse:
        return HistoryResourceWithRawResponse(self._coins.history)

    @cached_property
    def list(self) -> ListResourceWithRawResponse:
        return ListResourceWithRawResponse(self._coins.list)

    @cached_property
    def market_chart(self) -> MarketChartResourceWithRawResponse:
        return MarketChartResourceWithRawResponse(self._coins.market_chart)

    @cached_property
    def markets(self) -> MarketsResourceWithRawResponse:
        return MarketsResourceWithRawResponse(self._coins.markets)

    @cached_property
    def ohlc(self) -> OhlcResourceWithRawResponse:
        return OhlcResourceWithRawResponse(self._coins.ohlc)

    @cached_property
    def supply_breakdown(self) -> SupplyBreakdownResourceWithRawResponse:
        return SupplyBreakdownResourceWithRawResponse(self._coins.supply_breakdown)

    @cached_property
    def tickers(self) -> TickersResourceWithRawResponse:
        return TickersResourceWithRawResponse(self._coins.tickers)

    @cached_property
    def top_gainers_losers(self) -> TopGainersLosersResourceWithRawResponse:
        return TopGainersLosersResourceWithRawResponse(self._coins.top_gainers_losers)

    @cached_property
    def total_supply_chart(self) -> TotalSupplyChartResourceWithRawResponse:
        return TotalSupplyChartResourceWithRawResponse(self._coins.total_supply_chart)


class AsyncCoinsResourceWithRawResponse:
    def __init__(self, coins: AsyncCoinsResource) -> None:
        self._coins = coins

        self.get_id = async_to_raw_response_wrapper(
            coins.get_id,
        )
        self.get_megafilter = async_to_raw_response_wrapper(
            coins.get_megafilter,
        )

    @cached_property
    def categories(self) -> AsyncCategoriesResourceWithRawResponse:
        return AsyncCategoriesResourceWithRawResponse(self._coins.categories)

    @cached_property
    def circulating_supply_chart(self) -> AsyncCirculatingSupplyChartResourceWithRawResponse:
        return AsyncCirculatingSupplyChartResourceWithRawResponse(self._coins.circulating_supply_chart)

    @cached_property
    def contract(self) -> AsyncContractResourceWithRawResponse:
        return AsyncContractResourceWithRawResponse(self._coins.contract)

    @cached_property
    def history(self) -> AsyncHistoryResourceWithRawResponse:
        return AsyncHistoryResourceWithRawResponse(self._coins.history)

    @cached_property
    def list(self) -> AsyncListResourceWithRawResponse:
        return AsyncListResourceWithRawResponse(self._coins.list)

    @cached_property
    def market_chart(self) -> AsyncMarketChartResourceWithRawResponse:
        return AsyncMarketChartResourceWithRawResponse(self._coins.market_chart)

    @cached_property
    def markets(self) -> AsyncMarketsResourceWithRawResponse:
        return AsyncMarketsResourceWithRawResponse(self._coins.markets)

    @cached_property
    def ohlc(self) -> AsyncOhlcResourceWithRawResponse:
        return AsyncOhlcResourceWithRawResponse(self._coins.ohlc)

    @cached_property
    def supply_breakdown(self) -> AsyncSupplyBreakdownResourceWithRawResponse:
        return AsyncSupplyBreakdownResourceWithRawResponse(self._coins.supply_breakdown)

    @cached_property
    def tickers(self) -> AsyncTickersResourceWithRawResponse:
        return AsyncTickersResourceWithRawResponse(self._coins.tickers)

    @cached_property
    def top_gainers_losers(self) -> AsyncTopGainersLosersResourceWithRawResponse:
        return AsyncTopGainersLosersResourceWithRawResponse(self._coins.top_gainers_losers)

    @cached_property
    def total_supply_chart(self) -> AsyncTotalSupplyChartResourceWithRawResponse:
        return AsyncTotalSupplyChartResourceWithRawResponse(self._coins.total_supply_chart)


class CoinsResourceWithStreamingResponse:
    def __init__(self, coins: CoinsResource) -> None:
        self._coins = coins

        self.get_id = to_streamed_response_wrapper(
            coins.get_id,
        )
        self.get_megafilter = to_streamed_response_wrapper(
            coins.get_megafilter,
        )

    @cached_property
    def categories(self) -> CategoriesResourceWithStreamingResponse:
        return CategoriesResourceWithStreamingResponse(self._coins.categories)

    @cached_property
    def circulating_supply_chart(self) -> CirculatingSupplyChartResourceWithStreamingResponse:
        return CirculatingSupplyChartResourceWithStreamingResponse(self._coins.circulating_supply_chart)

    @cached_property
    def contract(self) -> ContractResourceWithStreamingResponse:
        return ContractResourceWithStreamingResponse(self._coins.contract)

    @cached_property
    def history(self) -> HistoryResourceWithStreamingResponse:
        return HistoryResourceWithStreamingResponse(self._coins.history)

    @cached_property
    def list(self) -> ListResourceWithStreamingResponse:
        return ListResourceWithStreamingResponse(self._coins.list)

    @cached_property
    def market_chart(self) -> MarketChartResourceWithStreamingResponse:
        return MarketChartResourceWithStreamingResponse(self._coins.market_chart)

    @cached_property
    def markets(self) -> MarketsResourceWithStreamingResponse:
        return MarketsResourceWithStreamingResponse(self._coins.markets)

    @cached_property
    def ohlc(self) -> OhlcResourceWithStreamingResponse:
        return OhlcResourceWithStreamingResponse(self._coins.ohlc)

    @cached_property
    def supply_breakdown(self) -> SupplyBreakdownResourceWithStreamingResponse:
        return SupplyBreakdownResourceWithStreamingResponse(self._coins.supply_breakdown)

    @cached_property
    def tickers(self) -> TickersResourceWithStreamingResponse:
        return TickersResourceWithStreamingResponse(self._coins.tickers)

    @cached_property
    def top_gainers_losers(self) -> TopGainersLosersResourceWithStreamingResponse:
        return TopGainersLosersResourceWithStreamingResponse(self._coins.top_gainers_losers)

    @cached_property
    def total_supply_chart(self) -> TotalSupplyChartResourceWithStreamingResponse:
        return TotalSupplyChartResourceWithStreamingResponse(self._coins.total_supply_chart)


class AsyncCoinsResourceWithStreamingResponse:
    def __init__(self, coins: AsyncCoinsResource) -> None:
        self._coins = coins

        self.get_id = async_to_streamed_response_wrapper(
            coins.get_id,
        )
        self.get_megafilter = async_to_streamed_response_wrapper(
            coins.get_megafilter,
        )

    @cached_property
    def categories(self) -> AsyncCategoriesResourceWithStreamingResponse:
        return AsyncCategoriesResourceWithStreamingResponse(self._coins.categories)

    @cached_property
    def circulating_supply_chart(self) -> AsyncCirculatingSupplyChartResourceWithStreamingResponse:
        return AsyncCirculatingSupplyChartResourceWithStreamingResponse(self._coins.circulating_supply_chart)

    @cached_property
    def contract(self) -> AsyncContractResourceWithStreamingResponse:
        return AsyncContractResourceWithStreamingResponse(self._coins.contract)

    @cached_property
    def history(self) -> AsyncHistoryResourceWithStreamingResponse:
        return AsyncHistoryResourceWithStreamingResponse(self._coins.history)

    @cached_property
    def list(self) -> AsyncListResourceWithStreamingResponse:
        return AsyncListResourceWithStreamingResponse(self._coins.list)

    @cached_property
    def market_chart(self) -> AsyncMarketChartResourceWithStreamingResponse:
        return AsyncMarketChartResourceWithStreamingResponse(self._coins.market_chart)

    @cached_property
    def markets(self) -> AsyncMarketsResourceWithStreamingResponse:
        return AsyncMarketsResourceWithStreamingResponse(self._coins.markets)

    @cached_property
    def ohlc(self) -> AsyncOhlcResourceWithStreamingResponse:
        return AsyncOhlcResourceWithStreamingResponse(self._coins.ohlc)

    @cached_property
    def supply_breakdown(self) -> AsyncSupplyBreakdownResourceWithStreamingResponse:
        return AsyncSupplyBreakdownResourceWithStreamingResponse(self._coins.supply_breakdown)

    @cached_property
    def tickers(self) -> AsyncTickersResourceWithStreamingResponse:
        return AsyncTickersResourceWithStreamingResponse(self._coins.tickers)

    @cached_property
    def top_gainers_losers(self) -> AsyncTopGainersLosersResourceWithStreamingResponse:
        return AsyncTopGainersLosersResourceWithStreamingResponse(self._coins.top_gainers_losers)

    @cached_property
    def total_supply_chart(self) -> AsyncTotalSupplyChartResourceWithStreamingResponse:
        return AsyncTotalSupplyChartResourceWithStreamingResponse(self._coins.total_supply_chart)
