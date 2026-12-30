# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.security_audit_log import SecurityAuditLog

__all__ = ["SecurityAuditLogsResource", "AsyncSecurityAuditLogsResource"]


class SecurityAuditLogsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SecurityAuditLogsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Increase/increase-python#accessing-raw-response-data-eg-headers
        """
        return SecurityAuditLogsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SecurityAuditLogsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Increase/increase-python#with_streaming_response
        """
        return SecurityAuditLogsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SecurityAuditLog:
        """
        Simulate a [Security Audit Log](#security-audit-logs) in Sandbox, which are
        otherwise not created in that environment. This creates a `changed_password`
        audit log. It does not actually change any user's password.
        """
        return self._post(
            "/simulations/security_audit_logs",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SecurityAuditLog,
        )


class AsyncSecurityAuditLogsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSecurityAuditLogsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Increase/increase-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSecurityAuditLogsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSecurityAuditLogsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Increase/increase-python#with_streaming_response
        """
        return AsyncSecurityAuditLogsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SecurityAuditLog:
        """
        Simulate a [Security Audit Log](#security-audit-logs) in Sandbox, which are
        otherwise not created in that environment. This creates a `changed_password`
        audit log. It does not actually change any user's password.
        """
        return await self._post(
            "/simulations/security_audit_logs",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SecurityAuditLog,
        )


class SecurityAuditLogsResourceWithRawResponse:
    def __init__(self, security_audit_logs: SecurityAuditLogsResource) -> None:
        self._security_audit_logs = security_audit_logs

        self.create = to_raw_response_wrapper(
            security_audit_logs.create,
        )


class AsyncSecurityAuditLogsResourceWithRawResponse:
    def __init__(self, security_audit_logs: AsyncSecurityAuditLogsResource) -> None:
        self._security_audit_logs = security_audit_logs

        self.create = async_to_raw_response_wrapper(
            security_audit_logs.create,
        )


class SecurityAuditLogsResourceWithStreamingResponse:
    def __init__(self, security_audit_logs: SecurityAuditLogsResource) -> None:
        self._security_audit_logs = security_audit_logs

        self.create = to_streamed_response_wrapper(
            security_audit_logs.create,
        )


class AsyncSecurityAuditLogsResourceWithStreamingResponse:
    def __init__(self, security_audit_logs: AsyncSecurityAuditLogsResource) -> None:
        self._security_audit_logs = security_audit_logs

        self.create = async_to_streamed_response_wrapper(
            security_audit_logs.create,
        )
