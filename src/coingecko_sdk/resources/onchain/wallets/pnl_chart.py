# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.onchain.wallets import pnl_chart_get_params
from ....types.onchain.wallets.pnl_chart_get_response import PnlChartGetResponse

__all__ = ["PnlChartResource", "AsyncPnlChartResource"]


class PnlChartResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PnlChartResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/coingecko/coingecko-python#accessing-raw-response-data-eg-headers
        """
        return PnlChartResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PnlChartResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/coingecko/coingecko-python#with_streaming_response
        """
        return PnlChartResourceWithStreamingResponse(self)

    def get(
        self,
        address: str,
        *,
        networks: str,
        days: int | Omit = omit,
        interval: Literal["daily"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PnlChartGetResponse:
        """
        To query the daily realized PnL of a wallet address across networks

        Args:
          networks: Query PnL by networks, comma-separated if more than one. \\**refers to
              [supported networks](/reference/wallet-pnl-chart#supported-networks).

          days:
              Data up to number of days ago, including today. Default value: 30 Valid values:
              1...365

          interval: Data interval. Default value: daily

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not address:
            raise ValueError(f"Expected a non-empty value for `address` but received {address!r}")
        return self._get(
            path_template("/onchain/wallets/{address}/pnl_chart", address=address),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "networks": networks,
                        "days": days,
                        "interval": interval,
                    },
                    pnl_chart_get_params.PnlChartGetParams,
                ),
            ),
            cast_to=PnlChartGetResponse,
        )


class AsyncPnlChartResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPnlChartResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/coingecko/coingecko-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPnlChartResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPnlChartResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/coingecko/coingecko-python#with_streaming_response
        """
        return AsyncPnlChartResourceWithStreamingResponse(self)

    async def get(
        self,
        address: str,
        *,
        networks: str,
        days: int | Omit = omit,
        interval: Literal["daily"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PnlChartGetResponse:
        """
        To query the daily realized PnL of a wallet address across networks

        Args:
          networks: Query PnL by networks, comma-separated if more than one. \\**refers to
              [supported networks](/reference/wallet-pnl-chart#supported-networks).

          days:
              Data up to number of days ago, including today. Default value: 30 Valid values:
              1...365

          interval: Data interval. Default value: daily

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not address:
            raise ValueError(f"Expected a non-empty value for `address` but received {address!r}")
        return await self._get(
            path_template("/onchain/wallets/{address}/pnl_chart", address=address),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "networks": networks,
                        "days": days,
                        "interval": interval,
                    },
                    pnl_chart_get_params.PnlChartGetParams,
                ),
            ),
            cast_to=PnlChartGetResponse,
        )


class PnlChartResourceWithRawResponse:
    def __init__(self, pnl_chart: PnlChartResource) -> None:
        self._pnl_chart = pnl_chart

        self.get = to_raw_response_wrapper(
            pnl_chart.get,
        )


class AsyncPnlChartResourceWithRawResponse:
    def __init__(self, pnl_chart: AsyncPnlChartResource) -> None:
        self._pnl_chart = pnl_chart

        self.get = async_to_raw_response_wrapper(
            pnl_chart.get,
        )


class PnlChartResourceWithStreamingResponse:
    def __init__(self, pnl_chart: PnlChartResource) -> None:
        self._pnl_chart = pnl_chart

        self.get = to_streamed_response_wrapper(
            pnl_chart.get,
        )


class AsyncPnlChartResourceWithStreamingResponse:
    def __init__(self, pnl_chart: AsyncPnlChartResource) -> None:
        self._pnl_chart = pnl_chart

        self.get = async_to_streamed_response_wrapper(
            pnl_chart.get,
        )
