# pylint: disable=consider-iterating-dictionary
import typing as t

import click

from trakka.utils.enums.privilege_level import (
    TRAKKA_ADMIN_LEVEL,
    ADMIN_LEVEL,
    USER_LEVEL)

from trakka.utils.enums.seq import SeqType
from trakka.utils.enums.view_type import MORE, COMPACT, FULL
from trakka.utils.enums.project_status import OPEN, CLOSED
from trakka.utils.option_utils import \
    create_option, \
    MutuallyExclusiveOption, \
    RequiredMutuallyExclusiveOption
from trakka import __prog_name__ as PROG_NAME
from trakka.utils.privilege import ALL_RESOURCES


def opt_abbrev(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Abbreviated name, for use with the CLI and in metadata uploads'}
    return create_option(
        "-a",
        "--abbrev",
        **{**defaults, **attrs}
    )


def opt_name(var_name='name', **attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Name',
    }
    return create_option(
        "-n",
        "--name",
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_label(var_name='project_label', help_string='Type string.', **attrs: t.Any):
    defaults = {
        'help': help_string,
    }
    return create_option(
        "-l",
        "--label",
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_private(is_update=False, **attrs: t.Any):
    defaults = {
        'help': 'Determines if the field is private'
    }
    return create_option(
        '--is-private/--not-private',
        type=bool,
        default=None if is_update else False,
        **{**defaults, **attrs}
    )

def opt_examples(var_name='examples', **attrs: t.Any):
    defaults = {
        'required': False,
        'help': 'string of comma delimited examples values for the field',
    }
    return create_option(
        "--examples",
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_email_address(var_name='email', **attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Email Address',
    }
    return create_option(
        "-e",
        "--email",
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_user_position(var_name='position', **attrs: t.Any):
    defaults = {
        'required': False,
        'help': 'User Position',
    }
    return create_option(
        "-po",
        "--position",
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )


# Used to assign usernames, not to specify users
def opt_username(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Unique username',
    }
    return create_option(
        "--username",
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_dashboard_name(var_name='dashboard_name', **attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Dashboard name to assign to project',
    }
    return create_option(
        "-dn",
        "--dashboard-name",
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_group_name(var_name='group_name', **attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Group Name',
    }
    return create_option(
        "-g",
        "--group-name",
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_shared_projects(**attrs: t.Any):
    defaults = {
        'required': False,
        'help': 'Project abbreviation to share samples with. '
                'This applies to all samples or sequences listed.'
                'Project parameter may be specified multiple times.',
        'multiple': True,
    }
    return create_option(
        "--project",
        "shared_projects",
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_owner_org(**attrs: t.Any):
    defaults = {
        'required': False,
        'help': 'Owner organisation abbreviation. Specifies the organisation '
                'owning all samples or sequences in the operation.'
    }
    return create_option(
        "--owner",
        "owner_org",
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_create_samples(**attrs: t.Any):
    defaults = {
        'help': 'Create sample records for each Seq_ID if they do not already exist. '
                'By default, sequences can only be uploaded to existing sample records.'
    }
    return create_option(
        '--create/--no-create',
        type=bool,
        is_flag=True,
        default=False,
        **{**defaults, **attrs}
    )

def opt_seq_id(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Seq_ID of the sample record(s). '
                'Multiple can be specified, e.g. -s sample1 -s sample2',
        'multiple': True,
    }
    return create_option(
        "-s",
        "--seq-id",
        type=click.STRING,
        **{**defaults, **attrs}
    )

# This decorator provides both the @opt_seq_id and @opt_file options, mutually exclusive.
# Common for commands that accept either a list of seq_ids or a file containing seq_ids
SEQFILE_HELP_TEXT = 'Optional input file containing Seq_ID of the sample record(s). ' \
 + 'The file must be UTF-8 encoded plain text. ' \
 + 'There should be one Seq_ID per line. Blank lines will be ignored.'
def options_seq_id_or_file(func):
    _opt_seq_id = opt_seq_id(
        required=False,
        multiple=True,
        cls=RequiredMutuallyExclusiveOption,
        mutually_exclusive=['file']
    )
    _opt_file = opt_file(
        required=False,
        multiple=False,
        help=SEQFILE_HELP_TEXT,
        cls=RequiredMutuallyExclusiveOption,
        mutually_exclusive=['seq_id']
    )
    return _opt_seq_id(_opt_file(func))

def opt_field_name(var_name="field_names", **attrs: t.Any):
    defaults = {
        'required': True,
        'multiple': True,
        'help': 'Field name',
    }
    return create_option(
        "-fn",
        "--field-names",
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )
    
def opt_new_name(**attrs: t.Any):
    defaults = {
        'required': True,
        'multiple': False,
        'help': 'New name to assign to an entity.',
    }
    return create_option(
        "-nn",
        "--new-name",
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_new_abbrev(var_name:str="new_abbrev", **attrs: t.Any):
    defaults = {
        'required': True,
        'multiple': False,
        'help': 'New abbreviation to assign to an entity.',
    }
    return create_option(
        "--new",
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_description(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Human-readable description text',
    }
    return create_option(
        '-d',
        '--description',
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_project(var_name='project',**attrs: t.Any):
    defaults = {
        'required': True,
        'multiple': False,
        'help': 'Project Abbreviation',
    }
    return create_option(
        '-p',
        '--project',
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_organisation(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Organisation abbreviation. Must match an organisation ' +
                f', use `{PROG_NAME} org list` to see valid ' +
                'values',
    }
    return create_option(
        '-o',
        '--org',
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_email(**attrs: t.Any):
    defaults = {
        'required': False,
        'help': 'Email',
    }
    return create_option(
        '--email',
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_proforma(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': f'Proforma abbreviation. Use `{PROG_NAME} proforma list` to see '
                'options.',
    }
    return create_option(
        '-pf',
        '--proforma',
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_analysis_label(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Analysis label to distinguish the same field across different '
                'datasets.',
    }
    return create_option(
        '-al',
        '--analysis-label',
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_csv(**attrs: t.Any):
    defaults = {
        'required': False,
        'help': 'CSV file',
    }
    return create_option(
        "--csv",
        "csv_file",
        type=click.File('rb'),
        default=None,
        **{**defaults, **attrs}
    )


# Providing shortcut param so commands can avoid clash with --format, but
# this option shortcut should really be updated across the board
def opt_file(option_shortcut='-f', **attrs: t.Any):
    defaults = {
        'required': False,
        'help': 'File',
    }
    return create_option(
        option_shortcut,
        "--file",
        "file",
        type=click.File('rb'),
        default=None,
        **{**defaults, **attrs}
    )


def opt_seq_type(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Sequence format',
    }
    return create_option(
        "-t",
        '--type',
        'seq_type',
        type=click.Choice([t.value for t in SeqType]),
        **{**defaults, **attrs}
    )


def opt_output_dir(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'The output directory where files are saved. The directory and '
                'any sub-directories will be created beneath this as needed.',
    }
    return create_option(
        "-out",
        '--outdir',
        'output_dir',
        type=click.Path(exists=False),
        **{**defaults, **attrs}
    )


def opt_tree(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Tree Abbreviation',
    }
    return create_option(
        '--tree',
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_fieldtype(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': f'Metadata field type. Use `{PROG_NAME} fieldtype list` to see '
                'options.'
    }
    return create_option(
        '-ft',
        '--field-type',
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_plottype(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': f'Plot type. Use `{PROG_NAME} plot types` to see options.'
    }
    return create_option(
        '-pt',
        '--plottype',
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_plotspec(**attrs: t.Any):
    defaults = {
        'required': False,
        'help': 'Plot spec. If not provided, or empty, the default spec for the'
                ' plot type will be used.'}
    return create_option(
        '-spec',
        'spec',
        type=click.File('r'),
        **{**defaults, **attrs}
    )


def opt_user_object_id(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'User object ID',
    }
    return create_option(
        '-ui',
        '--user-id',
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_user_identifier(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Username or user global ID',
    }
    return create_option(
        '-u',
        '--user-id',
        'user_id',
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_resource_identifier(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Resource abbreviation or global ID',
    }
    return create_option(
        '-id',
        '--resource-id',
        'resource_id',
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_identifier(option_name='-id', var_name='identifier', **attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Accepts an ID; global ID or an abbreviation',
    }
    return create_option(
        option_name,
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_batch_size(**attrs: t.Any):
    defaults = {
        'required': False,
        'help': 'Batch size for upload/download'
    }
    return create_option(
        '-bs',
        '--batch-size',
        type=click.INT,
        **{**defaults, **attrs}
    )


def opt_is_active(is_update=False, **attrs: t.Any):
    defaults = {
        'help': 'Determines if the entry is active'
    }
    return create_option(
        '--is-active/--not-active',
        type=bool,
        default=None if is_update else True,
        **{**defaults, **attrs}
    )

def opt_is_geo(is_update=False, **attrs: t.Any):
    defaults = {
        'help': 'Determines if the field is a geographic identifier'
    }
    return create_option(
        '--is-geo/--not-geo',
        'geo_field',
        type=bool,
        default=None if is_update else False,
        **{**defaults, **attrs}
    )


def opt_is_trakka_process(**attrs: t.Any):
    defaults = {
        'help': 'Determines if the user is a process'
    }
    return create_option(
        '--is-process/--not-process',
        type=bool,
        required=True,
        **{**defaults, **attrs}
    )


def opt_skip_mutex_force(**attrs: t.Any):
    defaults = {
        'help': 'When able, skip action rather than fail. Cannot be used together with force.'
    }
    return create_option(
        '--skip',
        type=bool,
        is_flag=True,
        mutually_exclusive=["force"],
        cls=MutuallyExclusiveOption,
        **{**defaults, **attrs}
    )


def opt_force_mutex_skip(**attrs: t.Any):
    defaults = {
        'help': 'Forcefully perform action. Cannot be used together with skip.'
    }
    return create_option(
        '--force',
        type=bool,
        is_flag=True,
        mutually_exclusive=["skip"],
        cls=MutuallyExclusiveOption,
        **{**defaults, **attrs}
    )


def opt_is_update(**attrs: t.Any):
    defaults = {
        'help': 'Specify validation mode (as if updating or creating) when '
                'checking data.'
    }
    return create_option(
        '--is-update/--not-update',
        type=bool,
        default=False,
        **{**defaults, **attrs}
    )


def opt_recalc_hash(**attrs: t.Any):
    defaults = {
        'help': 'When comparing server file hashes to local file hashes, '
                'recalculate local file hashes for previously-downloaded '
                'files; do not use cached hashes. This can take a long '
                'time to run. This option may be useful if local files or '
                'cached hash values have been corrupted. If this option is '
                'not specified, cached local hashes will be used for '
                'previously-downloaded files, but hashes will still be '
                'calculated for newly-downloaded files.'
    }
    return create_option(
        '--recalculate-hashes',
        type=bool,
        is_flag=True,
        **{**defaults, **attrs}
    )


def opt_delete_all(**attrs: t.Any):
    defaults = {
        'help': 'Delete active and inactive entities. '
                'By default, only inactive entities are deleted.'
    }
    return create_option(
        '--delete-all',
        type=bool,
        is_flag=True,
        **{**defaults, **attrs}
    )


def opt_blanks_delete(**attrs: t.Any):
    defaults = {
        'help': "Blank cells in the CSV / Excel file will "
                "be treated as a delete command for that cell. By "
                "default, blank cells are ignored."
    }
    return create_option(
        '--blanks-will-delete',
        type=bool,
        is_flag=True,
        default=False,
        **{**defaults, **attrs}
    )


def opt_country(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Country',
    }
    return create_option(
        "--country",
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_state(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'State',
        'default': None,
    }
    return create_option(
        "--state",
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_fieldtype_value(var_name='values', **attrs: t.Any):
    defaults = {
        'required': True,
        'multiple': True,
        'help': 'Allowed value for this categorical field.',
    }
    return create_option(
        '-v',
        '--value',
        var_name,
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_is_multi_valued(is_update: bool = False, var_name = 'is_multi_valued', **attrs: t.Any):
    defaults = {
        'required': True,
        'multiple': False,
        'help': 'Whether a field can have multiple values at once.',
    }
    return create_option(
        '--is-multi-valued/--not-multi-valued',
        var_name,
        type=bool,
        is_flag=True,
        default=None if is_update else False,
        **{**defaults, **attrs}
    )

def opt_resource_type(
        valid_resources: t.Union[t.List[str], None] = None, 
        **attrs: t.Any
):
    if valid_resources is None:
        valid_resources = ALL_RESOURCES
    defaults = {
        'required': True,
        'help': 'Resource type that is the subject of access control. ',
    }
    return create_option(
        '-rt',
        '--resource-type',
        type=click.Choice(valid_resources),
        **{**defaults, **attrs}
    )


def opt_view_type(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'The amount of data to return. Ignored when outputting JSON.',
        'default': COMPACT,
    }
    return create_option(
        '-vt',
        '--view-type',
        type=click.Choice([COMPACT, MORE, FULL]),
        **{**defaults, **attrs}
    )


def opt_privilege_level(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'A privilege level in the permission system. ',
    }
    return create_option(
        '-pv',
        '--privilege-level',
        type=click.Choice([TRAKKA_ADMIN_LEVEL, ADMIN_LEVEL, USER_LEVEL]),
        **{**defaults, **attrs}
    )


def opt_role(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Role name',
    }
    return create_option(
        "-r",
        "--role",
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_group_role(**attrs: t.Any):
    defaults = {
        'required': False,
        'multiple': True,
        'help': 'The group and role to remove from the specified user. Use '
                'comma (,) as a separator. Format is <group>,<role> '
                'Eg. group1,role1',
    }
    return create_option(
        '-gr',
        '--group-role',
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_field_and_source(**attrs: t.Any):
    defaults = {
        'required': True,
        'multiple': True,
        'help': 'The field and source to target for a specified dataset. Use '
                'comma (,) as a separator. Format is <field>,<source>,<hidden>. '
                'Where hidden is optional. '
                'Eg. field1,source1. or field2,source2,hidden '
                'Sources include: both, sample, dataset'
                'Hidden boolean is an optional flag to hide the field in the UI from the beginning',
    }
    return create_option(
        '-fs',
        '--field-source',
        type=click.STRING,
        **{**defaults, **attrs}
    )

def opt_field_source(**attrs: t.Any):
    defaults = {
        'required': False,
        'default': None,
        'help': 'New source for the field. '
                'Sources include: both, sample, dataset. '
                'Omit to leave the source unchanged.',
    }
    return create_option(
        '-s',
        '--source',
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_field_hidden(**attrs: t.Any):
    defaults = {
        'required': False,
        'default': None,
        'help': 'Set whether the field is hidden or visible in the UI. '
                'Omit to leave the setting unchanged.',
    }
    return create_option(
        '--hidden/--visible',
        **{**defaults, **attrs}
    )

def opt_show_disabled(**attrs: t.Any):
    defaults = {
        'help': 'Shows or hides disabled entities [default: --hide-disabled]'
    }
    return create_option(
        '--show-disabled/--hide-disabled',
        type=bool,
        default=False,
        **{**defaults, **attrs}
    )


def opt_merge_algorithm(**attrs: t.Any):
    def map_merge_algo(_ctx, _param, value):
        if value is None:
            return None
        algos = {'show-all': 'ShowAll', 'override': 'Override'}
        if value not in algos.keys():
            raise click.BadParameter(f'Invalid merge algorithm: {value}')
        return algos[value]

    defaults = {
        'help': 'Merge algorithm used to generate views for the sample table.',
        'type': click.Choice(['show-all', 'override']),
        'callback': map_merge_algo,
        'required': False,
        'default': 'override'
    }
    return create_option(
        '--merge-algorithm',
        '-ma',
        'merge_algo',
        **{**defaults, **attrs}
    )


def opt_tree_version_id(**attrs: t.Any):
    defaults = {
        'required': True,
        'help': 'Tree Version ID',
    }
    return create_option(
        '--tree-version-id',
        type=click.INT,
        **{**defaults, **attrs}
    )



def opt_server_username(**attrs: t.Any):
    defaults = {
        'required': False,
        'help': 'Analysis Server Username',
    }
    return create_option(
        "--server-username",
        type=click.STRING,
        **{**defaults, **attrs}
    )


def opt_user_no_dl_quota(**attrs: t.Any):
    defaults = {
        'help': 'Used to disable download quotas for a user'
    }
    return create_option(
        '--no-download-quota/--has-download-quota',
        'no_download_quota',
        type=bool,
        required=False,
        **{**defaults, **attrs}
    )


def opt_user_monthly_dl_quota_bytes(**attrs: t.Any):
    defaults = {
        'help': 'Sets the monthly download quota for a user'
    }
    return create_option(
        '--download-quota',
        type=int,
        required=False,
        default=None,
        **{**defaults, **attrs}
    )

def opt_status(**attrs: t.Any):
    defaults = {
        "help": "Sets the current status of the project"
    }
    return create_option(
        "--status", "-st",
        type=click.Choice([OPEN, CLOSED]),
        required=False,
        default=None,
        **{**defaults, **attrs}
    )

def opt_watermark_trees(**attrs: t.Any):
    defaults = {
        "help": "When enabled, trees exported from this project will "
        "have a watermark applied to them",
        "default": False,
    }
    return create_option(
        "--watermark-trees/--no-watermark-trees",
        type=bool,
        is_flag=True,
        required=False,
        **{**defaults, **attrs}
    )

def opt_announcement_subject(**attrs: t.Any):
    defaults = {
        "help": "The subject header on the announcement",
    }
    return create_option(
        '--subject', "-s",
        type=click.STRING,
        required=True,
        default=None,
        **{**defaults, **attrs}
    )

def opt_announcement_body(**attrs: t.Any):
    defaults = {
        "help": "The body content of the announcement",
    }
    return create_option(
        '--body', "-b",
        type=click.STRING,
        required=True,
        default=None,
        **{**defaults, **attrs}
    )
