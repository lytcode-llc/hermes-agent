"""PROBE ONLY (wine2e branches, never merged): the same parent across job topologies."""
import pytest

from tests.hermes_cli.test_owned_child_job_windows_live import _alive_after_parent_kill

pytestmark = pytest.mark.platforms("windows")

TOPOLOGIES = {
    "runner-only": (),
    "launcher": (0x1000,),
    "nobreakaway>launcher": (0, 0x1000),
    "libuv>launcher": (0x0800 | 0x1000, 0x1000),
    "breakawayok>launcher": (0x0800, 0x1000),
    "nobreakaway": (0,),
}


@pytest.mark.parametrize("name", list(TOPOLOGIES))
def test_topology(name, tmp_path):
    result = _alive_after_parent_kill(tmp_path, TOPOLOGIES[name])
    print(f"RESULT {name} attached={result[0]} alive={result[1]}")
    assert result == (True, {"owned": False, "bridge": False, "grandchild": False, "detached": True, "plain": True})
