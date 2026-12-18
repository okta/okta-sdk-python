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
3.x names of fields and enum values that v4.0.0 renamed or removed keep working, with a DeprecationWarning.

The models are tagged in ``openapi/api.yaml`` (``x-okta-renamed-properties``, ``x-okta-removed-properties``,
``x-okta-enum-aliases``, added by ``openapi/scripts/patch_spec.py``); the helpers are in ``okta/schema_compat.py``.
The aliases are deprecated and planned for removal in v5.0.0. The two group profile schemas also get
``additionalProperties: true`` back, as in 3.x, so custom group attributes work like custom user attributes.
"""

import warnings
from typing import Any

import pytest

from okta.models.behavior_rule_type import BehaviorRuleType
from okta.models.device_posture_check import DevicePostureCheck
from okta.models.entitlement_types_inner_attributes import EntitlementTypesInnerAttributes
from okta.models.group import Group
from okta.models.okta_active_directory_group_profile import OktaActiveDirectoryGroupProfile
from okta.models.okta_user_group_profile import OktaUserGroupProfile
from okta.models.platform_condition_evaluator_platform_operating_system import (
    PlatformConditionEvaluatorPlatformOperatingSystem,
)
from okta.models.policy_platform_operating_system_type import PolicyPlatformOperatingSystemType
from okta.models.saml import Saml
from okta.models.workflow_action_provider import WorkflowActionProvider
from okta.models.workflow_available_action_provider import WorkflowAvailableActionProvider

DEPRECATED = r"deprecated and will be removed in v5\.0\.0"


def no_warning(fn: Any) -> Any:
    """Run fn with DeprecationWarning turned into an error: the new names must not warn."""
    with warnings.catch_warnings():
        warnings.simplefilter("error", DeprecationWarning)
        return fn()


class TestRenamedFields:
    def test_old_keyword_argument_sets_the_new_field(self):
        with pytest.warns(DeprecationWarning, match=r"EntitlementTypesInnerAttributes\.multivalued .*use "
                          r"EntitlementTypesInnerAttributes\.multi_valued"):
            attrs = EntitlementTypesInnerAttributes(multivalued=True)  # type: ignore[call-arg]
        assert attrs.multi_valued is True
        assert attrs.to_dict()["multiValued"] is True
        assert "multivalued" not in attrs.to_dict()

    def test_old_json_key_in_a_response_sets_the_new_field(self):
        with pytest.warns(DeprecationWarning, match=DEPRECATED):
            attrs = EntitlementTypesInnerAttributes.from_dict({"multivalued": True})
        assert attrs is not None and attrs.multi_valued is True

    def test_old_attribute_reads_and_writes_the_new_field(self):
        attrs = EntitlementTypesInnerAttributes.model_validate({"multiValued": False})
        with pytest.warns(DeprecationWarning, match=DEPRECATED):
            assert attrs.multivalued is False
        with pytest.warns(DeprecationWarning, match=DEPRECATED):
            attrs.multivalued = True
        assert attrs.multi_valued is True

    def test_new_names_do_not_warn(self):
        attrs = no_warning(lambda: EntitlementTypesInnerAttributes.from_dict({"multiValued": True}))
        assert attrs.multi_valued is True
        check = no_warning(lambda: DevicePostureCheck.model_validate({"lastUpdated": "2025-01-01T00:00:00.000Z"}))
        assert check.last_updated == "2025-01-01T00:00:00.000Z"

    def test_new_name_wins_when_both_are_given(self):
        with pytest.warns(DeprecationWarning):
            attrs = EntitlementTypesInnerAttributes.model_validate({"multivalued": False, "multiValued": True})
        assert attrs.multi_valued is True

    def test_device_posture_check_last_update(self):
        with pytest.warns(DeprecationWarning, match=r"DevicePostureCheck\.last_update"):
            check = DevicePostureCheck(last_update="2025-01-01T00:00:00.000Z")  # type: ignore[call-arg]
        assert check.last_updated == "2025-01-01T00:00:00.000Z"

    def test_saml_acs_items_are_converted(self):
        with pytest.warns(DeprecationWarning, match=r"Saml\.acs .*use Saml\.acs_urls"):
            saml = Saml(
                acs=[{"index": 0, "url": "https://example.com/acs"}], entity_id="urn:example"  # type: ignore[call-arg]
            )
        assert saml.acs_urls[0].url == "https://example.com/acs"
        assert saml.to_dict()["acsUrls"] == [{"index": 0, "url": "https://example.com/acs"}]

    def test_inherited_alias_names_the_class_used(self):
        data = {"type": "WORKFLOWS", "actionName": "a", "externalId": "e1", "url": "https://example.com/flow"}
        with pytest.warns(DeprecationWarning, match=r"WorkflowAvailableActionProvider\.url .*use "
                          r"WorkflowAvailableActionProvider\.link"):
            provider = WorkflowAvailableActionProvider.model_validate(data)
        assert provider.link == "https://example.com/flow"
        assert provider.to_dict()["link"] == "https://example.com/flow"
        assert "url" not in provider.to_dict()


class TestRemovedFields:
    def test_keyword_argument_is_sent_under_the_json_name(self):
        with pytest.warns(DeprecationWarning, match=r"OktaUserGroupProfile\.object_class was removed"):
            profile = OktaUserGroupProfile(name="Engineering", object_class="okta:user_group")  # type: ignore[call-arg]
        assert profile.to_dict()["objectClass"] == "okta:user_group"
        assert "object_class" not in profile.to_dict()

    def test_value_the_api_still_sends_can_be_read(self):
        profile = OktaActiveDirectoryGroupProfile.from_dict({"name": "AD group", "groupScope": "Global", "objectSid": "S-1-5"})
        assert profile is not None
        with pytest.warns(DeprecationWarning, match=r"OktaActiveDirectoryGroupProfile\.group_scope was removed"):
            assert profile.group_scope == "Global"
        with pytest.warns(DeprecationWarning):
            assert profile.object_sid == "S-1-5"
        assert profile.to_dict()["groupScope"] == "Global"

    def test_missing_value_reads_as_none(self):
        profile = OktaActiveDirectoryGroupProfile(name="AD group")
        with pytest.warns(DeprecationWarning):
            assert profile.managed_by is None

    def test_setting_a_removed_field_sends_it(self):
        profile = OktaUserGroupProfile(name="Engineering")
        with pytest.warns(DeprecationWarning, match="the API may ignore it"):
            profile.object_class = "okta:user_group"
        assert profile.to_dict()["objectClass"] == "okta:user_group"

    def test_inherited_removed_field(self):
        provider = WorkflowActionProvider.model_validate(
            {"type": "WORKFLOWS", "externalId": "e1", "url": "https://example.com/flow"})
        with pytest.warns(DeprecationWarning, match=r"WorkflowActionProvider\.url was removed"):
            assert provider.url == "https://example.com/flow"


class TestEnumAliases:
    def test_old_member_names_are_aliases_of_the_new_values(self):
        # an alias resolves to the canonical member (getattr: type checkers treat the alias as a separate literal)
        assert getattr(PolicyPlatformOperatingSystemType, "OSX") is PolicyPlatformOperatingSystemType.MACOS
        assert getattr(BehaviorRuleType, "ANOMALOUS_ASN") is BehaviorRuleType.NEW_ASN

    def test_old_string_values_map_to_the_new_values(self):
        with pytest.warns(DeprecationWarning, match=r"'OSX' is deprecated .*use 'MACOS'"):
            assert PolicyPlatformOperatingSystemType("OSX") is PolicyPlatformOperatingSystemType.MACOS
        with pytest.warns(DeprecationWarning, match=r"'ANOMALOUS_ASN' is deprecated .*use 'NEW_ASN'"):
            assert BehaviorRuleType("ANOMALOUS_ASN") is BehaviorRuleType.NEW_ASN

    def test_old_string_value_in_a_model_field(self):
        with pytest.warns(DeprecationWarning, match="'OSX'"):
            os_condition = PlatformConditionEvaluatorPlatformOperatingSystem.model_validate({"type": "OSX"})
        assert os_condition.type is PolicyPlatformOperatingSystemType.MACOS

    def test_new_values_do_not_warn_and_unknown_values_still_fail(self):
        assert no_warning(lambda: PolicyPlatformOperatingSystemType("MACOS")) is PolicyPlatformOperatingSystemType.MACOS
        with pytest.raises(ValueError):
            PolicyPlatformOperatingSystemType("PALM_OS")


class TestCustomGroupAttributes:
    """``additionalProperties: true`` is restored on the group profile schemas, as in 3.x."""

    def test_custom_attribute_from_the_api_is_in_additional_properties(self):
        profile = OktaUserGroupProfile.from_dict({"name": "Engineering", "costCenter": "CC-1"})
        assert profile is not None
        assert profile.additional_properties == {"costCenter": "CC-1"}
        assert profile.to_dict()["costCenter"] == "CC-1"

    def test_3x_additional_properties_argument(self):
        profile = OktaUserGroupProfile(name="Engineering", additional_properties={"costCenter": "CC-1"})
        assert profile.to_dict()["costCenter"] == "CC-1"

    def test_changing_a_custom_attribute_on_a_fetched_group_is_sent(self):
        group = Group.from_dict({"id": "00g1", "type": "OKTA_GROUP", "profile": {"name": "Engineering", "costCenter": "CC-1"}})
        assert group is not None and group.profile is not None
        profile = group.profile.actual_instance
        assert isinstance(profile, OktaUserGroupProfile)
        setattr(profile, "costCenter", "CC-2")
        assert getattr(profile, "costCenter") == "CC-2"
        assert group.to_dict()["profile"]["costCenter"] == "CC-2"

    def test_active_directory_profile_keeps_unknown_attributes(self):
        profile = OktaActiveDirectoryGroupProfile.from_dict({"name": "AD group", "dn": "CN=x", "customAd": "v"})
        assert profile is not None
        assert profile.additional_properties["customAd"] == "v"
