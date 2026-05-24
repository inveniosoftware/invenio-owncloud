# SPDX-FileCopyrightText: 2021 CERN.
# SPDX-License-Identifier: MIT

"""Module tests."""


def test_version():
    """Test version import."""
    from invenio_owncloud import __version__
    assert __version__


def test_view(base_client):
    """Test view."""
    res = base_client.get("/")
    assert res.status_code == 200
    assert 'Welcome to Invenio-OwnCloud' in str(res.data)
