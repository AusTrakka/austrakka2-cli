
from typing import List, Union

# pylint: disable=redefined-outer-name
from io import BufferedReader
import click

from trakka.utils.options import opt_field_name
from trakka.utils.options import opt_proforma
from trakka.utils.options import opt_batch_size
from trakka.utils.options import opt_owner_org
from trakka.utils.options import opt_resource_identifier
from trakka.utils.options import opt_shared_projects
from trakka.utils.options import opt_resource_type
from trakka.utils.options import opt_show_disabled
from trakka.utils.options import opt_is_update
from trakka.utils.options import opt_blanks_delete
from trakka.components.metadata.funcs import add_metadata, get_metadata
from trakka.components.metadata.funcs import validate_metadata
from trakka.components.metadata.funcs import append_metadata
from trakka.utils.output import FORMATS, table_format_option
from trakka.utils.privilege import ORG_RESOURCE, PROJECT_RESOURCE, TENANT_RESOURCE

ADD_APPEND_BATCH_SIZE_HELP = (
    'The number of rows to split the metadata upload into before uploading. '
    'If the file size is below this value, the file will not be split. '
    'An upload record will be recorded in the database per batch, and '
    'validation and success messages will be returned per batch. '
    'Only CSV files will be batched; Excel files will be uploaded as one file. '
    'A negative or 0 value can be used to indicate no batching.'
)


@click.group()
@click.pass_context
def metadata(ctx):
    """Commands related to metadata submissions"""
    ctx.context = ctx.parent.context
    

@metadata.command('add', help='Upload metadata submission')
@click.argument('file', type=click.File('rb'))
@opt_owner_org(required=True)
@opt_shared_projects()
@opt_proforma()
@opt_blanks_delete()
@opt_batch_size(help=ADD_APPEND_BATCH_SIZE_HELP,
                default=5000)
def submission_add(
        file: BufferedReader,
        owner_org: str,
        shared_projects: List[str],
        proforma: str,
        blanks_will_delete: bool,
        batch_size: int):
    add_metadata(
        file, 
        owner_org, 
        shared_projects, 
        proforma, 
        blanks_will_delete, 
        batch_size)


@metadata.command('update', help="""
    Upload metadata to existing samples.
    The specified pro forma must contain Seq_ID and metadata fields
    to be updated. All samples must already exist.
""")
@click.argument('file', type=click.File('rb'))
@opt_owner_org(required=True)
@opt_shared_projects()
@opt_proforma()
@opt_blanks_delete()
@opt_batch_size(help=ADD_APPEND_BATCH_SIZE_HELP,
                default=5000)
def submission_append(
        file: BufferedReader, 
        owner_org: str,
        shared_projects: List[str],
        proforma: str, 
        blanks_will_delete: bool,
        batch_size: int):   
    append_metadata(
        file, 
        owner_org, 
        shared_projects, 
        proforma, 
        blanks_will_delete, 
        batch_size)


@metadata.command('validate')
@click.argument('file', type=click.File('rb'))
@opt_owner_org(required=True)
@opt_proforma()
@opt_is_update()
@opt_batch_size(help='The number of rows to split the metadata upload into before uploading. '
                     'If the file size is below this value, the file will not be split. '
                     'Validation messages will be returned per batch.'
                     'A negative or 0 value can be used to indicate no batching.',
                default=5000)
def submission_validate(
        file: BufferedReader, 
        owner_org: str, 
        proforma: str, 
        is_update: bool, 
        batch_size: int):
    """
    Check uploaded content for errors and warnings. This is a read-only
    action. No data will modified.
    """
    validate_metadata(file, owner_org, proforma, is_update, batch_size)


@metadata.command('get')
@opt_field_name()
@opt_resource_type(
    [TENANT_RESOURCE, ORG_RESOURCE, PROJECT_RESOURCE], 
    default=TENANT_RESOURCE,
)
@opt_resource_identifier(required=False)
@opt_show_disabled()
@table_format_option(FORMATS.CSV)
def metadata_get(
    field_names: List[str],
    resource_type: str,
    resource_id: Union[str, None],
    show_disabled: bool,
    out_format: str,
):
    """
    Gets all metadata for the System, an Organisation or a Project
    """
    get_metadata(
        field_names, 
        resource_type, 
        resource_id, 
        show_disabled, 
        out_format
    )
