import click
from trakka.utils.options import opt_analysis_label, \
    opt_tracking_token, \
    opt_detailed
from trakka.components.project.dataset.funcs import add_dataset_blocking, \
    active_dataset_entry_list_get, disable_dataset, get_dataset, get_dataset_v2
from trakka.components.project.dataset.funcs import add_dataset, \
    track_dataset
from trakka.utils.output import FORMATS, table_format_option


@click.group()
@click.pass_context
def dataset(ctx):
    """Commands to manage project datasets"""
    ctx.context = ctx.parent.context


@dataset.command(
        'async-add',
        help='Upload a dataset file to the given project',
)
@click.argument('project-abbrev', type=str)
@click.option('-fp',
              '--file-path',
              help='dataset csv file to upload to the project', )
@opt_analysis_label()
def dataset_add(
        project_abbrev: str,
        file_path: str,
        analysis_label: str):
    add_dataset(file_path, analysis_label, project_abbrev)


@dataset.command(
        'track-upload',
        help='Check for a job states given a project and a Tracking Token',
)
@click.argument('project-abbrev', type=str)
@opt_tracking_token()
@opt_detailed()
@table_format_option()
def dataset_track(
        project_abbrev: str,
        tracking_token: str,
        detailed: bool,
        out_format: str,
):
    track_dataset(project_abbrev, tracking_token, detailed, out_format)


@dataset.command('add')
@click.argument('project-abbrev', type=str)
@click.option('-fp',
              '--file-path',
              help='dataset csv file to upload to the project', )
@opt_analysis_label()
@table_format_option()
def dataset_blocking_add(project_abbrev: str,
                         file_path: str,
                         analysis_label: str,
                         out_format: str,):
    """A blocking version of the dataset which uploads and polls the status of the job sent"""
    add_dataset_blocking(file_path, analysis_label, project_abbrev, out_format)


@dataset.command('list')
@click.argument('project-abbrev', type=str)
@table_format_option()
def get_active_dataset_entry_list(project_abbrev: str, out_format: str):
    """Get a list of active datasets for a given project"""
    active_dataset_entry_list_get(project_abbrev, out_format)


@dataset.command('disable')
@click.option('-id',
              '--dataset-id',
              help='dataset to disable', )
@click.argument('project-abbrev', type=str)
def project_dataset_disable(project_abbrev: str, dataset_id: int):
    """Disable a dataset for a given project"""
    disable_dataset(project_abbrev, dataset_id)


@dataset.command('get')
@click.option('-id',
              '--dataset-id',
              help='dataset to get', )
@click.argument('project-abbrev', type=str)
@table_format_option(FORMATS.CSV)
def dataset_get(project_abbrev: str, dataset_id: int, out_format: str):
    """Get a dataset for a given project"""
    get_dataset(project_abbrev, dataset_id, out_format)


@dataset.command('get-v2')
@click.option('-id',
              '--dataset-id',
              help='dataset to get', )
@click.argument('project-abbrev', type=str)
@table_format_option(FORMATS.CSV)
def dataset_get_v2(project_abbrev: str, dataset_id: int, out_format: str):
    """[Experimental] Get a dataset for a given project"""
    get_dataset_v2(project_abbrev, dataset_id, out_format)
