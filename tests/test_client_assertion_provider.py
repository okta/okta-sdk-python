# The Okta software accompanied by this notice is provided pursuant to the following terms:
# Copyright © 2025-Present, Okta, Inc.
# Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the
# License.
# You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0.
# Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS
# IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and limitations under the License.
# coding: utf-8

"""Tests for the ``clientAssertionProvider`` client option."""

import json
import threading
import unittest
from unittest.mock import AsyncMock, MagicMock, patch

import jwt

from okta.cache.no_op_cache import NoOpCache
from okta.client import Client as OktaClient
from okta.config.config_validator import ConfigValidator
from okta.oauth import OAuth
from okta.request_executor import RequestExecutor
from tests.mocks import SAMPLE_RSA

ORG_URL = "https://test.okta.com"
TOKEN_URL = f"{ORG_URL}/oauth2/v1/token"


class _AssertionSource:
    """Stands in for a vault client: stateful, holds an unpicklable lock."""

    def __init__(self):
        self._lock = threading.Lock()
        self.calls = 0

    def sign(self):
        with self._lock:
            self.calls += 1
            return f"vault-assertion-{self.calls}"

    async def sign_async(self):
        return self.sign()


def _client_config(**overrides):
    client = {
        "orgUrl": ORG_URL,
        "authorizationMode": "PrivateKey",
        "clientId": "0oatest123",
        "scopes": ["okta.users.read"],
        "oauthTokenRenewalOffset": 5,
        "requestTimeout": 0,
        "rateLimit": {"maxRetries": 2},
        "userAgent": "",
    }
    client.update(overrides)
    return {"client": client}


def _response(status, body, headers=None):
    res = MagicMock()
    res.status = status
    res.content_type = "application/json"
    res.headers = headers or {}
    return (None, res, json.dumps(body), None)


NONCE_CHALLENGE = (400, {"error": "use_dpop_nonce"}, {"dpop-nonce": "server-nonce"})
DPOP_TOKEN = (200, {"access_token": "dpop-tok", "token_type": "DPoP", "expires_in": 3600}, {})
BEARER_TOKEN = (
    200, {"access_token": "bearer-tok", "token_type": "Bearer", "expires_in": 3600}, {}
)


def _token_endpoint(*responses):
    """Fake fire_request: replays responses and snapshots each token request."""
    sent = []
    queue = list(responses)

    async def fire_request(request):
        sent.append(
            {**request, "form": dict(request["form"]), "headers": dict(request["headers"])}
        )
        return _response(*queue.pop(0))

    return fire_request, sent


class TestClientAssertionProviderValidation(unittest.TestCase):

    def test_provider_without_private_key_is_valid(self):
        ConfigValidator(_client_config(clientAssertionProvider=lambda: "jwt"))

    def test_both_provider_and_private_key_is_an_error(self):
        config = _client_config(clientAssertionProvider=lambda: "jwt", privateKey=SAMPLE_RSA)
        with self.assertRaises(ValueError) as ctx:
            ConfigValidator(config)
        self.assertIn("not both", str(ctx.exception))

    def test_non_callable_provider_is_an_error(self):
        with self.assertRaises(ValueError) as ctx:
            ConfigValidator(_client_config(clientAssertionProvider="not-a-function"))
        self.assertIn("clientAssertionProvider must be a callable", str(ctx.exception))

    def test_neither_provider_nor_private_key_is_an_error(self):
        with self.assertRaises(ValueError) as ctx:
            ConfigValidator(_client_config())
        self.assertIn("clientAssertionProvider", str(ctx.exception))

    def test_client_keeps_provider_by_reference(self):
        source = _AssertionSource()
        client = OktaClient(_client_config(clientAssertionProvider=source.sign)["client"])

        provider = client.get_config()["client"]["clientAssertionProvider"]
        self.assertIs(provider.__self__, source)
        self.assertIsNone(client._private_key)


