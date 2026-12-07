from typing import List

import click

from trakka.components.fieldtype.funcs import add_fieldtype
from trakka.components.fieldtype.funcs import list_fieldtypes
from trakka.components.fieldtype.funcs import update_fieldtype
from trakka.components.fieldtype.value import value
from trakka.utils.cmd_filter import hide_admin_cmds
from trakka.utils.cmd_filter import show_admin_cmds
from trakka.utils.options import opt_description, opt_show_disabled
from trakka.utils.options import opt_fieldtype_value
from trakka.utils.options import opt_is_active
from trakka.utils.options import opt_name
from trakka.utils.output import table_format_option


@click.group()
@click.pass_context
def fieldtype(ctx):
    """Commands related to metadata field types"""
    ctx.context = ctx.parent.context


# pylint: disable=expression-not-assigned
fieldtype.add_command(value) if show_admin_cmds() else None


@fieldtype.command('list')
@table_format_option()
@opt_show_disabled(help="Show disabled field types", required=False, hidden=hide_admin_cmds())
def fieldtype_list(out_format: str, show_disabled: bool):
    """List metadata field types, including different categorical fields"""
    list_fieldtypes(out_format, show_disabled)


@fieldtype.command('add', hidden=hide_admin_cmds())
@opt_name(help="Type name")
@opt_description()
@opt_fieldtype_value()
def fieldtype_add(name: str, description: str, values: List[str]):
    """Add a new categorical field type and its valid values"""
    add_fieldtype(name, description, valid_values=values)


@fieldtype.command('update', hidden=hide_admin_cmds())
@click.argument('name', type=str)
@opt_description(required=False)
@opt_is_active(is_update=True)
def fieldtype_update(
        name: str,
        description: str,
        is_active: bool
):
    """Update a fieldtype"""
    update_fieldtype(name, description, is_active)
