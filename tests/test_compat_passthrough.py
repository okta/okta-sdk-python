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
Fields the schema doesn't define are kept and sent back, instead of being silently dropped.

Before v4.0.0 a dict request body (``create_user(body={...})``), a nested dict passed to a model constructor and
a model constructor's unknown keyword arguments all lost every field the schema didn't define. That included
custom user profile attributes. Only ``from_dict()`` on the few models with ``additional_properties`` kept them.
``model_generic.mustache`` now sets ``extra="allow"`` and ``from_dict()`` passes unknown keys through, so these
fields survive every way of building a model and are emitted by ``to_dict()``.
"""

from typing import Any, Dict

import pytest
from pydantic import ValidationError

from okta.api.user_api import UserApi
from okta.client import Client
from okta.models.create_user_request import CreateUserRequest
from okta.models.group import Group
from okta.models.user import User
from okta.models.user_profile import UserProfile
from okta.models.user_type import UserType
from tests.mocks import CLIENT_CONFIG

PROFILE: Dict[str, Any] = {
    "login": "jane.doe@test.okta.com",
    "email": "jane.doe@test.okta.com",
    "firstName": "Jane",
    "lastName": "Doe",
    "customAttr": "custom-value",
}


class _Captured(Exception):
    """Raised by the patched serializer so no request is built or sent."""


@pytest.fixture
def captured_create_user_body(monkeypatch):
    """Patch the create_user serializer to capture the body it receives, then stop the call."""
    captured = {}

    def fake_serialize(self, body, *args, **kwargs):
        captured["body"] = body.to_dict()
        raise _Captured()

    monkeypatch.setattr(UserApi, "_create_user_serialize", fake_serialize)
    return captured


class TestRequestBodies:
    @pytest.mark.asyncio
    async def test_dict_body_keeps_custom_profile_attribute_and_unknown_key(self, captured_create_user_body):
        client = Client(CLIENT_CONFIG)
        with pytest.raises(_Captured):
            # a dict body is the point of this test
            await client.create_user(body={"profile": dict(PROFILE), "newTopLevelField": "x"})  # type: ignore[arg-type]
        body = captured_create_user_body["body"]
        assert body["profile"]["customAttr"] == "custom-value"
        assert body["profile"]["firstName"] == "Jane"
        assert body["newTopLevelField"] == "x"

    def test_nested_dict_in_constructor_keeps_custom_attribute(self):
        req = CreateUserRequest(profile=dict(PROFILE))  # type: ignore[arg-type]
        assert req.to_dict()["profile"]["customAttr"] == "custom-value"

    def test_constructor_keyword_arguments_keep_unknown_fields(self):
        profile = UserProfile(**PROFILE)
        assert profile.to_dict()["customAttr"] == "custom-value"
        assert getattr(profile, "customAttr") == "custom-value"

    def test_assigning_an_unknown_attribute_is_sent(self):
        profile = UserProfile(**PROFILE)
        setattr(profile, "anotherAttr", 42)
        assert profile.to_dict()["anotherAttr"] == 42


class TestResponses:
    def test_unknown_top_level_field_round_trips(self):
        group = Group.from_dict({"id": "00g1", "type": "OKTA_GROUP", "brandNewField": {"a": 1}})
        assert group is not None
        assert getattr(group, "brandNewField") == {"a": 1}
        assert group.to_dict()["brandNewField"] == {"a": 1}

    def test_get_modify_update_flow_keeps_custom_profile_attribute(self):
        user = User.from_dict({"id": "00u1", "status": "ACTIVE", "profile": dict(PROFILE)})
        assert user is not None and user.profile is not None
        user.profile.first_name = "Janet"
        out = user.to_dict()["profile"]
        assert out["customAttr"] == "custom-value"
        assert out["firstName"] == "Janet"

    def test_python_field_name_key_is_not_mapped_onto_the_field(self):
        # "last_updated" is the Python name of "lastUpdated". A response key with that spelling is not the
        # field, so from_dict must neither validate it as the field nor fail on it.
        group = Group.from_dict({"id": "00g1", "last_updated": "not-a-date"})
        assert group is not None
        assert group.last_updated is None


class TestValidationStillApplies:
    def test_wrong_type_on_known_field_is_rejected_in_constructor(self):
        with pytest.raises(ValidationError):
            User(id=123)  # type: ignore[arg-type]

    def test_wrong_type_on_known_field_is_rejected_on_assignment(self):
        user = User(id="00u1")
        with pytest.raises(ValidationError):
            user.id = 123  # type: ignore[assignment]

    def test_missing_required_field_is_still_rejected(self):
        with pytest.raises(ValidationError):
            CreateUserRequest.model_validate({"credentials": {}})


class TestAdditionalPropertiesModelsUnchanged:
    """The 12 models with an ``additional_properties`` field (such as ``UserProfile``) keep their behaviour."""

    def test_from_dict_still_fills_additional_properties(self):
        profile = UserProfile.from_dict(dict(PROFILE))
        assert profile is not None
        assert profile.additional_properties == {"customAttr": "custom-value"}
        assert profile.to_dict()["customAttr"] == "custom-value"


class TestCustomAttributesOnFetchedModels:
    """On models with ``additional_properties`` (such as ``UserProfile``), custom attributes the API returns are in
    ``additional_properties``. Setting or reading them as attributes must use that same place."""

    @staticmethod
    def _fetched() -> UserProfile:
        profile = UserProfile.from_dict(dict(PROFILE))
        assert profile is not None
        return profile

    def test_assigning_a_custom_attribute_on_a_fetched_profile_is_sent(self):
        profile = self._fetched()
        setattr(profile, "customAttr", "changed")
        assert profile.to_dict()["customAttr"] == "changed"
        assert profile.additional_properties["customAttr"] == "changed"

    def test_reading_a_custom_attribute_on_a_fetched_profile(self):
        assert getattr(self._fetched(), "customAttr") == "custom-value"

    def test_assigning_a_new_custom_attribute_on_a_fetched_profile_is_sent(self):
        profile = self._fetched()
        setattr(profile, "anotherAttr", 7)
        assert profile.to_dict()["anotherAttr"] == 7
        assert getattr(profile, "anotherAttr") == 7

    def test_assigning_after_a_constructor_keyword_argument_is_sent(self):
        profile = UserProfile(**PROFILE)
        setattr(profile, "customAttr", "changed")
        assert profile.to_dict()["customAttr"] == "changed"
        assert getattr(profile, "customAttr") == "changed"

    def test_get_modify_update_flow_sends_the_changed_custom_attribute(self):
        user = User.from_dict({"id": "00u1", "status": "ACTIVE", "profile": dict(PROFILE)})
        assert user is not None and user.profile is not None
        setattr(user.profile, "customAttr", "changed")
        out = CreateUserRequest.from_dict(user.to_dict())
        assert out is not None
        assert out.to_dict()["profile"]["customAttr"] == "changed"

    def test_defined_fields_are_still_validated(self):
        profile = self._fetched()
        profile.first_name = "Janet"
        assert profile.to_dict()["firstName"] == "Janet"
        with pytest.raises(ValidationError):
            profile.first_name = 123  # type: ignore[assignment]

    def test_unknown_attribute_that_is_not_set_still_raises(self):
        with pytest.raises(AttributeError):
            getattr(self._fetched(), "notThere")


class TestAdditionalPropertiesArgumentOnOtherModels:
    """``additional_properties=`` on a model without that field (here ``UserType``) is sent at the top level, not
    nested. (The group profile models used to be the example; v4.0.0 gives them ``additional_properties`` back.)"""

    def test_additional_properties_argument_is_flattened(self):
        user_type = UserType(
            name="contractor",
            display_name="Contractor",
            additional_properties={"customTypeAttribute": "v"},  # type: ignore[call-arg]
        )
        out = user_type.to_dict()
        assert out["customTypeAttribute"] == "v"
        assert "additional_properties" not in out

    def test_defined_field_wins_over_additional_properties_entry(self):
        user_type = UserType(
            name="contractor",
            display_name="Contractor",
            additional_properties={"name": "ignored"},  # type: ignore[call-arg]
        )
        assert user_type.to_dict()["name"] == "contractor"
