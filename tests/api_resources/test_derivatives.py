# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from coingecko_sdk import Coingecko, AsyncCoingecko
from coingecko_sdk.types import (
    DerivativeGetResponse,
    DerivativeGetLiquidationMapResponse,
    DerivativeGetLiquidationHeatmapResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDerivatives:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get(self, client: Coingecko) -> None:
        derivative = client.derivatives.get()
        assert_matches_type(DerivativeGetResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_with_all_params(self, client: Coingecko) -> None:
        derivative = client.derivatives.get(
            coin_ids="coin_ids",
            contract_type="perpetual",
            exchange_ids="exchange_ids",
            order="open_interest_desc",
            page=0,
            per_page=0,
            rwa_ids="rwa_ids",
        )
        assert_matches_type(DerivativeGetResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get(self, client: Coingecko) -> None:
        response = client.derivatives.with_raw_response.get()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        derivative = response.parse()
        assert_matches_type(DerivativeGetResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get(self, client: Coingecko) -> None:
        with client.derivatives.with_streaming_response.get() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            derivative = response.parse()
            assert_matches_type(DerivativeGetResponse, derivative, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_liquidation_heatmap(self, client: Coingecko) -> None:
        derivative = client.derivatives.get_liquidation_heatmap(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        )
        assert_matches_type(DerivativeGetLiquidationHeatmapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_liquidation_heatmap_with_all_params(self, client: Coingecko) -> None:
        derivative = client.derivatives.get_liquidation_heatmap(
            coin_id="bitcoin",
            exchange_id="binance_futures",
            duration="12h",
            model="a",
        )
        assert_matches_type(DerivativeGetLiquidationHeatmapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_liquidation_heatmap(self, client: Coingecko) -> None:
        response = client.derivatives.with_raw_response.get_liquidation_heatmap(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        derivative = response.parse()
        assert_matches_type(DerivativeGetLiquidationHeatmapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_liquidation_heatmap(self, client: Coingecko) -> None:
        with client.derivatives.with_streaming_response.get_liquidation_heatmap(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            derivative = response.parse()
            assert_matches_type(DerivativeGetLiquidationHeatmapResponse, derivative, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_liquidation_map(self, client: Coingecko) -> None:
        derivative = client.derivatives.get_liquidation_map(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        )
        assert_matches_type(DerivativeGetLiquidationMapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_liquidation_map_with_all_params(self, client: Coingecko) -> None:
        derivative = client.derivatives.get_liquidation_map(
            coin_id="bitcoin",
            exchange_id="binance_futures",
            duration="12h",
            model="a",
        )
        assert_matches_type(DerivativeGetLiquidationMapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_liquidation_map(self, client: Coingecko) -> None:
        response = client.derivatives.with_raw_response.get_liquidation_map(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        derivative = response.parse()
        assert_matches_type(DerivativeGetLiquidationMapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_liquidation_map(self, client: Coingecko) -> None:
        with client.derivatives.with_streaming_response.get_liquidation_map(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            derivative = response.parse()
            assert_matches_type(DerivativeGetLiquidationMapResponse, derivative, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncDerivatives:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get(self, async_client: AsyncCoingecko) -> None:
        derivative = await async_client.derivatives.get()
        assert_matches_type(DerivativeGetResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_with_all_params(self, async_client: AsyncCoingecko) -> None:
        derivative = await async_client.derivatives.get(
            coin_ids="coin_ids",
            contract_type="perpetual",
            exchange_ids="exchange_ids",
            order="open_interest_desc",
            page=0,
            per_page=0,
            rwa_ids="rwa_ids",
        )
        assert_matches_type(DerivativeGetResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get(self, async_client: AsyncCoingecko) -> None:
        response = await async_client.derivatives.with_raw_response.get()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        derivative = await response.parse()
        assert_matches_type(DerivativeGetResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncCoingecko) -> None:
        async with async_client.derivatives.with_streaming_response.get() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            derivative = await response.parse()
            assert_matches_type(DerivativeGetResponse, derivative, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_liquidation_heatmap(self, async_client: AsyncCoingecko) -> None:
        derivative = await async_client.derivatives.get_liquidation_heatmap(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        )
        assert_matches_type(DerivativeGetLiquidationHeatmapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_liquidation_heatmap_with_all_params(self, async_client: AsyncCoingecko) -> None:
        derivative = await async_client.derivatives.get_liquidation_heatmap(
            coin_id="bitcoin",
            exchange_id="binance_futures",
            duration="12h",
            model="a",
        )
        assert_matches_type(DerivativeGetLiquidationHeatmapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_liquidation_heatmap(self, async_client: AsyncCoingecko) -> None:
        response = await async_client.derivatives.with_raw_response.get_liquidation_heatmap(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        derivative = await response.parse()
        assert_matches_type(DerivativeGetLiquidationHeatmapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_liquidation_heatmap(self, async_client: AsyncCoingecko) -> None:
        async with async_client.derivatives.with_streaming_response.get_liquidation_heatmap(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            derivative = await response.parse()
            assert_matches_type(DerivativeGetLiquidationHeatmapResponse, derivative, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_liquidation_map(self, async_client: AsyncCoingecko) -> None:
        derivative = await async_client.derivatives.get_liquidation_map(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        )
        assert_matches_type(DerivativeGetLiquidationMapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_liquidation_map_with_all_params(self, async_client: AsyncCoingecko) -> None:
        derivative = await async_client.derivatives.get_liquidation_map(
            coin_id="bitcoin",
            exchange_id="binance_futures",
            duration="12h",
            model="a",
        )
        assert_matches_type(DerivativeGetLiquidationMapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_liquidation_map(self, async_client: AsyncCoingecko) -> None:
        response = await async_client.derivatives.with_raw_response.get_liquidation_map(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        derivative = await response.parse()
        assert_matches_type(DerivativeGetLiquidationMapResponse, derivative, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_liquidation_map(self, async_client: AsyncCoingecko) -> None:
        async with async_client.derivatives.with_streaming_response.get_liquidation_map(
            coin_id="bitcoin",
            exchange_id="binance_futures",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            derivative = await response.parse()
            assert_matches_type(DerivativeGetLiquidationMapResponse, derivative, path=["response"])

        assert cast(Any, response.is_closed) is True
