import subprocess
from pathlib import Path


def test_critical_error_shows_mypy_output(tmp_path: Path) -> None:
    """A mypy crash should show mypy's output, including its traceback."""
    plugin_path = tmp_path / "crashing_plugin.py"
    plugin_path.write_text("""
from mypy.plugin import Plugin


class CrashingPlugin(Plugin):
    def get_function_hook(self, fullname):
        raise RuntimeError("plugin crashed")


def plugin(version):
    return CrashingPlugin
""")
    (tmp_path / "test-case.yml").write_text(f"""
- case: mypy_crashes
  main: |
    print(1)
  mypy_config: |
    plugins = {plugin_path}
""")

    res = subprocess.run(
        ["pytest", f"--mypy-testing-base={tmp_path}", "test-case.yml"],
        cwd=tmp_path,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    assert res.returncode == 1, res.stdout
    # mypy's output, including the traceback, is part of the failure message
    assert "E   Traceback (most recent call last):" in res.stdout, res.stdout
    assert "E   RuntimeError: plugin crashed" in res.stdout, res.stdout
