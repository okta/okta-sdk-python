# The Okta software accompanied by this notice is provided pursuant to the following terms:
# Copyright © 2025-Present, Okta, Inc.
# Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the
# License.
# You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0.
# Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and limitations under the License.
# coding: utf-8

"""
API responses that don't match the SDK models are returned, not rejected (okta/schema_compat.py).

Each test calls a real API method with only the HTTP transport (``_request_executor.execute``) replaced, so the
generated method, ``ApiClient.response_deserialize`` and the generated models all run. The payloads are synthetic,
modelled on mismatches seen against live orgs (an OIN password-based app, an access-policy rule with
``factorMode: 2FA_If_Possible``) and on other kinds of drift: unknown discriminator values, missing required
fields, nested values with an unexpected shape and oneOf/anyOf values that match no variant.
"""

import json
import warnings
from typing import Any, Dict, List, cast

import pytest
from pydantic import ValidationError

from okta.client import Client
from okta.models.application import Application
from okta.models.bookmark_application import BookmarkApplication
from okta.models.browser_plugin_application import BrowserPluginApplication
from okta.models.group import Group
from okta.models.group_profile import GroupProfile
from okta.models.list_jwk200_response_inner import ListJwk200ResponseInner
from okta.models.okta_sign_on_policy import OktaSignOnPolicy
from okta.models.policy import Policy
from okta.models.policy_type import PolicyType
from okta.schema_compat import SchemaDriftWarning, lenient_response_parsing
from tests.mocks import CLIENT_CONFIG

BOOKMARK_APP: Dict[str, Any] = {
    "id": "0oa1",
    "label": "Bookmark",
    "name": "bookmark",
    "signOnMode": "BOOKMARK",
    "status": "ACTIVE",
    "settings": {"app": {"url": "https://example.com"}},
}
# an OIN password-based (SWA) app: its "name" and app settings aren't in the published spec
OIN_SWA_APP: Dict[str, Any] = {
    "id": "0oa2",
    "label": "Atlassian",
    "name": "atlassian",
    "signOnMode": "BROWSER_PLUGIN",
    "status": "ACTIVE",
    "settings": {"app": {"jiraUrl": "https://example.atlassian.net"}},
}


def _access_rule(rule_id: str, factor_mode: str) -> Dict[str, Any]:
    return {
        "id": rule_id,
        "name": rule_id,
        "type": "ACCESS_POLICY",
        "actions": {
            "appSignOn": {
                "access": "ALLOW",
                "verificationMethod": {"type": "ASSURANCE", "factorMode": factor_mode, "reauthenticateIn": "PT2H"},
            }
        },
    }


class _FakeHTTPResponse:
    def __init__(self, status: int, body: str) -> None:
        self.status = status
        self.reason = "OK"
        self.headers = {"content-type": "application/json"}
        self.data = body


def _client(payload: Any, config: Dict[str, Any] = CLIENT_CONFIG) -> Client:
    """A client whose transport returns ``payload`` as the JSON body of a 200 response."""
    client = Client(config)
    body = json.dumps(payload)

    async def execute(request, response_type=None):
        return _FakeHTTPResponse(200, body), body, None

    client._request_executor.execute = execute
    return client


def _drift_warnings(record: Any) -> List[str]:
    return [str(w.message) for w in record if issubclass(w.category, SchemaDriftWarning)]


