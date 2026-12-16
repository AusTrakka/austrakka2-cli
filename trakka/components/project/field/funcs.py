from typing import List
from loguru import logger

from trakka.utils.api import api_patch, api_get, api_post, api_delete
from trakka.utils.misc import logger_wraps
from trakka.utils.output import print_dict
from trakka.utils.paths import PROJECT_PATH


# pylint: disable=duplicate-code
def short_to_long(source: str) -> str:
    source_dict = {
        'both': 'Source From Both',
        'sample': 'Source From Sample Record',
        'dataset': 'Source From Dataset',
    }
    if source not in source_dict:
        raise ValueError(f"Invalid source: {source}")
    return source_dict[source]


@logger_wraps()
def add_field_project(abbrev: str, field_names: List[str]):
    field_name_objs = {"fieldAndSourceDTOs": []}
    for field_name in field_names:
        field_name_split = field_name.split(',')

        if len(field_name_split) not in [2, 3]:
            raise ValueError(f"Invalid field name / source: {field_name}. "
                             f"Expecting 'field_name,source' format."
                             f"Or 'field_name,source,hidden_boolean' format.")

        # check if a third value is provided and if it is make sure it's the switch 'hidden'
        if len(field_name_split) == 3:
            if field_name_split[2].lower() != 'hidden':
                raise ValueError(f"Invalid hidden value: {field_name_split[2]}. "
                                 f"Expecting flag 'hidden' if field is not to be visible.")

        field_name_objs["fieldAndSourceDTOs"].append({
            "fieldName": field_name_split[0],
            "restrictionName": short_to_long(field_name_split[1]),
            "hidden": len(field_name_split) == 3
        })

    # Replace 'abbrev' with your actual value
    return api_post(
        path=f'{PROJECT_PATH}/add-project-field/{abbrev}',
        data=field_name_objs
    )


@logger_wraps()
def update_field_project(abbrev: str, field_name: str, source: str, hidden: bool):
    if not source and hidden is None:
        raise ValueError("Source and Hidden cannot both be empty")

    data = {"fieldName": field_name}
    if source:
        data["restrictionName"] = short_to_long(source)

    if hidden is not None:
        data["hidden"] = hidden

    return api_patch(
        path=f'{PROJECT_PATH}/update-project-field/{abbrev}',
        data=[data]
    )

@logger_wraps()
def get_project_field_list(
        abbrev: str,
        out_format: str):
    path = "/".join([PROJECT_PATH, abbrev, 'project-field-list'])
    response = api_get(path)
    data = response['data'] if ('data' in response) else response
    if not data:
        logger.info("No Project Fields available")
        return

    print_dict(
        data,
        out_format,
    )


@logger_wraps()
def remove_project_field(abbrev: str, field_names: List[str]):

    return api_delete(
        path=f'{PROJECT_PATH}/remove-project-field/{abbrev}',
        data=field_names
    )
