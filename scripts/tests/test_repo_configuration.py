"""Test pyproject.toml, pytest.ini, config/skills.json, and CI workflow configurations."""

import json
import os

WORKTREE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))


def test_pyproject_and_ci_workflow_schema():
    """Verify dead MCP/Google API deps are absent, cross-surface skills manifest is valid, and CI runs tests/lint."""
    pyproject_path = os.path.join(WORKTREE_ROOT, "pyproject.toml")
    requirements_path = os.path.join(WORKTREE_ROOT, "requirements.txt")
    pytest_ini_path = os.path.join(WORKTREE_ROOT, "pytest.ini")
    skills_manifest_path = os.path.join(WORKTREE_ROOT, "config/skills.json")
    ci_workflow_path = os.path.join(WORKTREE_ROOT, ".github/workflows/ci.yml")
    signoff_workflow_path = os.path.join(WORKTREE_ROOT, ".github/workflows/signoff.yml")

    with open(pyproject_path, "r", encoding="utf-8") as f:
        pyproject_content = f.read()

    assert "signoff-mcp" not in pyproject_content
    assert "signoff_mcp" not in pyproject_content
    assert 'mcp = ["mcp"]' not in pyproject_content
    assert "google-api-python-client" not in pyproject_content
    assert "google-auth" not in pyproject_content
    assert not os.path.exists(requirements_path), "requirements.txt should not exist with zero external runtime deps"

    with open(pytest_ini_path, "r", encoding="utf-8") as f:
        pytest_content = f.read()

    assert "signoff_mcp/tests" not in pytest_content
    assert "scripts/tests" in pytest_content
    assert "pythonpath = scripts/tests" in pytest_content

    assert os.path.isfile(skills_manifest_path), "config/skills.json must exist for App/IDE skill discovery"
    with open(skills_manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    entries = manifest.get("entries", [])
    assert any(isinstance(e, dict) and e.get("path") == "~/.gemini/skills" for e in entries), (
        "config/skills.json must register ~/.gemini/skills"
    )

    assert os.path.isfile(ci_workflow_path), ".github/workflows/ci.yml must exist"
    with open(ci_workflow_path, "r", encoding="utf-8") as f:
        ci_content = f.read()
    assert "pytest" in ci_content
    assert "ruff check" in ci_content

    assert not os.path.exists(signoff_workflow_path), (
        "Mandatory .github/workflows/signoff.yml should not be enforced on dotagent"
    )
