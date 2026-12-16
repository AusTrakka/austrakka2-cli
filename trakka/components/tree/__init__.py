# pylint: disable=expression-not-assigned,duplicate-code
from io import BufferedReader
import click

from trakka.utils.output import table_format_option
from trakka.components.tree.version import version
from trakka.components.tree.funcs import list_trees, disable_tree, enable_tree, rename_tree
from trakka.components.tree.funcs import add_tree
from trakka.components.tree.funcs import update_tree
from trakka.utils.cmd_filter import show_admin_cmds
from trakka.utils.cmd_filter import hide_admin_cmds
from trakka.utils.options import opt_abbrev, opt_file, opt_show_disabled,\
    opt_identifier, opt_new_abbrev
from trakka.utils.options import opt_name
from trakka.utils.options import opt_description
from trakka.utils.options import opt_is_active
from trakka.utils.options import opt_project


@click.group()
@click.pass_context
def tree(ctx):
    '''Commands related to trees'''
    ctx.context = ctx.parent.context


tree.add_command(version) if show_admin_cmds() else None


@tree.command('list')
@opt_project(required=True)
@opt_show_disabled()
@table_format_option()
def tree_list(project: str, show_disabled: bool, out_format: str):
    '''List trees'''
    list_trees(project, show_disabled, out_format)


@tree.command('add')
@opt_abbrev()
@opt_name(help='Tree Name')
@opt_description()
@opt_project()
@opt_is_active()
@opt_file(help='Newick File')
def tree_add(
        abbrev: str,
        name: str,
        description: str,
        project: str,
        is_active: bool,
        file: BufferedReader,
):
    """Add a new named tree to a project. If a newick file is supplied, it
    will be uploaded to this tree entry, otherwise the tree entry will appear
    in the project with no tree versions until one is added. To add a newick
    file to an existing named tree, use the tree version add command."""
    add_tree(
        abbrev,
        name,
        description,
        project,
        is_active,
        file,
    )


@tree.command('update')
@click.argument('tree-abbrev', type=str)
@opt_name(help='Tree Name', required=False)
@opt_description(required=False)
@opt_project(required=False)
def tree_update(
        tree_abbrev: str,
        name: str,
        description: str,
        project: str
):
    """Update the properties of a named tree. This does not upload a newick
    file and does not create a new version of the specified tree."""
    update_tree(
        tree_abbrev,
        name,
        description,
        project
    )

@tree.command('rename')
@opt_identifier(option_name='--tree', var_name='identifier')
@opt_new_abbrev(help='The new abbreviation to assign to the Tree')
def tree_rename(identifier: str, new_abbrev: str):
    """Rename a tree abbreviation"""
    rename_tree(identifier, new_abbrev)

@tree.command('disable', hidden=hide_admin_cmds())
@click.argument('tree-abbrev', type=str)
def tree_disable(tree_abbrev: str):
    """Disable a named tree and all its versions."""
    disable_tree(tree_abbrev)


@tree.command('enable', hidden=hide_admin_cmds())
@click.argument('tree-abbrev', type=str)
def tree_enable(tree_abbrev: str):
    """Re-enable a named tree and all its versions"""
    enable_tree(tree_abbrev)
