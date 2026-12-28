"""Serverless smoke test for the python-arango package.

Exercises the path-parameter encoding added in 8.4.0
(arangodb/python-arango#429) without needing a running
ArangoDB server.
"""

from arango.exceptions import PathParameterError
from arango.utils import encode_path_param
from arango.version import __version__

assert __version__, "arango.version.__version__ must be set"

# Values that would escape a single path segment must be percent-encoded.
assert encode_path_param("my db/with space") == "my%20db%2Fwith%20space"
# Ordinary names (including RFC 3986 sub-delims) pass through unchanged.
assert encode_path_param("plain-name_1") == "plain-name_1"
assert encode_path_param("a+b=c") == "a+b=c"

# Empty and dot segments would be resolved by HTTP clients/proxies,
# so they are rejected.
for bad in ("", ".", ".."):
    try:
        encode_path_param(bad)
    except PathParameterError:
        pass
    else:
        raise AssertionError(f"encode_path_param({bad!r}) did not raise")

print(f"python-arango {__version__} smoke test passed")