class TestLenientResponses:
    @pytest.mark.asyncio
    async def test_list_applications_returns_every_app_when_one_does_not_match(self):
        client = _client([BOOKMARK_APP, OIN_SWA_APP])
        with pytest.warns(SchemaDriftWarning) as record:
            apps, _, err = await client.list_applications()
        assert err is None
        messages = _drift_warnings(record)
        assert len(messages) == 1
        assert messages[0].startswith("list_applications:")
        assert "BrowserPluginApplication.name = 'atlassian'" in messages[0]

        assert isinstance(apps[0], BookmarkApplication)
        assert apps[0].label == "Bookmark"
        swa = apps[1]
        assert isinstance(swa, BrowserPluginApplication)
        assert swa.label == "Atlassian"
        assert swa.name is None
        assert swa.model_extra is not None and swa.model_extra["name"] == "atlassian"
        # the raw values are sent back unchanged
        out = swa.to_dict()
        assert out["name"] == "atlassian"
        assert out["settings"]["app"]["jiraUrl"] == "https://example.atlassian.net"

    @pytest.mark.asyncio
    async def test_policy_rule_with_unexpected_factor_mode_does_not_affect_other_rules(self):
        client = _client([_access_rule("rul1", "2FA"), _access_rule("rul2", "2FA_If_Possible")])
        with pytest.warns(SchemaDriftWarning) as record:
            rules, _, err = await client.list_policy_rules("00p1")
        assert err is None
        messages = _drift_warnings(record)
        assert len(messages) == 1
        assert "factorMode" in messages[0] and "'2FA_If_Possible'" in messages[0]
        assert [rule.id for rule in rules] == ["rul1", "rul2"]
        method = rules[1].to_dict()["actions"]["appSignOn"]["verificationMethod"]
        assert method["factorMode"] == "2FA_If_Possible"
        assert rules[0].to_dict()["actions"]["appSignOn"]["verificationMethod"]["factorMode"] == "2FA"

    @pytest.mark.asyncio
    async def test_unknown_policy_types_are_reported_once_per_call(self):
        unknown = [{"id": f"00p{i}", "name": f"p{i}", "type": "FUTURE_POLICY"} for i in range(3)]
        valid = {"id": "00p9", "name": "default", "type": "OKTA_SIGN_ON"}
        client = _client(unknown + [valid])
        with pytest.warns(SchemaDriftWarning) as record:
            policies, _, err = await client.list_policies(type=PolicyType.OKTA_SIGN_ON)
        assert err is None
        messages = _drift_warnings(record)
        assert len(messages) == 1
        assert 'unknown "type" value' in messages[0] and "(x3)" in messages[0]
        assert [type(p) for p in policies] == [Policy, Policy, Policy, OktaSignOnPolicy]
        assert policies[0].id == "00p0"
        assert policies[0].to_dict()["type"] == "FUTURE_POLICY"

    @pytest.mark.asyncio
    async def test_missing_required_field_is_none(self):
        app = {key: value for key, value in BOOKMARK_APP.items() if key != "label"}
        client = _client(app)
        with pytest.warns(SchemaDriftWarning) as record:
            result, _, err = await client.get_application("0oa1")
        assert err is None
        assert "BookmarkApplication.label: required field missing" in _drift_warnings(record)[0]
        assert isinstance(result, BookmarkApplication)
        assert result.label is None
        # the missing field is not sent back as null
        assert "label" not in result.to_dict()

    @pytest.mark.asyncio
    async def test_nested_value_with_unexpected_shape_only_affects_that_item(self):
        groups_payload = [
            {"id": "00g1", "type": "OKTA_GROUP", "profile": {"name": "Engineering"}},
            {"id": "00g2", "type": "OKTA_GROUP", "profile": "not-an-object"},
        ]
        client = _client(groups_payload)
        with pytest.warns(SchemaDriftWarning) as record:
            groups, _, err = cast(Any, await client.list_groups())
        assert err is None
        assert "GroupProfile: no single variant matched" in _drift_warnings(record)[0]
        assert groups[0].profile.to_dict() == {"name": "Engineering"}
        assert groups[1].id == "00g2"
        assert groups[1].to_dict()["profile"] == "not-an-object"

    @pytest.mark.asyncio
    async def test_one_of_value_matching_no_variant_keeps_raw_json(self):
        key = {"id": "pks1", "kid": "k1", "kty": "OCT", "status": "ACTIVE"}
        client = _client([key])
        with pytest.warns(SchemaDriftWarning) as record:
            keys, _, err = await client.list_jwk("0oa1")
        assert err is None
        assert "ListJwk200ResponseInner: no single variant matched" in _drift_warnings(record)[0]
        assert isinstance(keys[0], ListJwk200ResponseInner)
        assert keys[0].actual_instance == key
        assert keys[0].to_dict() == key

    @pytest.mark.asyncio
    async def test_warning_does_not_include_customer_values(self):
        # only enum-style values (codes) are shown; other values are described by their type
        group = {"id": "00g1", "type": "OKTA_GROUP", "lastUpdated": "jane.doe@test.okta.com", "profile": {"name": "E"}}
        client = _client([group])
        with pytest.warns(SchemaDriftWarning) as record:
            groups, _, err = cast(Any, await client.list_groups())
        message = _drift_warnings(record)[0]
        assert "jane.doe" not in message
        assert 'Group.last_updated (JSON "lastUpdated") = <str>' in message
        assert groups[0].to_dict()["lastUpdated"] == "jane.doe@test.okta.com"

    @pytest.mark.asyncio
    async def test_matching_response_emits_no_warning_and_is_unchanged(self):
        payload = [{"id": "00g1", "type": "OKTA_GROUP", "profile": {"name": "Engineering"}}]
        client = _client(payload)
        with warnings.catch_warnings(record=True) as record:
            warnings.simplefilter("always")
            groups, _, err = cast(Any, await client.list_groups())
        assert err is None
        assert _drift_warnings(record) == []
        expected = Group.from_dict(payload[0])
        assert expected is not None
        assert groups[0].to_dict() == expected.to_dict()


class TestStrictMode:
    @pytest.mark.asyncio
    async def test_strict_deserialization_config_raises(self):
        client = _client([BOOKMARK_APP, OIN_SWA_APP], {**CLIENT_CONFIG, "strictDeserialization": True})
        with pytest.raises(ValidationError):
            await client.list_applications()

    @pytest.mark.asyncio
    async def test_strict_deserialization_env_var_raises(self, monkeypatch):
        monkeypatch.setenv("OKTA_CLIENT_STRICTDESERIALIZATION", "true")
        client = _client([_access_rule("rul2", "2FA_If_Possible")])
        with pytest.raises(ValidationError):
            await client.list_policy_rules("00p1")

    def test_invalid_strict_deserialization_value_is_rejected(self):
        with pytest.raises(ValueError, match="strictDeserialization must be true or false"):
            Client({**CLIENT_CONFIG, "strictDeserialization": "sometimes"})

    def test_direct_from_dict_stays_strict(self):
        with pytest.raises(ValidationError):
            Application.from_dict(OIN_SWA_APP)
        with pytest.raises(ValueError, match="failed to lookup discriminator value"):
            Policy.from_dict({"id": "00p1", "type": "FUTURE_POLICY", "name": "p"})
        with pytest.raises(ValueError, match="No match found"):
            GroupProfile.from_json(json.dumps("not-an-object"))
        with pytest.raises(ValueError, match="No match found"):
            ListJwk200ResponseInner.from_dict({"kid": "k1", "kty": "OCT"})

    def test_lenient_context_is_scoped(self):
        with pytest.warns(SchemaDriftWarning):
            with lenient_response_parsing("op"):
                Policy.from_dict({"id": "00p1", "type": "FUTURE_POLICY", "name": "p"})
        # after the block, parsing is strict again
        with pytest.raises(ValueError):
            Policy.from_dict({"id": "00p1", "type": "FUTURE_POLICY", "name": "p"})
