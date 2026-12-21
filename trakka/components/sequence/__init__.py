# pylint: disable=redefined-outer-name
from typing import List

import click

from trakka.utils.output import table_format_option

from trakka.utils.option_utils import RequiredMutuallyExclusiveOption, get_seq_list, create_option
from trakka.utils.options import SEQFILE_HELP_TEXT
from trakka.utils.options import opt_seq_type
from trakka.utils.options import opt_organisation, opt_project
from trakka.utils.options import opt_output_dir
from trakka.utils.options import opt_seq_id
from trakka.utils.options import opt_file
from trakka.utils.options import opt_force_mutex_skip
from trakka.utils.options import opt_skip_mutex_force
from trakka.utils.options import opt_delete_all

from trakka.utils.cmd_filter import hide_admin_cmds

from .funcs import get_sequences
from .funcs import list_sequences
from .funcs import purge_sequence
from .add import add
from .sync import sync
from ...utils.enums.seq import convert_to_seq_type


@click.group()
@click.pass_context
def seq(ctx):
    """Commands related to sequences"""
    ctx.context = ctx.parent.context


seq.add_command(add)
seq.add_command(sync)


@seq.command('get')
@opt_output_dir()
@opt_seq_type()
@opt_project(
    required=False,
    default=None,
    multiple=False,
    cls=RequiredMutuallyExclusiveOption,
    mutually_exclusive=['seq_id', 'org', 'file'])
@opt_organisation(
    required=False,
    default=None,
    multiple=False,
    cls=RequiredMutuallyExclusiveOption,
    mutually_exclusive=['seq_id', 'project', 'file'])
@opt_seq_id(
    required=False,
    default=None,
    help='The Seq_IDs of specific sequences to download',
    cls=RequiredMutuallyExclusiveOption,
    mutually_exclusive=['project', 'org', 'file'])
@opt_file(
    "-fl",
    required=False,
    multiple=False,
    help=SEQFILE_HELP_TEXT,
    cls=RequiredMutuallyExclusiveOption,
    mutually_exclusive=['seq_id', 'project', 'org'])
def seq_get(
        output_dir,
        seq_type: str,
        project: str,
        org: str,
        seq_id: List[str],
        file: str,
):
    """Download sequence files to the local drive. 

    EXAMPLE: Download Fasta for project Example-Project

        trakka seq get -t fasta --project Example-Project --outdir ~/Downloads/fasta-files
    """
    seq_type_enum = convert_to_seq_type(seq_type)
    seq_ids = get_seq_list(seq_id, file)

    # Pass the enum value instead of the string
    get_sequences(
        output_dir,
        seq_type_enum,
        project,
        org,
        seq_ids,
    )


@seq.command('list')
@table_format_option()
@opt_seq_type(default=None, required=False)
@opt_project(
    required=False,
    default=None,
    multiple=False,
    cls=RequiredMutuallyExclusiveOption,
    mutually_exclusive=['seq_id', 'org', 'file', 'system'])
@opt_organisation(
    required=False,
    default=None,
    multiple=False,
    cls=RequiredMutuallyExclusiveOption,
    mutually_exclusive=['seq_id', 'project', 'file', 'system'])
@opt_seq_id(
    required=False,
    default=None,
    help='The Seq_IDs of specific sequences to list',
    cls=RequiredMutuallyExclusiveOption,
    mutually_exclusive=['project', 'org', 'file', 'system'])
# interim code while we decide metadata get / seq list syntax
# note --system option is NOT and should not be available on seq get or sync
@create_option(
    '--system',
    is_flag=True,
    required=False,
    default=None,
    help='List all sequences in the system',
    cls=RequiredMutuallyExclusiveOption,
    mutually_exclusive=['project', 'org', 'file', 'seq_id'])
@opt_file(
    "-fl",
    required=False,
    multiple=False,
    help=SEQFILE_HELP_TEXT,
    cls=RequiredMutuallyExclusiveOption,
    mutually_exclusive=['seq_id', 'project', 'org', 'system'])
def seq_list(
        out_format: str,
        seq_type: str,
        project: str,
        org: str,
        system: bool,
        seq_id: List[str],
        file: str,
):
    """List sequences for a project, organisation, or specified Seq_IDs"""
    seq_type_enum = convert_to_seq_type(seq_type)
    seq_ids = get_seq_list(seq_id, file)

    list_sequences(
        out_format,
        system,
        project,
        org,
        seq_type_enum,
        seq_ids
    )


@seq.command('purge', hidden=hide_admin_cmds())
@opt_seq_id(
    help='The Seq_ID of the sample which needs to have sequences purged.',
    multiple=False
)
@opt_seq_type()
@opt_skip_mutex_force(help="Skip this command if the sample is still active.")
@opt_force_mutex_skip(help="Forcefully purge sequences belonging to the sample "
                           "even if the sample is still active.")
@opt_delete_all(help='Delete active and inactive sequences for the specified sample. '
                     'By default, only inactive sequences are deleted.')
def sequence_purge(
        seq_id: [str],
        seq_type: str,
        skip: bool = False,
        force: bool = False,
        delete_all: bool = False):
    """Purge all sequences associated with the specified Seq_ID."""
    seq_type_enum = convert_to_seq_type(seq_type)
    purge_sequence(seq_id, seq_type_enum, skip, force, delete_all)
