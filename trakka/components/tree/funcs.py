from io import BufferedReader
from trakka.components.tree.version.funcs import add_tree_version
from trakka.utils.api import api_post, api_patch
from trakka.utils.api import api_put
from trakka.utils.helpers.tree import get_tree_by_abbrev
from trakka.utils.helpers.output import call_get_and_print
from trakka.utils.misc import logger_wraps
from trakka.utils.paths import TREE_PATH


@logger_wraps()
def list_trees(project_abbrev: str, show_disabled: bool, out_format: str):
    call_get_and_print(
        f'{TREE_PATH}/project/{project_abbrev}?includeall={show_disabled}', out_format)


@logger_wraps()
def add_tree(
        abbrev: str,
        name: str,
        description: str,
        project: str,
        is_active: bool,
        file: BufferedReader,
):
    api_post(
        path=TREE_PATH,
        data={
            'name': name,
            'description': description,
            'project': project,
            'isActive': is_active,
            'abbreviation': abbrev
        }
    )
    if file is not None:
        add_tree_version(file, abbrev)


@logger_wraps()
def update_tree(
        abbrev: str,
        name: str,
        description: str,
        project: str,
):
    existing_tree = get_tree_by_abbrev(abbrev)
    updated_tree = {
        'name': existing_tree['name'],
        'description': existing_tree['description'],
        'project': existing_tree['projectGlobalId'],
    }

    if name is not None:
        updated_tree['name'] = name
    if description is not None:
        updated_tree['description'] = description
    if project is not None:
        updated_tree['project'] = project

    api_put(
        path=f'{TREE_PATH}/{abbrev}',
        data=updated_tree
    )

@logger_wraps()
def rename_tree(identifier: str, new_abbrev: str):
    api_patch(
        path=f'{TREE_PATH}/rename/{identifier}',
        data={
            'newAbbreviation': new_abbrev
        }
    )

@logger_wraps()
def disable_tree(abbrev: str):
    api_patch(
        path=f'{TREE_PATH}/disable/{abbrev}',
    )


@logger_wraps()
def enable_tree(abbrev: str):
    api_patch(
        path=f'{TREE_PATH}/enable/{abbrev}',
    )
