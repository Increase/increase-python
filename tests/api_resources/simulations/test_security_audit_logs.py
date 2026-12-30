# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from increase import Increase, AsyncIncrease
from tests.utils import assert_matches_type
from increase.types import SecurityAuditLog

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSecurityAuditLogs:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Increase) -> None:
        security_audit_log = client.simulations.security_audit_logs.create()
        assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Increase) -> None:

        response = client.simulations.security_audit_logs.with_raw_response.create()

        assert response.is_closed is True
        security_audit_log = response.parse()
        assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Increase) -> None:
        with client.simulations.security_audit_logs.with_streaming_response.create() as response:
            assert not response.is_closed

            security_audit_log = response.parse()
            assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncSecurityAuditLogs:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncIncrease) -> None:
        security_audit_log = await async_client.simulations.security_audit_logs.create()
        assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncIncrease) -> None:

        response = await async_client.simulations.security_audit_logs.with_raw_response.create()

        assert response.is_closed is True
        security_audit_log = await response.parse()
        assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncIncrease) -> None:
        async with async_client.simulations.security_audit_logs.with_streaming_response.create() as response:
            assert not response.is_closed

            security_audit_log = await response.parse()
            assert_matches_type(SecurityAuditLog, security_audit_log, path=["response"])

        assert cast(Any, response.is_closed) is True
