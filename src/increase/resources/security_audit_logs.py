# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..types import security_audit_log_list_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncPage, AsyncPage
from .._base_client import AsyncPaginator, make_request_options
from ..types.security_audit_log import SecurityAuditLog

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

    def retrieve(
        self,
        security_audit_log_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SecurityAuditLog:
        """
        Retrieve a Security Audit Log

        Args:
          security_audit_log_id: The identifier of the Security Audit Log.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not security_audit_log_id:
            raise ValueError(
                f"Expected a non-empty value for `security_audit_log_id` but received {security_audit_log_id!r}"
            )
        return self._get(
            path_template("/security_audit_logs/{security_audit_log_id}", security_audit_log_id=security_audit_log_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SecurityAuditLog,
        )

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPage[SecurityAuditLog]:
        """
        List Security Audit Logs

        Args:
          cursor: Return the page of entries after this one.

          limit: Limit the size of the list that is returned. The default (and maximum) is 100
              objects.

              Defaults to `100`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/security_audit_logs",
            page=SyncPage[SecurityAuditLog],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                    },
                    security_audit_log_list_params.SecurityAuditLogListParams,
                ),
            ),
            model=SecurityAuditLog,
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

    async def retrieve(
        self,
        security_audit_log_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SecurityAuditLog:
        """
        Retrieve a Security Audit Log

        Args:
          security_audit_log_id: The identifier of the Security Audit Log.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not security_audit_log_id:
            raise ValueError(
                f"Expected a non-empty value for `security_audit_log_id` but received {security_audit_log_id!r}"
            )
        return await self._get(
            path_template("/security_audit_logs/{security_audit_log_id}", security_audit_log_id=security_audit_log_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SecurityAuditLog,
        )

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[SecurityAuditLog, AsyncPage[SecurityAuditLog]]:
        """
        List Security Audit Logs

        Args:
          cursor: Return the page of entries after this one.

          limit: Limit the size of the list that is returned. The default (and maximum) is 100
              objects.

              Defaults to `100`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/security_audit_logs",
            page=AsyncPage[SecurityAuditLog],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                    },
                    security_audit_log_list_params.SecurityAuditLogListParams,
                ),
            ),
            model=SecurityAuditLog,
        )


class SecurityAuditLogsResourceWithRawResponse:
    def __init__(self, security_audit_logs: SecurityAuditLogsResource) -> None:
        self._security_audit_logs = security_audit_logs

        self.retrieve = to_raw_response_wrapper(
            security_audit_logs.retrieve,
        )
        self.list = to_raw_response_wrapper(
            security_audit_logs.list,
        )


class AsyncSecurityAuditLogsResourceWithRawResponse:
    def __init__(self, security_audit_logs: AsyncSecurityAuditLogsResource) -> None:
        self._security_audit_logs = security_audit_logs

        self.retrieve = async_to_raw_response_wrapper(
            security_audit_logs.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            security_audit_logs.list,
        )


class SecurityAuditLogsResourceWithStreamingResponse:
    def __init__(self, security_audit_logs: SecurityAuditLogsResource) -> None:
        self._security_audit_logs = security_audit_logs

        self.retrieve = to_streamed_response_wrapper(
            security_audit_logs.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            security_audit_logs.list,
        )


class AsyncSecurityAuditLogsResourceWithStreamingResponse:
    def __init__(self, security_audit_logs: AsyncSecurityAuditLogsResource) -> None:
        self._security_audit_logs = security_audit_logs

        self.retrieve = async_to_streamed_response_wrapper(
            security_audit_logs.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            security_audit_logs.list,
        )
