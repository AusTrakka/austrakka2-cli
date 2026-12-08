from trakka.utils.helpers.output import call_get_and_print
from trakka.utils.api import api_post
from trakka.utils.api import api_put
from trakka.utils.api import api_patch
from trakka.utils.api import api_delete
from trakka.utils.misc import logger_wraps
from trakka.utils.paths import PROJECT_DASHBOARD_PATH

RENAME = 'rename'
DELETE = 'delete'


@logger_wraps()
def add_dashboard(name: str):
    """
    Add a dashboard for use in a project.
    """
    payload = {
        "name": name,
    }

    api_post(
        path=PROJECT_DASHBOARD_PATH,
        data=payload
    )


@logger_wraps()
def update_dashboard(dashboard_id: int, name: str):
    """
    Update a dashboard definition for use in a project.
    """
    payload = {
        "name": name,
    }

    api_put(
        path=f'{PROJECT_DASHBOARD_PATH}/{dashboard_id}',
        data=payload
    )


@logger_wraps()
def list_dashboards(out_format: str):
    """
    List dashboards available for use in a project.
    """
    call_get_and_print(PROJECT_DASHBOARD_PATH, out_format)


@logger_wraps()
def rename_dashboard(dashboard_id: int, new_name: str):
    """
    Rename a dashboard.
    """
    api_patch(
        path=f'{PROJECT_DASHBOARD_PATH}/{RENAME}/{dashboard_id}',
        data=new_name
    )


@logger_wraps()
def delete_dashboard(dashboard_id: int):
    """
    Delete a dashboard.
    """
    api_delete(
        path=f'{PROJECT_DASHBOARD_PATH}/{DELETE}/{dashboard_id}'
    )
