# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ...types import (
    derivative_get_params,
    derivative_get_liquidation_map_params,
    derivative_get_liquidation_heatmap_params,
)
from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from .exchanges import (
    ExchangesResource,
    AsyncExchangesResource,
    ExchangesResourceWithRawResponse,
    AsyncExchangesResourceWithRawResponse,
    ExchangesResourceWithStreamingResponse,
    AsyncExchangesResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .underlyings import (
    UnderlyingsResource,
    AsyncUnderlyingsResource,
    UnderlyingsResourceWithRawResponse,
    AsyncUnderlyingsResourceWithRawResponse,
    UnderlyingsResourceWithStreamingResponse,
    AsyncUnderlyingsResourceWithStreamingResponse,
)
from ..._base_client import make_request_options
from ...types.derivative_get_response import DerivativeGetResponse
from ...types.derivative_get_liquidation_map_response import DerivativeGetLiquidationMapResponse
from ...types.derivative_get_liquidation_heatmap_response import DerivativeGetLiquidationHeatmapResponse

__all__ = ["DerivativesResource", "AsyncDerivativesResource"]


class DerivativesResource(SyncAPIResource):
    @cached_property
    def exchanges(self) -> ExchangesResource:
        return ExchangesResource(self._client)

    @cached_property
    def underlyings(self) -> UnderlyingsResource:
        return UnderlyingsResource(self._client)

    @cached_property
    def with_raw_response(self) -> DerivativesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/coingecko/coingecko-python#accessing-raw-response-data-eg-headers
        """
        return DerivativesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DerivativesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/coingecko/coingecko-python#with_streaming_response
        """
        return DerivativesResourceWithStreamingResponse(self)

    def get(
        self,
        *,
        coin_ids: str | Omit = omit,
        contract_type: Literal["perpetual", "futures"] | Omit = omit,
        exchange_ids: str | Omit = omit,
        order: Literal["open_interest_desc", "open_interest_asc", "volume_desc", "volume_asc"] | Omit = omit,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        rwa_ids: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DerivativeGetResponse:
        """
        To query all the tickers from derivatives exchanges on CoinGecko

        Args:
          coin_ids: Coins' IDs, comma-separated if querying more than 1 coin. \\**refers to
              [`/coins/list`](/reference/coins-list)

          contract_type: Filter by contract type.

          exchange_ids: Derivatives exchanges' IDs, comma-separated if querying more than 1 exchange.
              \\**refers to
              [`/derivatives/exchanges/list`](/reference/derivatives-exchanges-list)

          order: Sort result by field.

          page: Page through results. Default: 1

          per_page: Total results per page. Default: 100 Valid values: 1...250

          rwa_ids: RWAs' IDs, comma-separated if querying more than 1 RWA. \\**refers to
              [`/rwas/list`](/reference/rwas-list)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/derivatives",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "coin_ids": coin_ids,
                        "contract_type": contract_type,
                        "exchange_ids": exchange_ids,
                        "order": order,
                        "page": page,
                        "per_page": per_page,
                        "rwa_ids": rwa_ids,
                    },
                    derivative_get_params.DerivativeGetParams,
                ),
            ),
            cast_to=DerivativeGetResponse,
        )

    def get_liquidation_heatmap(
        self,
        *,
        coin_id: Literal["bitcoin", "ethereum", "solana", "binancecoin", "ripple"],
        exchange_id: Literal["binance_futures", "bybit", "gate_futures"],
        duration: Literal["12h", "24h", "3d", "7d", "30d"] | Omit = omit,
        model: Literal["a", "b"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DerivativeGetLiquidationHeatmapResponse:
        """
        To query the estimated liquidation heatmap of a USDT perpetual contract, based
        on its price and open interest

        Args:
          coin_id: Coin ID.

          exchange_id: Derivatives exchange ID.

          duration: Time range. Default: 24h

          model: Liquidation model. Default: a

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/derivatives/liquidation_heatmap",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "coin_id": coin_id,
                        "exchange_id": exchange_id,
                        "duration": duration,
                        "model": model,
                    },
                    derivative_get_liquidation_heatmap_params.DerivativeGetLiquidationHeatmapParams,
                ),
            ),
            cast_to=DerivativeGetLiquidationHeatmapResponse,
        )

    def get_liquidation_map(
        self,
        *,
        coin_id: Literal["bitcoin", "ethereum", "solana", "binancecoin", "ripple"],
        exchange_id: Literal["binance_futures", "bybit", "gate_futures"],
        duration: Literal["12h", "24h", "3d", "7d", "30d"] | Omit = omit,
        model: Literal["a", "b"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DerivativeGetLiquidationMapResponse:
        """
        To query the estimated liquidation levels still open on a USDT perpetual
        contract, by price, side and leverage

        Args:
          coin_id: Coin ID.

          exchange_id: Derivatives exchange ID.

          duration: Time range. Default: 24h

          model: Liquidation model. Default: a

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/derivatives/liquidation_map",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "coin_id": coin_id,
                        "exchange_id": exchange_id,
                        "duration": duration,
                        "model": model,
                    },
                    derivative_get_liquidation_map_params.DerivativeGetLiquidationMapParams,
                ),
            ),
            cast_to=DerivativeGetLiquidationMapResponse,
        )


class AsyncDerivativesResource(AsyncAPIResource):
    @cached_property
    def exchanges(self) -> AsyncExchangesResource:
        return AsyncExchangesResource(self._client)

    @cached_property
    def underlyings(self) -> AsyncUnderlyingsResource:
        return AsyncUnderlyingsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncDerivativesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/coingecko/coingecko-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDerivativesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDerivativesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/coingecko/coingecko-python#with_streaming_response
        """
        return AsyncDerivativesResourceWithStreamingResponse(self)

    async def get(
        self,
        *,
        coin_ids: str | Omit = omit,
        contract_type: Literal["perpetual", "futures"] | Omit = omit,
        exchange_ids: str | Omit = omit,
        order: Literal["open_interest_desc", "open_interest_asc", "volume_desc", "volume_asc"] | Omit = omit,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        rwa_ids: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DerivativeGetResponse:
        """
        To query all the tickers from derivatives exchanges on CoinGecko

        Args:
          coin_ids: Coins' IDs, comma-separated if querying more than 1 coin. \\**refers to
              [`/coins/list`](/reference/coins-list)

          contract_type: Filter by contract type.

          exchange_ids: Derivatives exchanges' IDs, comma-separated if querying more than 1 exchange.
              \\**refers to
              [`/derivatives/exchanges/list`](/reference/derivatives-exchanges-list)

          order: Sort result by field.

          page: Page through results. Default: 1

          per_page: Total results per page. Default: 100 Valid values: 1...250

          rwa_ids: RWAs' IDs, comma-separated if querying more than 1 RWA. \\**refers to
              [`/rwas/list`](/reference/rwas-list)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/derivatives",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "coin_ids": coin_ids,
                        "contract_type": contract_type,
                        "exchange_ids": exchange_ids,
                        "order": order,
                        "page": page,
                        "per_page": per_page,
                        "rwa_ids": rwa_ids,
                    },
                    derivative_get_params.DerivativeGetParams,
                ),
            ),
            cast_to=DerivativeGetResponse,
        )

    async def get_liquidation_heatmap(
        self,
        *,
        coin_id: Literal["bitcoin", "ethereum", "solana", "binancecoin", "ripple"],
        exchange_id: Literal["binance_futures", "bybit", "gate_futures"],
        duration: Literal["12h", "24h", "3d", "7d", "30d"] | Omit = omit,
        model: Literal["a", "b"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DerivativeGetLiquidationHeatmapResponse:
        """
        To query the estimated liquidation heatmap of a USDT perpetual contract, based
        on its price and open interest

        Args:
          coin_id: Coin ID.

          exchange_id: Derivatives exchange ID.

          duration: Time range. Default: 24h

          model: Liquidation model. Default: a

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/derivatives/liquidation_heatmap",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "coin_id": coin_id,
                        "exchange_id": exchange_id,
                        "duration": duration,
                        "model": model,
                    },
                    derivative_get_liquidation_heatmap_params.DerivativeGetLiquidationHeatmapParams,
                ),
            ),
            cast_to=DerivativeGetLiquidationHeatmapResponse,
        )

    async def get_liquidation_map(
        self,
        *,
        coin_id: Literal["bitcoin", "ethereum", "solana", "binancecoin", "ripple"],
        exchange_id: Literal["binance_futures", "bybit", "gate_futures"],
        duration: Literal["12h", "24h", "3d", "7d", "30d"] | Omit = omit,
        model: Literal["a", "b"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DerivativeGetLiquidationMapResponse:
        """
        To query the estimated liquidation levels still open on a USDT perpetual
        contract, by price, side and leverage

        Args:
          coin_id: Coin ID.

          exchange_id: Derivatives exchange ID.

          duration: Time range. Default: 24h

          model: Liquidation model. Default: a

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/derivatives/liquidation_map",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "coin_id": coin_id,
                        "exchange_id": exchange_id,
                        "duration": duration,
                        "model": model,
                    },
                    derivative_get_liquidation_map_params.DerivativeGetLiquidationMapParams,
                ),
            ),
            cast_to=DerivativeGetLiquidationMapResponse,
        )


class DerivativesResourceWithRawResponse:
    def __init__(self, derivatives: DerivativesResource) -> None:
        self._derivatives = derivatives

        self.get = to_raw_response_wrapper(
            derivatives.get,
        )
        self.get_liquidation_heatmap = to_raw_response_wrapper(
            derivatives.get_liquidation_heatmap,
        )
        self.get_liquidation_map = to_raw_response_wrapper(
            derivatives.get_liquidation_map,
        )

    @cached_property
    def exchanges(self) -> ExchangesResourceWithRawResponse:
        return ExchangesResourceWithRawResponse(self._derivatives.exchanges)

    @cached_property
    def underlyings(self) -> UnderlyingsResourceWithRawResponse:
        return UnderlyingsResourceWithRawResponse(self._derivatives.underlyings)


class AsyncDerivativesResourceWithRawResponse:
    def __init__(self, derivatives: AsyncDerivativesResource) -> None:
        self._derivatives = derivatives

        self.get = async_to_raw_response_wrapper(
            derivatives.get,
        )
        self.get_liquidation_heatmap = async_to_raw_response_wrapper(
            derivatives.get_liquidation_heatmap,
        )
        self.get_liquidation_map = async_to_raw_response_wrapper(
            derivatives.get_liquidation_map,
        )

    @cached_property
    def exchanges(self) -> AsyncExchangesResourceWithRawResponse:
        return AsyncExchangesResourceWithRawResponse(self._derivatives.exchanges)

    @cached_property
    def underlyings(self) -> AsyncUnderlyingsResourceWithRawResponse:
        return AsyncUnderlyingsResourceWithRawResponse(self._derivatives.underlyings)


class DerivativesResourceWithStreamingResponse:
    def __init__(self, derivatives: DerivativesResource) -> None:
        self._derivatives = derivatives

        self.get = to_streamed_response_wrapper(
            derivatives.get,
        )
        self.get_liquidation_heatmap = to_streamed_response_wrapper(
            derivatives.get_liquidation_heatmap,
        )
        self.get_liquidation_map = to_streamed_response_wrapper(
            derivatives.get_liquidation_map,
        )

    @cached_property
    def exchanges(self) -> ExchangesResourceWithStreamingResponse:
        return ExchangesResourceWithStreamingResponse(self._derivatives.exchanges)

    @cached_property
    def underlyings(self) -> UnderlyingsResourceWithStreamingResponse:
        return UnderlyingsResourceWithStreamingResponse(self._derivatives.underlyings)


class AsyncDerivativesResourceWithStreamingResponse:
    def __init__(self, derivatives: AsyncDerivativesResource) -> None:
        self._derivatives = derivatives

        self.get = async_to_streamed_response_wrapper(
            derivatives.get,
        )
        self.get_liquidation_heatmap = async_to_streamed_response_wrapper(
            derivatives.get_liquidation_heatmap,
        )
        self.get_liquidation_map = async_to_streamed_response_wrapper(
            derivatives.get_liquidation_map,
        )

    @cached_property
    def exchanges(self) -> AsyncExchangesResourceWithStreamingResponse:
        return AsyncExchangesResourceWithStreamingResponse(self._derivatives.exchanges)

    @cached_property
    def underlyings(self) -> AsyncUnderlyingsResourceWithStreamingResponse:
        return AsyncUnderlyingsResourceWithStreamingResponse(self._derivatives.underlyings)
