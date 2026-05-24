# SPDX-FileCopyrightText: 2021 CERN.
# SPDX-License-Identifier: MIT

"""JS/CSS bundles for ownCloud.

You include one of the bundles in a page like the example below (using
``base`` bundle as an example):

 .. code-block:: html

    {{ webpack['owncloud.js']}}

"""

from invenio_assets.webpack import WebpackThemeBundle

bundle = WebpackThemeBundle(
    __name__,
    "assets",
    default="semantic-ui",
    themes={
        "semantic-ui": dict(
            entry={
                "owncloud": "./js/owncloud/index.js",
            },
            dependencies={
            },
            aliases={
                '@js/invenio_owncloud': 'js/invenio_owncloud',
            }
        ),
    },
)
