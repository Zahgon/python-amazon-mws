"""Utilities for deprecations in the project."""

import warnings
from functools import wraps


class RemovedInPAM10Warning(DeprecationWarning):
    pass


class RemovedInPAM11Warning(PendingDeprecationWarning):
    pass


def kwargs_renamed_for_v11(kwarg_map):
    """Warns of old kwargs from pre-1.0 being used. Notifies the user to call
    the method using new kwargs, and that the old will be removed in v1.1.
    """


    return _decorator
