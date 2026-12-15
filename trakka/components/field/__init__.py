import click

from trakka.utils.output import table_format_option
from trakka.utils.cmd_filter import hide_admin_cmds
from .funcs import list_fields, add_field, update_field, disable_field, enable_field, \
    list_field_groups, list_field_projects, list_field_proformas
from ...utils.options import *


@click.group()
@click.pass_context
def field(ctx):
    """Commands related to metadata fields"""
    ctx.context = ctx.parent.context


@field.command('list', help='List metadata fields')
@opt_view_type()
@table_format_option()
@opt_show_disabled(help="Show disabled fields", required=False, hidden=hide_admin_cmds())
def field_list(view_type: str, out_format: str, show_disabled: bool):
    list_fields(view_type, out_format, show_disabled)


@field.command(
        'add', 
        hidden=hide_admin_cmds(),
        help='Add a metadata field',
)
@opt_name(help="Field name")
@opt_fieldtype()
@opt_description(
    required=False,
    default="",
    help="This field describes the purpose of the metadata field. "
         "Its value is also used for generating XLSX pro forma files.")
@create_option('--nndss', 'nndss',
               help="The corresponding National Notifiable Diseases Surveillance System label, "
                    "where it exists.")
@create_option('-O', '--column-order', type=int, default=9000,
               help="Default order in which this column will be sorted in tables relative to other "
                    "fields. If no value is specifed, the column will be placed after ordered "
                    "columns.")
@click.option('--viz/--no-viz', default=False,
              help="This field may be used for colour visualisation in trees or plots")
@opt_is_geo()
@opt_examples()
@opt_private()
@opt_is_multi_valued()
def field_add(
        name: str,
        description: str,
        nndss: str,
        field_type: str,
        viz: bool,
        geo_field: bool,
        column_order: int,
        is_private: bool,
        examples: str,
        is_multi_valued: bool
):
    add_field(
        name,
        description,
        nndss,
        field_type,
        viz,
        geo_field,
        column_order,
        is_private,
        examples,
        is_multi_valued
    )


@field.command(
        'update', 
        hidden=hide_admin_cmds(),
        help="Update a metadata field"
)
@click.argument('fieldname')
@opt_name(required=False,
          help="New field name - if this argument is provided, the field name will be changed")
@opt_fieldtype(required=False)
@opt_description(required=False, help="This field describes the purpose of the metadata field. "
                                      "Its value is also used for generating XLSX pro forma files.")
@opt_examples()
@opt_is_geo(is_update=True)  
@create_option('--nndss', 'nndss',
               help="The corresponding National Notifiable Diseases Surveillance System label, "
                    "where it exists.")
@create_option('-O', '--column-order', type=int, default=None,
               help="Default order in which this column will be sorted in tables relative to other "
                    "fields. If no value is specifed, the column will be placed after ordered "
                    "columns.")
@opt_private(is_update=True)
@click.option('--viz/--no-viz', default=None,
              help="This field may be used for colour visualisation in trees or plots")
@opt_is_multi_valued(is_update=True)
def field_update(
        fieldname: str,
        name: str,
        description: str,
        examples: str,
        nndss: str,
        field_type: str,
        viz: bool,
        geo_field: bool,
        column_order: int,
        is_private: bool,
        is_multi_valued: bool,
):
    update_field(
        fieldname,
        name,
        description,
        examples,
        nndss,
        field_type,
        viz,
        geo_field,
        column_order,
        is_private,
        is_multi_valued
    )


@field.command('list-groups', hidden=hide_admin_cmds())
@click.argument('fieldname')
@table_format_option()
def field_list_groups(fieldname: str, out_format: str):
    """List groups that a metadata field belongs to"""
    list_field_groups(fieldname, out_format)


@field.command('list-projects', hidden=hide_admin_cmds())
@click.argument('fieldname')
@table_format_option()
def field_list_projects(fieldname: str, out_format: str):
    """List projects that a metadata field belongs to"""
    list_field_projects(fieldname, out_format)


@field.command('list-proformas', hidden=hide_admin_cmds())
@click.argument('fieldname')
@table_format_option()
def field_list_proformas(fieldname: str, out_format: str):
    """List proformas that a metadata field belongs to"""
    list_field_proformas(fieldname, out_format)


@field.command(
        'disable', 
        hidden=hide_admin_cmds(),
        help="Disable a metadata field"
)
@click.argument('fieldname')
def field_disable(fieldname: str):
    disable_field(fieldname)


@field.command(
        'enable', 
        hidden=hide_admin_cmds(),
        help="Enable a metadata field"
)
@click.argument('fieldname')
def field_enable(fieldname: str):
    enable_field(fieldname)
