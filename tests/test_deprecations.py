# The Okta software accompanied by this notice is provided pursuant to the following terms:
# Copyright © 2025-Present, Okta, Inc.
# Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the
# License.
# You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0.
# Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS
# IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and limitations under the License.
# coding: utf-8

"""
Tests for APIs deprecated in v4.0.0 and scheduled for removal in v5.0.0.

Covered:
  - OAuth.get_access_token()             -> use OAuth.get_oauth_token()
  - okta.api_response.OktaAPIResponse    -> use okta.api_response.ApiResponse
  - legacy string-format cached OAuth token in RequestExecutor
"""

import json
import warnings
from unittest.mock import AsyncMock, MagicMock

import pytest

from okta.api_response import ApiResponse, OktaAPIResponse
from okta.cache.okta_cache import OktaCache
from okta.oauth import OAuth
from okta.request_executor import RequestExecutor
from tests.mocks import SAMPLE_RSA

ORG_URL = "https://test.okta.com"


def _oauth_config(dpop_enabled=False):
    return {
        "client": {
            "orgUrl": ORG_URL,
            "authorizationMode": "PrivateKey",
            "clientId": "test-client-id",
            "scopes": ["okta.users.read"],
            "privateKey": SAMPLE_RSA,
            "dpopEnabled": dpop_enabled,
            "connectionTimeout": 30,
            "requestTimeout": 0,
            "rateLimit": {"maxRetries": 2},
            "userAgent": "",
            "cache": {"enabled": False},
            "proxy": None,
        }
    }


def _token_request_executor(token="tok", token_type="Bearer"):
    mock_re = MagicMock()
    mock_re.create_request = AsyncMock(return_value=({"method": "POST"}, None))
    res_details = MagicMock()
    res_details.status = 200
    res_details.content_type = "application/json"
    res_details.headers = {}
    mock_re.fire_request = AsyncMock(return_value=(
        None, res_details,
        json.dumps({"access_token": token, "token_type": token_type, "expires_in": 3600}),
        None,
    ))
    return mock_re


@pytest.mark.asyncio
async def test_get_access_token_emits_deprecation_warning():
    oauth = OAuth(_token_request_executor("compat-tok"), _oauth_config())
    with pytest.warns(DeprecationWarning, match=r"get_access_token\(\) is deprecated.*v5\.0\.0"):
        token, err = await oauth.get_access_token()
    assert token == "compat-tok"
    assert err is None


@pytest.mark.asyncio
async def test_get_oauth_token_does_not_warn():
    oauth = OAuth(_token_request_executor("new-tok"), _oauth_config())
    with warnings.catch_warnings():
        warnings.simplefilter("error", DeprecationWarning)
        token, token_type, err = await oauth.get_oauth_token()
    assert (token, token_type, err) == ("new-tok", "Bearer", None)


def _res_details():
    res = MagicMock()
    res.url = f"{ORG_URL}/api/v1/users"
    res.headers = {}
    res.status = 200
    res.content_type = "application/json"
    res.links = {}
    return res


def test_okta_api_response_emits_deprecation_warning():
    with pytest.warns(DeprecationWarning, match=r"OktaAPIResponse is deprecated.*v5\.0\.0"):
        resp = OktaAPIResponse(MagicMock(), {"headers": {}}, _res_details(), response_body="{}")
    assert resp.get_status() == 200


def test_api_response_does_not_warn():
    with warnings.catch_warnings():
        warnings.simplefilter("error", DeprecationWarning)
        resp = ApiResponse(status_code=200, headers={}, data=None, raw_data=b"")
    assert resp.status_code == 200


@pytest.mark.asyncio
async def test_legacy_string_cached_token_emits_deprecation_warning():
    cache = OktaCache(300, 300)
    cache.add("OKTA_ACCESS_TOKEN", "legacy-bearer-token")
    re = RequestExecutor(_oauth_config(), cache)
    assert re._oauth is not None
    re._oauth.is_dpop_enabled = MagicMock(return_value=False)  # type: ignore[method-assign]

    with pytest.warns(DeprecationWarning, match=r"legacy string-format OAuth token.*v5\.0\.0"):
        request, err = await re.create_request("GET", "/api/v1/users")
    assert err is None
    assert request["headers"]["Authorization"] == "Bearer legacy-bearer-token"


@pytest.mark.asyncio
async def test_tuple_cached_token_does_not_warn():
    cache = OktaCache(300, 300)
    cache.add("OKTA_ACCESS_TOKEN", ("tuple-token", "Bearer"))
    re = RequestExecutor(_oauth_config(), cache)
    assert re._oauth is not None
    re._oauth.is_dpop_enabled = MagicMock(return_value=False)  # type: ignore[method-assign]

    with warnings.catch_warnings():
        warnings.simplefilter("error", DeprecationWarning)
        request, err = await re.create_request("GET", "/api/v1/users")
    assert err is None
    assert request["headers"]["Authorization"] == "Bearer tuple-token"