class TestOAuthClientAssertionProvider(unittest.IsolatedAsyncioTestCase):

    def _oauth(self, fire_request, dpop_enabled=False, **overrides):
        request_executor = MagicMock()
        request_executor.create_request = AsyncMock(
            side_effect=lambda method, url, **kw: ({"method": method, "url": url, **kw}, None)
        )
        request_executor.fire_request = fire_request
        return OAuth(request_executor, _client_config(dpopEnabled=dpop_enabled, **overrides))

    async def test_sync_provider_supplies_the_token_request_assertion(self):
        source = _AssertionSource()
        fire_request, sent = _token_endpoint(BEARER_TOKEN)
        oauth = self._oauth(fire_request, clientAssertionProvider=source.sign)

        with patch("okta.oauth.JWT.create_token") as create_token:
            token, token_type, err = await oauth.get_oauth_token()

        self.assertIsNone(err)
        self.assertEqual((token, token_type), ("bearer-tok", "Bearer"))
        self.assertEqual(sent[0]["form"]["client_assertion"], "vault-assertion-1")
        create_token.assert_not_called()

    async def test_async_provider_is_awaited(self):
        source = _AssertionSource()
        fire_request, sent = _token_endpoint(BEARER_TOKEN)
        oauth = self._oauth(fire_request, clientAssertionProvider=source.sign_async)

        _, _, err = await oauth.get_oauth_token()

        self.assertIsNone(err)
        self.assertEqual(sent[0]["form"]["client_assertion"], "vault-assertion-1")

    async def test_dpop_nonce_retry_requests_a_fresh_assertion(self):
        source = _AssertionSource()
        fire_request, sent = _token_endpoint(NONCE_CHALLENGE, DPOP_TOKEN)
        oauth = self._oauth(fire_request, dpop_enabled=True, clientAssertionProvider=source.sign)

        token, token_type, err = await oauth.get_oauth_token()

        self.assertIsNone(err)
        self.assertEqual((token, token_type), ("dpop-tok", "DPoP"))
        self.assertEqual(
            [r["form"]["client_assertion"] for r in sent],
            ["vault-assertion-1", "vault-assertion-2"],
        )
        retry_proof = jwt.decode(sent[1]["headers"]["DPoP"], options={"verify_signature": False})
        self.assertEqual(retry_proof["nonce"], "server-nonce")

    async def test_provider_returning_a_non_string_raises(self):
        fire_request, sent = _token_endpoint(BEARER_TOKEN)
        oauth = self._oauth(fire_request, clientAssertionProvider=lambda: None)

        with self.assertRaises(ValueError):
            await oauth.get_oauth_token()
        self.assertEqual(sent, [])

    async def test_without_provider_the_private_key_signs_every_assertion(self):
        fire_request, sent = _token_endpoint(NONCE_CHALLENGE, DPOP_TOKEN)
        oauth = self._oauth(fire_request, dpop_enabled=True, privateKey=SAMPLE_RSA)

        with patch(
            "okta.oauth.JWT.create_token", side_effect=["local-jwt-1", "local-jwt-2"]
        ) as create_token:
            _, _, err = await oauth.get_oauth_token()

        self.assertIsNone(err)
        self.assertEqual(
            [r["form"]["client_assertion"] for r in sent], ["local-jwt-1", "local-jwt-2"]
        )
        create_token.assert_called_with(ORG_URL, "0oatest123", SAMPLE_RSA, None)


class TestRequestExecutorClientAssertionProvider(unittest.IsolatedAsyncioTestCase):

    async def test_api_requests_carry_dpop_proofs(self):
        source = _AssertionSource()
        config = _client_config(dpopEnabled=True, clientAssertionProvider=source.sign)
        request_executor = RequestExecutor(config, NoOpCache())
        fire_request, sent = _token_endpoint(NONCE_CHALLENGE, DPOP_TOKEN)
        request_executor.fire_request = fire_request

        request, err = await request_executor.create_request("GET", "/api/v1/users")

        self.assertIsNone(err)
        self.assertEqual([r["url"] for r in sent], [TOKEN_URL, TOKEN_URL])
        self.assertEqual(source.calls, 2)
        self.assertEqual(request["headers"]["Authorization"], "DPoP dpop-tok")
        proof = jwt.decode(request["headers"]["DPoP"], options={"verify_signature": False})
        self.assertEqual(proof["htm"], "GET")
        self.assertEqual(proof["htu"], f"{ORG_URL}/api/v1/users")
        self.assertIn("ath", proof)
