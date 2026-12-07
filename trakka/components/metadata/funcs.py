from typing import List, Union

from pathlib import Path
from io import BufferedReader, StringIO
import codecs

from loguru import logger
import pandas as pd

from trakka.utils.helpers.output import call_get_and_print
from trakka.utils.misc import logger_wraps
from trakka.utils.api import api_post_multipart
from trakka.utils.paths import SUBMISSION_PATH, TENANT_PATH
from trakka.utils.privilege import ORG_RESOURCE, PROJECT_RESOURCE, TENANT_RESOURCE

SUBMISSION_UPLOAD = 'UploadSubmissions'
SUBMISSION_UPLOAD_APPEND = 'UploadSubmissions?appendMode=True'
SUBMISSION_VALIDATE = 'ValidateSubmissions'
SUBMISSION_VALIDATE_APPEND = 'ValidateSubmissions?appendMode=True'
DELETE_ON_BLANK_PARAM = 'deleteOnBlank=True'

METADATA_BY_FIELD_PATH = 'by-field'

OWNER_ORG_HEADER = 'X-Metadata-Owner-Org-Abbrev'
SHARED_PROJECTS_HEADER = 'X-Metadata-Shared-Projects-Abbrev'

@logger_wraps()
def add_metadata(
        file: BufferedReader,
        owner_org: str,
        shared_projects: List[str],
        proforma_abbrev: str,
        blanks_will_delete: bool,
        batch_size: int,
):
    path = "/".join([SUBMISSION_PATH, SUBMISSION_UPLOAD])
    if blanks_will_delete:
        path = f"{path}?{DELETE_ON_BLANK_PARAM}"
    _call_batched_submission(
        path, 
        file, 
        owner_org, 
        shared_projects, 
        proforma_abbrev, 
        batch_size)


@logger_wraps()
def append_metadata(
        file: BufferedReader,
        owner_org: str,
        shared_projects: List[str],
        proforma_abbrev: str,
        blanks_will_delete: bool,
        batch_size: int,
):
    path = "/".join([SUBMISSION_PATH, SUBMISSION_UPLOAD_APPEND])
    
    if blanks_will_delete:
        path = f"{path}&{DELETE_ON_BLANK_PARAM}"
        
    _call_batched_submission(
        path, 
        file, 
        owner_org, 
        shared_projects, 
        proforma_abbrev, 
        batch_size)


@logger_wraps()
def validate_metadata(
        file: BufferedReader,
        owner_org: str,
        proforma_abbrev: str,
        is_append: bool,
        batch_size: int,
):
    path = SUBMISSION_VALIDATE_APPEND if is_append else SUBMISSION_VALIDATE
    path = "/".join([SUBMISSION_PATH, path])
    _call_batched_submission(path, file, owner_org, [], proforma_abbrev, batch_size)


def _call_batched_submission(
        path: str,
        file: BufferedReader,
        owner_org: str,
        shared_projects: List[str],
        proforma_abbrev: str,
        batch_size: int,
):    
    if batch_size < 1:
        _call_submission(path, file, owner_org, shared_projects, proforma_abbrev)
        return
    
    filepath = Path(file.name)
    # pylint: disable=C0103
    if filepath.suffix == '.csv':
        df = pd.read_csv(file, dtype=str, index_col=False, keep_default_na=False, na_values='')

    elif filepath.suffix == '.xlsx':
        # Batching not currently supported, just upload the original file
        _call_submission(path, file, owner_org, shared_projects, proforma_abbrev)
        return
    
    if filepath.suffix != '.csv':
        raise ValueError('File must be .csv or .xlsx')
    
    # pylint: disable=possibly-used-before-assignment
    num_rows = df.shape[0]
    if num_rows <= batch_size:
        # Just upload the original file
        file.seek(0)
        _call_submission(path, file, owner_org, shared_projects, proforma_abbrev)
        return
    
    logger.info(f"Uploading {num_rows} rows in batches of {batch_size}")
    encode = codecs.getwriter('utf-8')
    for index in range(0, num_rows, batch_size):
        logger.info(f"Uploading rows {index}-{index+batch_size-1}")
        chunk = df.iloc[index:index+batch_size, :]
        buffer = StringIO()
        buffer.name = f"{filepath.stem}_batch_rows{index}-{index+batch_size-1}.csv"
        chunk.to_csv(buffer, index=False)
        _call_submission(path, encode(buffer), owner_org, shared_projects, proforma_abbrev)
        
    logger.info("Batched upload complete")


def _call_submission(
        path: str,
        file: BufferedReader,
        owner_org: str,
        shared_projects: List[str],
        proforma_abbrev: str,
):
    headers = {OWNER_ORG_HEADER: owner_org,}
    if shared_projects:
        headers[SHARED_PROJECTS_HEADER] = ",".join(shared_projects)

    api_post_multipart(
        path=path,
        data={
            'proforma-abbrev': proforma_abbrev,
        },
        files={'file': (file.name, file)},
        custom_headers=headers
    )


def get_metadata(
    field_names: List[str],
    resource_type: str,
    resource_id: Union[str, None],
    show_disabled: bool,
    out_format: str,
):
    params = {}
    if not field_names:
        raise ValueError("At least one field is required")
    if resource_type == TENANT_RESOURCE and resource_id is not None:
        raise ValueError("Cannot pass a resource ID if resource is System")
    if resource_type in [ORG_RESOURCE, PROJECT_RESOURCE] and resource_id is None:
        raise ValueError("Must pass a resource ID if resource is Organisation or Project")
    if resource_type == ORG_RESOURCE:
        params["org"] = resource_id
    if resource_type == PROJECT_RESOURCE:
        params["project"] = resource_id

    params["fields"] = list(field_names)
    params["includeall"] = show_disabled
    
    call_get_and_print(
        f'{TENANT_PATH}/Metadata',
        out_format,
        params=params,
    )
