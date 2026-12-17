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
Guard against hand edits to generated files that the generator templates don't reproduce.

Running ``openapi/generate.sh`` overwrites every generated file from its template. If a
generated file carries code its template lacks, regeneration silently deletes it (this
happened to the DPoP helpers in ``okta/utils.py`` and the DPoP kwargs in
``okta/configuration.py``). These tests fail when a generated module defines a public
function, method or ``__init__`` parameter that its template doesn't contain.
"""

import ast
import pathlib
import re

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "openapi" / "templates"

# generated module -> template that produces it
PAIRS = [
    ("okta/utils.py", "okta/utils.mustache"),
    ("okta/configuration.py", "configuration.mustache"),
    ("okta/oauth.py", "okta/oauth.mustache"),
    ("okta/request_executor.py", "okta/request_executor.mustache"),
    ("okta/api_response.py", "api_response.mustache"),
]


def _defined_names(py_path):
    tree = ast.parse(py_path.read_text())
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
    return names


@pytest.mark.parametrize("generated,template", PAIRS)
def test_template_defines_every_generated_function(generated, template):
    template_text = (TEMPLATES / template).read_text()
    missing = sorted(
        name for name in _defined_names(ROOT / generated)
        if not re.search(rf"\b(def|class)\s+{re.escape(name)}\b", template_text)
    )
    assert not missing, (
        f"{generated} defines {missing}, which {template} does not. "
        "Port the change into the template or regeneration will drop it."
    )


def test_configuration_template_has_dpop_init_params():
    tree = ast.parse((ROOT / "okta/configuration.py").read_text())
    init = next(
        n for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef) and n.name == "__init__"
    )
    params = [a.arg for a in init.args.args if a.arg != "self"]
    template_text = (TEMPLATES / "configuration.mustache").read_text()
    missing = [p for p in params if not re.search(rf"\b{p}=", template_text)]
    assert not missing, f"configuration.mustache __init__ lacks {missing}"


@pytest.mark.parametrize("generated,template", PAIRS)
def test_template_has_deprecation_warnings(generated, template):
    gen_count = (ROOT / generated).read_text().count("DeprecationWarning")
    tpl_count = (TEMPLATES / template).read_text().count("DeprecationWarning")
    assert gen_count == tpl_count, (
        f"{generated} has {gen_count} DeprecationWarning(s) but {template} has {tpl_count}"
    )


def test_config_yaml_has_no_dead_tables():
    import yaml  # type: ignore[import-untyped]

    config = yaml.safe_load((ROOT / "openapi" / "config.yaml").read_text())
    extra = config.get("additionalProperties", {})
    used = {"error_messages"}
    unused = sorted(set(extra) - used)
    referenced = [
        k for k in unused
        if any(k in p.read_text() for p in TEMPLATES.rglob("*.mustache"))
    ]
    assert set(unused) == set(referenced), (
        f"config.yaml additionalProperties {sorted(set(unused) - set(referenced))} "
        "are not read by any template"
    )
