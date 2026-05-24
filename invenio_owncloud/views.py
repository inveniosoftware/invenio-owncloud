# SPDX-FileCopyrightText: 2021 CERN.
# SPDX-License-Identifier: MIT

"""ownCloud integration for InvenioRDM."""

from flask import Blueprint, render_template
from flask_babelex import gettext as _

blueprint = Blueprint(
    'invenio_owncloud',
    __name__,
    template_folder='templates',
    static_folder='static',
)


@blueprint.route("/")
def index():
    """Render a basic view."""
    return render_template(
        "invenio_owncloud/index.html",
        module_name=_('Invenio-OwnCloud'))
