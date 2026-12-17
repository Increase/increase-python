# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from increase import Increase, AsyncIncrease
from tests.utils import assert_matches_type
from increase.types import SecurityAuditLog
from increase.pagination import SyncPage, AsyncPage

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSecurityAuditLogs:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_retrieve(self, client: Increase) -> None:
        security_audit_log = client.security_audit_logs.retrieve(
            "security_audit_log_j8yr0rnv3ohe4mn1jaef",
        )
        assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Increase) -> None:

        response = client.security_audit_logs.with_raw_response.retrieve(
            "security_audit_log_j8yr0rnv3ohe4mn1jaef",
        )

        assert response.is_closed is True
        security_audit_log = response.parse()
        assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Increase) -> None:
        with client.security_audit_logs.with_streaming_response.retrieve(
            "security_audit_log_j8yr0rnv3ohe4mn1jaef",
        ) as response:
            assert not response.is_closed

            security_audit_log = response.parse()
            assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Increase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `security_audit_log_id` but received ''"):
            client.security_audit_logs.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_list(self, client: Increase) -> None:
        security_audit_log = client.security_audit_logs.list()
        assert_matches_type(SyncPage[SecurityAuditLog], security_audit_log, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Increase) -> None:
        security_audit_log = client.security_audit_logs.list(
            cursor="cursor",
            limit=1,
        )
        assert_matches_type(SyncPage[SecurityAuditLog], security_audit_log, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Increase) -> None:

        response = client.security_audit_logs.with_raw_response.list()

        assert response.is_closed is True
        security_audit_log = response.parse()
        assert_matches_type(SyncPage[SecurityAuditLog], security_audit_log, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Increase) -> None:
        with client.security_audit_logs.with_streaming_response.list() as response:
            assert not response.is_closed

            security_audit_log = response.parse()
            assert_matches_type(SyncPage[SecurityAuditLog], security_audit_log, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncSecurityAuditLogs:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncIncrease) -> None:
        security_audit_log = await async_client.security_audit_logs.retrieve(
            "security_audit_log_j8yr0rnv3ohe4mn1jaef",
        )
        assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncIncrease) -> None:

        response = await async_client.security_audit_logs.with_raw_response.retrieve(
            "security_audit_log_j8yr0rnv3ohe4mn1jaef",
        )

        assert response.is_closed is True
        security_audit_log = await response.parse()
        assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncIncrease) -> None:
        async with async_client.security_audit_logs.with_streaming_response.retrieve(
            "security_audit_log_j8yr0rnv3ohe4mn1jaef",
        ) as response:
            assert not response.is_closed

            security_audit_log = await response.parse()
            assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncIncrease) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `security_audit_log_id` but received ''"):
            await async_client.security_audit_logs.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncIncrease) -> None:
        security_audit_log = await async_client.security_audit_logs.list()
        assert_matches_type(AsyncPage[SecurityAuditLog], security_audit_log, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncIncrease) -> None:
        security_audit_log = await async_client.security_audit_logs.list(
            cursor="cursor",
            limit=1,
        )
        assert_matches_type(AsyncPage[SecurityAuditLog], security_audit_log, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncIncrease) -> None:

        response = await async_client.security_audit_logs.with_raw_response.list()

        assert response.is_closed is True
        security_audit_log = await response.parse()
        assert_matches_type(AsyncPage[SecurityAuditLog], security_audit_log, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncIncrease) -> None:
        async with async_client.security_audit_logs.with_streaming_response.list() as response:
            assert not response.is_closed

            security_audit_log = await response.parse()
            assert_matches_type(AsyncPage[SecurityAuditLog], security_audit_log, path=["response"])

        assert cast(Any, response.is_closed) is True
