"""Anonymous page-view counter used by the optional audience measurement."""

from threading import Lock


class VisitCounter:
    """Count page views in memory. No personal data is stored."""

    def __init__(self) -> None:
        self._count = 0
        self._lock = Lock()

    def increment(self) -> int:
        """Add one page view and return the new total."""
        with self._lock:
            self._count += 1
            return self._count

    @property
    def count(self) -> int:
        """Total number of page views since the server started."""
        return self._count


visit_counter = VisitCounter()
