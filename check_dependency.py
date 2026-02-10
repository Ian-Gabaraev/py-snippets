# Check if module exists dynamically

# module 1
try:
    import hiredis  # noqa

    # Only support Hiredis >= 3.0:
    HIREDIS_AVAILABLE = int(hiredis.__version__.split(".")[0]) >= 3
    if not HIREDIS_AVAILABLE:
        raise ImportError("hiredis package should be >= 3.0.0")
except ImportError:
    HIREDIS_AVAILABLE = False

#module 2
if HIREDIS_AVAILABLE:
    DefaultParser = _HiredisParser
else:
    DefaultParser = _RESP2Parser
