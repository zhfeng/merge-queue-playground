from merge_queue_playground import transform
from deerflow_extension_api import API_VERSION

def test_candidate_and_host():
    assert API_VERSION.startswith("0.2.")
    assert transform(41) == 42
