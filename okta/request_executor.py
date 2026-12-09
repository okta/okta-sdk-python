# The Okta software accompanied by this notice is provided pursuant to the following terms:
# Copyright © 2025-Present, Okta, Inc.
# Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the
# License.
# You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0.
# Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS
# IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and limitations under the License.
# coding: utf-8

import asyncio
import json
import logging
import time
import warnings
from http import HTTPStatus
from typing import Any, Dict

from okta.constants import (
    DPOP_USER_AGENT_EXTENSION,
    LOGGER_NAME,
    MAX_DPOP_NONCE_RETRIES,
)
from okta.error_messages import ERROR_MESSAGE_429_MISSING_DATE_X_RESET
from okta.errors.dpop_errors import get_dpop_error_message, is_dpop_error
from okta.http_client import HTTPClient
from okta.oauth import OAuth
from okta.user_agent import UserAgent
from okta.utils import convert_date_time_to_seconds, truncate_url

logger = logging.getLogger(LOGGER_NAME)


class RequestExecutor:
    """
    This class handles all of the requests sent by the Okta Client.
    """

    RETRY_COUNT_HEADER = "X-Okta-Retry-Count"
    RETRY_FOR_HEADER = "X-Okta-Retry-For"

    def __init__(self, config, cache, http_client=None):
        """
        Constructor for Request Executor object for Okta Client.

        Args:
            config (dict): Configuration dictionary with client settings.
            cache (Cache): Cache instance (OktaCache or NoOpCache).
            http_client (type, optional): HTTP client class. Defaults to HTTPClient.
        """
        # Raise Value Error if numerical inputs are invalid (< 0)
        self._request_timeout = config["client"].get("requestTimeout", 0)
        if self._request_timeout < 0:
            raise ValueError(
                (
                    "okta.client.requestTimeout provided as "
                    f"{self._request_timeout} but must be 0 (disabled) or "
                    "greater than zero"
                )
            )
        self._max_retries = config["client"]["rateLimit"].get("maxRetries", 2)
        if self._max_retries < 0:
            raise ValueError(
                (
                    "okta.client.rateLimit.maxRetries provided as "
                    f"{self._max_retries} but must be 0 (disabled) or "
                    "greater than zero"
                )
            )
        # Setup other fields
        self._authorization_mode = config["client"]["authorizationMode"]
        self._base_url = config["client"]["orgUrl"]
        self._config = config
        self._cache = cache
        self._default_headers = {
            "User-Agent": UserAgent(
                config["client"].get("userAgent", None)
            ).get_user_agent_string(),
            "Accept": "application/json",
        }

        # Track if using OAuth mode (avoids hasattr checks later)
        self._is_oauth_mode = self._authorization_mode == "PrivateKey"
        self._oauth = None  # Set below only when using PrivateKey mode

        # SSWS or Bearer header
        token_type = config["client"]["authorizationMode"]
        if token_type in ("SSWS", "Bearer"):
            self._default_headers["Authorization"] = (
                f"{token_type} {self._config['client']['token']}"
            )
        else:
            # OAuth
            self._oauth = OAuth(self, self._config)

        http_client_impl = http_client or HTTPClient
        self._http_client = http_client_impl(
            {
                "requestTimeout": self._request_timeout,
                "headers": self._default_headers,
                "proxy": self._config["client"].get("proxy"),
                "sslContext": self._config["client"].get("sslContext"),
            }
        )
        HTTPClient.raise_exception = self._config["client"].get("raiseException", False)
        self._custom_headers = {}

    def clear_empty_params(self, body: dict):
        """
        Removes all key-value pairs where value is empty, i.e. empty string, list or dict.

        Args:
            body (dict): request body to be cleared

        Returns:
            dict: body without empty values.
        """
        if isinstance(body, dict):
            return {
                k: v
                for k, v in ((k, self.clear_empty_params(v)) for k, v in body.items())
                if v or v == 0 or v is False
            }
        if isinstance(body, list):
            return [
                v
                for v in map(self.clear_empty_params, body)
                if v or v == 0 or v is False
            ]
        return body

    async def create_request(
        self,
        method: str,
        url: str,
        body: dict = None,
        headers: dict = None,
        form=None,
        oauth=False,
        keep_empty_params=False,
    ):
        """
        Creates request for request executor's HTTP client.

        Args:
            method (str): HTTP Method to be used
            url (str): URL to send request to
            body (dict, optional): Request body. Defaults to None.
            headers (dict, optional): Request headers. Defaults to None.
            form (dict, optional): Form data. Defaults to None.
            headers (dict, optional): Request headers. Defaults to None.
            form (dict or list, optional): Form data. Dict for url-encoded forms,
                list of tuples for multipart file uploads. Defaults to None.
            oauth: Should use oauth? Defaults to False.
            keep_empty_params: Should request body keep parameters with empty
                values? Defaults to False.

        Returns:
            dict, Exception: Tuple of Dictionary repr of HTTP request and
            exception raised during execution
        """
        if headers is None:
            headers = {}
        if form is None:
            form = {}

        # Base HTTP Request
        request: Dict[str, Any] = {"method": method}

        # Build request
        # Get predetermined headers and build URL
        if headers is None:
            headers = {}
        headers = {**self._custom_headers, **headers}
        headers = {**self._default_headers, **headers}
        if self._config["client"]["orgUrl"] not in url:
            url = self._config["client"]["orgUrl"] + url

        # OAuth
        if self._is_oauth_mode and not oauth:
            # check if access token exists (cached as tuple: (token, token_type))
            if self._cache.contains("OKTA_ACCESS_TOKEN"):
                cached_value = self._cache.get("OKTA_ACCESS_TOKEN")
                # Handle both old (string) and new (tuple) cache format for backward compatibility
                if isinstance(cached_value, tuple) and len(cached_value) == 2:
                    access_token, token_type = cached_value
                else:
                    # Legacy format: just the token string
                    # Deprecated in v4.0.0; support will be removed in v5.0.0.
                    warnings.warn(
                        "A legacy string-format OAuth token was found in the cache. "
                        "Support for this format is deprecated and will be removed in "
                        "v5.0.0; cache entries must be (token, token_type) tuples.",
                        DeprecationWarning,
                        stacklevel=2,
                    )
                    # If DPoP is enabled, we cannot safely assume this is a Bearer token
                    # Invalidate cache and fetch fresh token to avoid auth failures
                    if self._oauth.is_dpop_enabled():
                        logger.warning(
                            "Cached token found in legacy format (string) with DPoP enabled. "
                            "Invalidating cache to fetch fresh DPoP token."
                        )
                        self._cache.delete("OKTA_ACCESS_TOKEN")
                        # Fall through to token generation below
                        access_token = None
                        token_type = "Bearer"
                    else:
                        # Non-DPoP mode: safe to assume Bearer
                        access_token = cached_value
                        token_type = "Bearer"
            else:
                access_token = None
                token_type = "Bearer"

            # Generate token if not cached or cache was invalidated
            if access_token is None:
                # Generate using private key provided
                # Note: Token expiry and renewal logic is handled internally by
                # OAuth.get_oauth_token() - we trust the OAuth class to manage
                # token lifecycle and only request new tokens when needed
                access_token, token_type, error = await self._oauth.get_oauth_token()
                # return error if problem retrieving token
                if error:
                    return (None, error)
                # Cache token and type as atomic tuple to prevent cache inconsistency
                self._cache.add("OKTA_ACCESS_TOKEN", (access_token, token_type))

            # Add Authorization header with token type
            headers.update({"Authorization": f"{token_type} {access_token}"})

            # Add DPoP header for API requests if using DPoP token
            if token_type == "DPoP":
                dpop_generator = self._oauth.get_dpop_generator()
                if dpop_generator:
                    # Generate DPoP proof with access token hash.
                    # Nonce management is handled internally by the
                    # generator (falls back to stored nonce automatically).
                    dpop_proof = dpop_generator.generate_proof_jwt(
                        http_method=method,
                        http_url=url,
                        access_token=access_token,
                    )

                    # Add DPoP header and user agent extension
                    headers.update(
                        {
                            "DPoP": dpop_proof,
                            "x-okta-user-agent-extended": DPOP_USER_AGENT_EXTENSION,
                        }
                    )

                    logger.debug(
                        "Added DPoP proof to %s request to %s",
                        method,
                        truncate_url(url),
                    )

        # Add content type header if request body exists
        if body:
            headers.update({"Content-Type": "application/json"})
            if not keep_empty_params:
                body = self.clear_empty_params(body)

        # finish building request and return
        request["headers"] = headers
        request["url"] = url
        request["data"] = body
        request["form"] = form

        return (request, None)

    async def execute(self, request, response_type=None):
        """
        This function is the high level request execution method. Performs the
        API call and returns a formatted response object

        Args:
            request (dict): dictionary object containing request details

        Returns:
            (OktaAPIResponse, Exception): Response obj for the Okta API, Error
        """
        _, response, response_body, error = await self.fire_request(request)

        if error is not None:
            return (None, None, error)

        _, error = self._http_client.check_response_for_error(
            request["url"], response, response_body
        )

        return response, response_body, error

    async def fire_request(self, request: dict):
        """
        Send Request using HTTP Client

        Args:
            request (dict): HTTP request in dictionary format

        Returns:
            Tuple: (request_info, response, response_body, error)
                - request_info: aiohttp.RequestInfo or None
                - response: aiohttp.ClientResponse or None
                - response_body: Response body as string
                - error: Exception if raised, None otherwise
        """
        # Retrieve URL from request and generate cache key
        url = request["url"]
        url_cache_key = self._cache.create_key(url)

        # Remove cache entry if not GET call
        method = request["method"]
        if method.upper() != "GET":
            self._cache.delete(url_cache_key)

        # check if in cache
        if not self._cache.contains(url_cache_key):
            # shoot request and return
            _, res_details, resp_body, error = await self.fire_request_helper(
                request, 0, time.time()
            )
            if error is not None:
                return (None, res_details, resp_body, error)

            # add to cache if not a list and valid response
            if method.upper() == "GET" and 200 <= res_details.status <= 299:
                try:
                    json_object = json.loads(resp_body)
                    if not isinstance(json_object, list):
                        self._cache.add(url_cache_key, (res_details, resp_body))
                except Exception:
                    pass

            return (request, res_details, resp_body, error)

        # otherwise return cache response
        res_details, resp_body = self._cache.get(url_cache_key)
        return (request, res_details, resp_body, None)

    async def fire_request_helper(self, request, attempts, request_start_time):
        """
        Helper method to perform HTTP call with retries if needed

        Args:
            request (dict): HTTP request representation
            attempts (int): number of attempted HTTP calls so far
            request_start_time (float): original start time of request

        Returns:
            aiohttp.RequestInfo, aiohttp.ClientResponse, json, Exception: Tuple
            of request, response object, response json, and error if raised
        """
        # Get start request time
        current_req_start_time = time.time()
        max_retries = self._max_retries
        req_timeout = self._request_timeout

        if (
            req_timeout > 0
            and (current_req_start_time - request_start_time) > req_timeout
        ):
            # Timeout is hit for request
            return (None, None, None, Exception("Request Timeout exceeded."))

        # Execute request
        _, res_details, resp_body, error = await self._http_client.send_request(request)
        # return immediately if request failed to launch (e.g. network is down, thus res_details is None)
        if res_details is None:
            return (None, None, None, error)

        headers = res_details.headers

        # Handle DPoP nonce challenges (401 or 400 with dpop-nonce header)
        if (
            self._is_oauth_mode
            and self._oauth.is_dpop_enabled()
            and res_details.status in (400, 401)
        ):
            # Note: aiohttp.ClientResponse.headers is CIMultiDictProxy (case-insensitive per RFC 9110)
            dpop_nonce = headers.get("dpop-nonce")

            if dpop_nonce:
                logger.debug(
                    "Received DPoP nonce in %d response "
                    "- updating for future requests",
                    res_details.status,
                )
                dpop_generator = self._oauth.get_dpop_generator()
                if dpop_generator:
                    dpop_generator.set_nonce(dpop_nonce)

                # Check if this is a use_dpop_nonce error — if so, retry the request
                should_retry = False
                try:
                    body = (
                        json.loads(resp_body)
                        if isinstance(resp_body, str)
                        else resp_body
                    )
                    error_code = body.get("error", "") if isinstance(body, dict) else ""
                    if error_code:
                        if is_dpop_error(error_code):
                            logger.error(
                                "DPoP Error (%s): %s",
                                error_code,
                                get_dpop_error_message(error_code),
                            )
                        if error_code == "use_dpop_nonce" and dpop_generator:
                            should_retry = True
                except (json.JSONDecodeError, ValueError):
                    pass  # Response body is not valid JSON — skip error check

                # Retry with the new nonce for use_dpop_nonce errors (RFC 9449 Section 8).
                # Allow up to MAX_DPOP_NONCE_RETRIES attempts (consistent with token endpoint).
                if should_retry and attempts < MAX_DPOP_NONCE_RETRIES:
                    logger.debug("Retrying API request with server-provided DPoP nonce")
                    # Read token from OAuth object directly (avoids cache race condition)
                    access_token, token_type = self._oauth.get_current_token()

                    if access_token and token_type == "DPoP":
                        dpop_proof = dpop_generator.generate_proof_jwt(
                            http_method=request["method"],
                            http_url=request["url"],
                            access_token=access_token,
                            nonce=dpop_nonce,
                        )
                        request["headers"]["DPoP"] = dpop_proof
                        # Retry the request (count as 1 attempt to prevent infinite loops)
                        return await self.fire_request_helper(
                            request, attempts + 1, request_start_time
                        )

        if attempts < max_retries and self.is_retryable_status(res_details.status):
            date_time = headers.get("Date", "")
            if date_time:
                date_time = convert_date_time_to_seconds(date_time)

            # Get X-Rate-Limit-Reset header
            # Note: aiohttp.ClientResponse.headers is CIMultiDictProxy (case-insensitive per RFC 9110)
            # so we don't need to check both uppercase and lowercase variants
            retry_limit_reset_headers = list(
                map(float, headers.getall("X-Rate-Limit-Reset", []))
            )
            retry_limit_reset = (
                min(retry_limit_reset_headers)
                if len(retry_limit_reset_headers) > 0
                else None
            )

            # Get X-Rate-Limit-Limit Header
            retry_limit_limit_headers = list(
                map(float, headers.getall("X-Rate-Limit-Limit", []))
            )
            retry_limit_limit = (
                min(retry_limit_limit_headers)
                if len(retry_limit_limit_headers) > 0
                else None
            )

            # Get X-Rate-Limit-Remaining Header
            retry_limit_remaining_headers = list(
                map(float, headers.getall("X-Rate-Limit-Remaining", []))
            )
            retry_limit_remaining = (
                min(retry_limit_remaining_headers)
                if len(retry_limit_remaining_headers) > 0
                else None
            )

            # both X-Rate-Limit-Limit and X-Rate-Limit-Remaining being 0 indicates concurrent rate limit error
            if retry_limit_limit is not None and retry_limit_remaining is not None:
                if retry_limit_limit == 0 and retry_limit_remaining == 0:
                    logger.warning("Concurrent limit rate exceeded")

            if not date_time or not retry_limit_reset:
                return (
                    None,
                    res_details,
                    resp_body,
                    Exception(ERROR_MESSAGE_429_MISSING_DATE_X_RESET),
                )

            check_429 = self.is_too_many_requests(res_details.status, resp_body)
            if check_429:
                # backoff
                backoff_seconds = self.calculate_backoff(retry_limit_reset, date_time)
                logger.info(
                    "Hit rate limit. Retry request in %s seconds.",
                    backoff_seconds,
                )
                logger.debug("Value of retry_limit_reset: %s", retry_limit_reset)
                logger.debug("Value of date_time: %s", date_time)
                await self.pause_for_backoff(backoff_seconds)
                if (
                    current_req_start_time + backoff_seconds
                ) - request_start_time > req_timeout and req_timeout > 0:
                    return (
                        None,
                        res_details,
                        resp_body,
                        Exception("Request Timeout exceeded."),
                    )

            # Setup retry request
            attempts += 1
            request["headers"].update(
                {
                    RequestExecutor.RETRY_FOR_HEADER: headers.get(
                        "X-Okta-Request-Id", ""
                    ),
                    RequestExecutor.RETRY_COUNT_HEADER: str(attempts),
                }
            )

            _, res_details, resp_body, error = await self.fire_request_helper(
                request, attempts, request_start_time
            )
            if error:
                return (None, res_details, resp_body, error)

        return (request, res_details, resp_body, error)

    def is_retryable_status(self, status):
        """
        Checks if HTTP status is retryable.

        Retryable statuses: 429, 503, 504
        """
        return status is not None and status in (
            HTTPStatus.TOO_MANY_REQUESTS,
            HTTPStatus.SERVICE_UNAVAILABLE,
            HTTPStatus.GATEWAY_TIMEOUT,
        )

    def is_too_many_requests(self, status, response):
        """
        Determines if HTTP request has been made too many times

        Args:
            status (int): HTTP response status code
            response (json): Response Body

        Returns:
            bool: Returns True if this request has been called too many times
        """
        return (
            response is not None
            and status is not None
            and status == HTTPStatus.TOO_MANY_REQUESTS
        )

    def calculate_backoff(self, retry_limit_reset, date_time):
        return retry_limit_reset - date_time + 1

    async def pause_for_backoff(self, backoff_time):
        await asyncio.sleep(float(backoff_time))

    def set_custom_headers(self, headers):
        self._custom_headers.update(headers)

    def clear_authorization_header(self):
        """Remove the Authorization header from default headers."""
        self._default_headers.pop("Authorization", None)

    def clear_cached_token(self):
        """Remove the cached OAuth access token from the cache."""
        self._cache.delete("OKTA_ACCESS_TOKEN")

    def set_session(self, session):
        self._http_client.set_session(session)

    def clear_custom_headers(self):
        self._custom_headers = {}

    def get_custom_headers(self):
        return self._custom_headers

    def get_default_headers(self):
        return self._default_headers
