# SPDX-FileCopyrightText: 2021 CERN.
# SPDX-License-Identifier: MIT

"""ownCloud integration for InvenioRDM."""

from .ext import InvenioOwnCloud
from .version import __version__

__all__ = ('__version__', 'InvenioOwnCloud')
