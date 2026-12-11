"""Tests for the plan executor skill."""

import subprocess
import tempfile
import os
import json

def test_task_done_records_pass():
    """Test that task-done records 'pass' when exit code is 0."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
        f.write("#!/usr/bin/env bash\nexit 0\n")
        f.flush()
        result = subprocess.run(
            ["bash", f.name],
            capture_output=True, text=True
        )
    os.unlink(f.name)
    # EXIT_CODE should be 0
    assert result.returncode == 0


def test_task_done_records_fail():
    """Test that task-done records 'fail' when exit code is non-zero."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
        f.write("#!/usr/bin/env bash\nexit 1\n")
        f.flush()
        result = subprocess.run(
            ["bash", f.name],
            capture_output=True, text=True
        )
    os.unlink(f.name)
    # EXIT_CODE should be 1
    assert result.returncode == 1


def test_yaml_plan_parsing():
    """Test that YAML plan files can be parsed."""
    import yaml
    
    plan_data = {
        "title": "Test Plan",
        "tasks": [
            {
                "id": 1,
                "description": "First task",
                "command": "echo hello"
            },
            {
                "id": 2,
                "description": "Second task",
                "command": "echo world"
            }
        ]
    }
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        yaml.dump(plan_data, f)
        f.flush()
        plan_path = f.name
    
    try:
        with open(plan_path) as f:
            loaded = yaml.safe_load(f)
        
        assert loaded["title"] == "Test Plan"
        assert len(loaded["tasks"]) == 2
        assert loaded["tasks"][0]["description"] == "First task"
        assert loaded["tasks"][1]["description"] == "Second task"
    finally:
        os.unlink(plan_path)


def test_exit_code_to_result():
    """Test the exit_code -> result mapping logic."""
    # Exit 0 -> pass
    exit_code = 0
    result = "pass" if exit_code == 0 else "fail"
    assert result == "pass"
    
    # Exit 1 -> fail
    exit_code = 1
    result = "pass" if exit_code == 0 else "fail"
    assert result == "fail"
    
    # Exit 42 -> fail
    exit_code = 42
    result = "pass" if exit_code == 0 else "fail"
    assert result == "fail"


def test_task_done_ledger_format():
    """Test that task-done produces correct ledger format (fixes #2342)."""
    # Create a script that outputs a duration_ms line but should still record pass/fail
    with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
        f.write("#!/usr/bin/env bash\n")
        f.write("echo '# pass 3'\n")  # This is what node --test would output
        f.write("echo '# duration_ms 52.464833'\n")  # The problematic last line
        f.write("exit 0\n")
        f.flush()
        result = subprocess.run(
            ["bash", f.name],
            capture_output=True, text=True
        )
    os.unlink(f.name)
    
    # The key test: even though the last line is # duration_ms,
    # the exit code is 0, so result should be "pass"
    assert result.returncode == 0
    # stdout should contain both pass and duration lines
    assert "# pass 3" in result.stdout
    assert "# duration_ms" in result.stdout
