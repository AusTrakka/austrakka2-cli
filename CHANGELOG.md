# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog],
and this project adheres to [Semantic Versioning].

## [0.97.2] - 2026-12-22

### Fixed
- Issue where `seq get` would require unnecessary scopes.

## [0.97.1] - 2026-12-21

### Added
- `--system` to `seq list`.

## [0.97.0] - 2026-12-16

### Added
- `announcement create`.
- `dashboard project delete`.
- `project field update`.
- `tree rename`.
- `--is-multi-valued/--not-multi-valued` to `field [add|update]`.

### Removed
- `project dataset async-add`.
- `project dataset track-upload`.
- `project metadata list`.
- `project dataset get-v2`. Functionality merged into `project dataset get`.
- `org metadata get-v2`. Functionality merged into `org metadata get`.
- `project metadata get-v2`. Functionality merged into `project metadata get`.
- `-p/--project` and `--is-active/--not-active` from `plot update`.

## [0.96.3] - 2026-12-09

### Added
- `seq list` and `seq get` commands can now take a `--file` option to specify a list of Seq_IDs.

## [0.96.2] - 2026-12-04

### Added
- `metadata get`.

## [0.96.1] - 2026-12-02

### Added
- `project dataset get`.
- `project dataset get-v2` (experimental).

## [0.96.0] - 2026-12-01

### Added
- Admin commands `admin rlog [enable|disable]`.
- `org metadata get-v2` (experimental).
- `project metadata get-v2` (experimental).
- `project field [update|add-value|remove-value|list]`.

### Changed
- `project show` displays an object of proforma details. For a table of fields use `project field list`.
- `project field-class` -> `project field update`.

## [0.95.0] - 2026-11-17

### Removed
- `-ct/--client-type` from `project [add|update]`.

## [0.94.0] - 2026-11-10

### Added
- `-vt/--view-type` to `iam privilege list`.
- `iam role show`.
- `--event-status` to `log list`.
- `org [enable|disable]`.
- `tree version get`.

### Changed
- `-id` -> `-id/--resource-id` for `iam privilege list`.

### Removed
- `[--is-active|--not-active]` from `org update`. Use `org [enable|disable]` instead.

## [0.93.1] - 2026-11-04

### Fixed
- Fixed issue where uploading sequences with the `--skip` option could result in an error message
and error code, and only the first row of the CSV file being processed.

## [0.93.0] - 2026-10-26

### Added
- `sample show-details`.
- `proforma privilege [assign|list|list-by-role|list-by-user|unassign]`.
- `proforma [org|project] list`.

### Changed
- `sample groups` -> `sample projects`.
- `-g/--group-name` -> `[-o/--org|-p/--project]` for `seq [get|list]` and `seq sync get`.
- `-o/--outdir` -> `-out/--outdir` for `seq get` and `seq sync get`.
- `proforma [share|unshare]` -> `proforma [org|project] [share|unshare]`.

### Removed
- `-g/--group-name` from `sample [share|unshare]`.
- `proforma list-groups`.

## [0.92.3] - 2026-10-08

### Added
- `iam privilege list` to list privileges across all resources.

### Changed
- `iam privilege [*]` has moved to `privilege [*]`.
- `auth user` no longer requires `--tenant-id`, `--client-id` and `--app-uri`.
- `auth process` no longer requires `--tenant-id`` and `--app-uri`.

## [0.92.2] - 2026-09-30

### Fixed
- Revert code features dependent on Python 3.10 until this is an explicit dependency.

## [0.92.1] - 2026-09-22

### Added
- `[--show-disabled|--hide-disabled]` options to `[project|org] list`.

### Fixed
- Issues running `project document update`.

## [0.92.0] - 2026-09-08

### Removed
- `-ogr/--owner-group-roles` option from `user add`. Use `org privilege assign` to assign directly against the organisation instead.

## [0.91.0] - 2026-08-11

### Added
- `project org [add|list|remove]`.
- `[--watermark-trees|--no-watermark-trees]` to `project [add|update]`.

### Changed
- `-ct/--client-type` is no longer required for `project add`.

### Fixed
- `[--is-process|--not-process]` did not function in `user update`.

## [0.90.0] - 2026-07-28

### Added
- `proforma field-class` command to update a proforma field class.
- `admin user update-object-id` command to update a user's object id.

## [0.89.1] - 2026-07-21

### Added
- `--status` to `project update`.

## [0.89.0] - 2026-07-14

### Added
- `proforma rm-attach` command to remove attached proforma templates.
- `--status` parameter to update project status in `project update`.

### Changed
- `group field [add|remove|list]` -> `org field [add|remove|list]`. Now operates on an organisation rather than a group.
- `metadata list` -> `org metadata get`. Now operates on an organisation rather than a group.
- Clean up contig name generated fasta file for `seq sync` command.
- `--type` -> `--label` for `project [add|update]`.

### Removed
- `project set-type`. This can be set using `project [add|update]`.
- `[--is-active|--not-active]` from `project update`: use `project [enable|disable]` instead. 

### Fixed
- Fixed displaying of columns for `field list` using `--view-type more`.

## [0.88.1] - 2026-06-19

### Added
- The `proforma share` command can now take a `--project` parameter to share a proforma with a project, as an
alternative to using the `--group-name` parameter to share with the project group. This syntax is more consistent with
other commands and will be used in the future. The `--group-name` parameter is still supported in this release.

## [0.88.0] - 2026-06-17

## Changed
- `user move-org` is now `user transfer`.
- `sample chown` is now `sample transfer`, with parameters consistent with `user transfer`.

## [0.87.1] - 2026-06-16

### Changed
- Reverted renaming of provision commands.

## [0.87.0] - 2026-06-15

### Changed
- Obsolete project provision commands removed.
- Will not warn about out-of-date CLI version if the user is targeting a non-rolling Trakka instance.

## [0.86.0] - 2026-06-01

### Changed
- Update to match change to the API. This is a backwards-incompatible change which requires a CLI version update. 
This specifically affects the `project tree add` command.

## [0.85.0] - 2026-05-20

### Added 
- `project document [add|disable|download|enable|list|list-all|update]` commands.
- `user move-org` command.

## [0.84.1] - 2026-05-04

### Changed
- `sample chown` is no longer an admin-only command.

## [0.84.0] - 2026-04-21

### Removed
- `-rt/--record-type` and `-id` options from `iam privilege`; for non-system privileges use `[org|project] privilege`. 
- `-rt/--record-type` and `-id` options from `log`; for non-system logs use `[org|project] log`. 

## [0.83.1] - 2026-04-20

### Changed
- Improved performance of `admin rlog regen-bulk` command.

## [0.83.0] - 2026-04-14

### Added
- `admin rlog regen-bulk` command.
- `project privilege [assign|list|list-by-user|list-by-role|unassign]` commands.

### Changed
- `admin rlog regenerate` -> `admin rlog regen`.
- `[-ui|--user-id]` -> `-id` for `group role [add|remove]`.
- `[-ui|--user-id]` -> `--user-id` for `iam privilege [list-by-user|assign|unassign]`.
- `[-ui|--user-id]` -> `-id` for `user [update|enable|disable]`.

### Fixed
- Issues with pipe characters in FASTA file headers for `seq add`.

## [0.82.2] - 2026-03-30

### Fixed
- `user list --show-disabled` now works as expected.

## [0.82.1] - 2026-03-24

### Fixed
- Issues running queue related commands.

## [0.82.0] - 2026-03-23

### Added
- `admin message [metrics|list|show]`.
- `admin message feedback [delete|list|show]`.
- `user rename`.

### Changed
- `user add` now requires `--username`.
- `--queue-name` has been renamed to `--queue` for `trakka admin message dl [show|list|delete|resend]`.

## [0.81.0] - 2026-03-11

### Added
- Filtering options to `[org|proforma|project] log list` commands.
- Filtering options to `admin rlog list` commands.

### Changed

- `iam role definition add` -> `iam role scope add`.
- `iam role definition remove` -> `iam role scope remove`.

### Removed

- `iam role definition list`. 

## [0.80.1] - 2026-02-24

### Changed
- `seq sync get` now has `--reset` enabled by default.

## [0.80.0] - 2026-02-23

### Added
- Added a top-level `--timezone` option, which can be used to set the default timezone for datetime
display and parsing. This defaults to the local timezone if not set.
- Better formatting for displayed datetimes, incluing default timezone conversion.
- Admin-only commands added to interact with raw log entries.

### Changed

- The `proforma generate` command for admins has been improved: Type Dictionary values will be sorted, and range 
validation will be used for Excel validation of these values. This allows for Excel-level validation of variables with
over 256 allowed values.

### Fixed

- Fixed issue where the `seq sync get` command would not always return a non-zero exit code on failure.

## [0.79.0] - 2026-02-09

### Added

- `project [disable|enable]` commands.

### Changed
- `proforma add-version` accepts abbreviation.
- `-gid` options are now `-id` and accept either a GUID or abbreviation for an entity.
- `[-vt|--view-type]` is ignored for `[-f|--format] [json|html]`.

### Fixed
- Issue where `[-f|--format] [json|html]` would flatten one level of the returned entity.

## [0.78.0] - 2026-01-28

### Added

- `--view-type` option to `log list`.

### Removed

- `project settings` command. Settings are now displayed via `project list`. 

## [0.77.0] - 2025-12-18

### Added

- `log list` for viewing platform logs.
- `org log list` for viewing organisation logs.
- `proforma log list` for viewing proforma logs.
- `project log list` for viewing project logs.
- `user log list` for viewing user logs.

## [0.76.1] - 2025-12-02

### Fixed

- Error messages were not displayed for failed `seq get` commands.

## [0.76.0] - 2025-11-24

### Removed
- `iam tenant` commands have been removed. Use `iam privilege` instead.

### Changed
- `iam privilege` operates on global privileges by default; `--record-type` and `--global-id` can be specified otherwise.
- `-rguid, --record-global-id` option for `iam privilege` commands has been changed to `-gid, --global-id`.
- `iam role definition get` has been moved to `iam role definition list`.
- `--scope-access-def-global-id` option for `iam role definition remove` command has been changed to `-gid, --global-id`.
- `-art, --allowed-record-types` option for `iam role add` command has been changed to `-rt, --record-type`.
- `-rguid, --record-global-id` option for `org privilege` commands has been changed to `-gid, --global-id`.
- `iam privilege list-by-role` now accepts `-gid, --global-id` rather than a positonal argument.
- `iam privilege list-by-user` now accepts `-gid, --global-id` rather than a positonal argument.
- `org privilege list-by-role` now accepts `-gid, --global-id` rather than a positonal argument.
- `org privilege list-by-user` now accepts `-gid, --global-id` rather than a positonal argument.
- Updated the `trakka proforma list` command to accept the `-vt`/`--view-type` option, which determines the verbosity of the output.  
  Possible values for `-vt` are:
    - `compact`: Displays minimal columns.
    - `more`: Displays additional columns.
    - `full`: Displays all available columns.

## [0.75.0] - 2025-11-05

### Changed
- `sample [share|unshare]` can now take the project abbrev instead of group name as shorthand.
- `sample [chown|share|unshare|disable|enable]` can now either accept multiple `--seq-id` flags, or `--file` with a file containing a list of samples.

## [0.74.0] - 2025-10-19

### Added
- The sample share and sample unshare commands can now take a `--file option`, with a file containing a list of Seq_IDs,
as an alternative to specifying multiple `--seq-id/-s` options.
- Admins can now set the new user position property via the CLI.
- Admins can now manage system message queues via the CLI.

### Changed
- The metadata add, update, and validate commands now take an `--owner` parameter to specify data ownership. 
The metadata add and update commands additionally take optional `--project` parameters to specify sharing
settings. The Owner_group and Shared_group columns in the uploaded file are no longer required and will be ignored.
- The short form for the `--proforma` parameter is now `-pf`, not `-p`, to avoid confusion with `--project`.
- The seq add commands now take an `--owner` parameter to specify data ownership, and optional `--project` parameters 
to specify sharing settings for any newly created sample records. The seq add commands will only create sample records 
if the `--create` flag is set.
- The chown command for changing sample ownership is now `sample chown`, not `org chown`.


## [0.73.2] - 2025-10-08

### Added
- Adds admin support for deleting dynamically-created roles
- Adds admin support for setting the geoField property on metadata fields

### Changed
- The Seq_ID field will not be automatically added to new proforma versions; users must explicitly add it.

### Fixed
- When adding a new proforma version, a better error message is shown if `--remove-field` is used without `--inherit`.

## [0.73.1] - 2025-08-27

### Added
- The `proforma add-version` command now supports `--inherit` and `--remove-field` options to inherit fields from the current version, and specify only changed fields.

## [0.73.0] - 2025-08-20
### Added
- Added `proforma add-version` to create new Proforma versions with an updated set of fields.

### Changed
- `proforma update` can now only update a Proforma name or description.

## [0.72.0] - 2025-08-12
### Changed
- Added download quota options to `user add` and `user update`.

## [0.71.3] - 2025-07-21
### Fixed
- Fixed issue in changing project merge algorithm

## [0.71.2] - 2025-06-19
### Added
- Command `chown` added to change sample ownership to another organisation
- The `field add` and `field update` commands can now set the `examples` property on metadata fields

## [0.71.1] - 2025-05-20
### Fixed
- Fixed issue with `project update` not correctly setting `--merge-algorithm`.

## [0.71.0] - 2025-05-20
### Changed
- The admin-facing `project add` and `project update` commands now take a `-ma` option to specify the merge algorithm.
- The merge algorithm and client type parameters are now mandatory for `project add`.
    
### Fixed
- The admin-facing `field update` command has been fixed; failed due to a server-side change.

## [0.70.1]
### Changed
- Some internal changes to how the `tree` command works.

## [0.70.0]
### Added
- `--client-type` option for `project add` and `project update`.

### Removed
- Removed `--abbrev` flag from `project update` command.
- Removed `analysis definition` commands.

### Changed
- `analysis [add|disable|enable|list|update]` have been moved to `tree [add|disable|enable|list|update]`.
- `tree [add|disable|enable|list]` have been moved to `tree version [add|disable|enable|list]`.

## [0.69.0]
### Removed
- Removed `--abbrev` flag from `project update` command.

## [0.68.3]
### Removed
- Incorrect deprecation notice when checking for new CLI versions.

## [0.68.2]
### Fixed
- Issues with deployment pipeline.

## [0.68.1]
### Changed 
- Field Source is now listed as a column in the `project field list` command.
- `user add` command: `--is-austrakka-process` and `--not-austrakka-process` flags have been renamed to `--is-process` and `--not-process` respectively.

## [0.68.0]
### Added
- Introduced the `set-type` command to the `project` command group.

### Changed
- Updated the `project update` command to accept the project type parameter `-t`/`--type`.  
- Updated the `trakka project list` command to accept the `-vt`/`--view-type` option, which determines the verbosity of the output.  
  Possible values for `-vt` are:
    - `compact`: Displays minimal columns.
    - `more`: Displays additional columns.
    - `full`: Displays all available columns.

## [0.67.1]
### Changed
- Optional `--owner` and `--share` flags have been added to all `seq add` commands. These flags may be specified 
to upload sequences where the Seq_ID does not already have a corresponding record in the database. New records will
be created with the specified owner and sharing settings. If these flags are used, a prior minimal proforma upload 
is not required.
- The `project list` command now supports the `-vt` flag to control the verbosity of the output.
- Better installation instructions, particularly for Windows users.

## [0.67.0]
### Fixed
- The user's GUID is now used for privilege assignment commands.

## [0.66.0]
### Changed
- The `--sample-id` parameter has been renamed in all relevant commands to `--seq-id`. The short form `-s` remains unchanged.

### Removed
- The `seq sync migrate` command has been removed. This command was used to migrate synced data from the older format and is no longer needed.

## [0.65.0]
### Changed
- Project dashboard commands now take a project abbreviation as an argument, rather than a project ID. 
This update corresponds to a change in the Trakka API.
- Removed unused commands and parameters concerning dashboard widgets. The `project get-dashboard` command 
now shows the currently-assigned dashboard for a project.

## [0.64.2] - 2024-10-16
### Fixed
- Fixed module import error in `org privilege` command and a discovered bug in `org privilege unassign` command.

## [0.64.1] - 2024-10-03
### Fixed
- Hotfix - disabled breaking code from recent deployment.

## [0.64.0] - 2024-10-03
### Changed
- `field` commands now utilises the new permission endpoints.

### Fixed
- Fixed generation of proformas when the NNDSS column is included

## [0.63.0] - 2024-09-30
### Added
- `sample purge` command to completely remove a sample from the system.

## [0.62.0] - 2024-09-09
### Added
- `field add` and `field update` commands now support the `hidden` property,
    which can be used to hide fields by default in the table view. This is an optional property.

## [0.61.0] - 2024-09-05
### Changed
- `seq add` commands now sends a hash of the file to the server for verification, rather than checking it after upload.

## [0.60.0] - 2024-08-29
### Added
- `iam` Permission V2 commands for managing user privileges with role-based access control (RBAC).
- Initial coverage of RBAC is limited but will be expanded in future releases.

## [0.59.0] - 2024-08-16
### Added
- `sample show` command.
- Added `--is-private/--not-private` to `field [add|update]`.

### Changed
- Replaced `--colour-nodes` with `--viz/--no-viz` in `field [add|update]`.

## [0.58.3] - 2024-08-09
### Fixed
- Fixed `sync get` command to correctly handle numeric sequence IDs.

## [0.58.2] - 2024-08-07
### Added
- Can now set analysis server username in `user` commands.

## [0.58.1] - 2024-08-05

### Fixed
- Integer metadata fields will now be correctly rendered as integers, rather than floats, in downloaded metadata
- Some missing command descriptions have been added to the CLI help
- Fixed FutureWarnings that were appearing with newer versions of Pandas

### Changed
- The `sample listgroups` command is now `sample list-groups`, to be consistent with other commands
- When creating an analysis with `analysis add`, it is no longer necessary to specify `--definition upload`

## [0.58.0] - 2024-07-22

### Fixed
- Initialising of `seq sync get` manifest file for empty list of sequences

### Changed
- Improvements to auto-generation of proforma template
- Allow CLI version check to be skipped

### Added
- Added commands to disable and enable fields

## [0.57.1] - 2024-07-08

### Fixed
- Revert semver dependency to fix runtime error

## [0.57.0] - 2024-07-08

### Changed
- Several changes have been made to support more types of sequence data (see below). 
These changes involve backwards-incompatible changes to syntax. Sequence data types are now:
  - fastq-ill-pe - paired-end Illuminq FASTQ data (previously called fastq)
  - fastq-ill-se - single-end Illumina FASTQ data
  - fastq-ont - Oxford Nanopore FASTQ data
  - fasta-asm - FASTA assembly, may be multi-contig
  - fasta-cns - single-contig consensus FASTA sequence (previously called fasta)
- The `seq add` command has been updated to support more types of sequence data. 
 The syntax for uploading single-contig consensus sequences is now `trakka seq add fasta-cns seqs.fasta`. 
 The syntax for uploading other types of sequence data is now `trakka seq add <seqtype> files.csv`.
- The `seq sync get` and `seq get` commands have been updated to support more types of sequence data. 
It is now possible to sync multiple types of sequence data from the same group or project to the same output directory.
Sequences will now be downloaded to a subdirectory specific to the sequence type, i.e. <seq_id>/<seqtype>/<file> .
Each sequence type will have a separate state and manifest file. 
In the case of fasta-cns data, the aggregated sequence file, previously named all.fasta, is now named consensus.fasta .
- It is now possible to list sequences by sample with the `seq list` command, using a `-s` parameter.
- The admin `seq purge` command now requires a `-t` parameter to specify the sequence type.

## [0.56.0] - 2024-06-12

### Changed
- Changed `field update` command to use PATCH instead of PUT, inline with a server change.

## [0.55.0] - 2024-06-11

### Changed
- Changed `user update` command to no longer modify the user's roles.

### Fixed
- Fixed crash in `project field add` command.

## [0.54.0] - 2024-05-28

### Added
- New `proforma generate` command to generate an XLSX proforma draft.

### Fixed
- Removed redundant retries for `Not Found: 404` or `Conflict: 409` responses.

### Changed
- `project metadata get` now outputs to stdout rather than writing to a file.
- `project metadata get` and `metadata get` now default to CSV output.
- Improved the way `field list` outputs valid values.

## [0.53.2] - 2024-05-10

### Changed
- Tree commands are no longer hidden by default
- Admin-only project provision commands are now hidden by default

## [0.53.1] - 2024-05-10

### Added
- `analysis disable` and `analysis enable` commands added;
- `analysis list` can now optionally show disabled analyses

## [0.53.0] - 2024-05-01
### Changed
- `seq purge` by default purges only inactive sequences for a given sample.
- `seq purge --delete-all` will purge all sequences for a given sample.
- These commands are available to admins only.

### Added
- Replaced `group assign` command with `group role add`, `group role remove`, and `group role list` commands.

## [0.52.3] - 2024-04-23
### Changed
- `plot update` no longer requires the `name` parameter.

## [0.52.2] - 2024-04-12
### Changed
- `group.id` has been renamed to `group.groupId` in `user list`.

## [0.52.1] - 2024-04-12
### Fixed
- Issue with `nndss` fields on `field add` and `field update`.

## [0.52.0] - 2024-04-11
### Added
- Added `description` and `nndss` fields to `field add` and `field update`.

### Changed
- `project dataset add` always displays job feedback regardless of job status.

### Added
- Added `project settings` command to view project settings, including current merge algorithm.

## [0.51.1] - 2024-03-18

### Added
- Added `project settings` command to view project settings, including current merge algorithm.

### Changed
- The `project proforma show` command now displays the allowed values for categorical fields.

## [0.51.0] - 2024-02-20
### Changed
- Minor changes to syntax of project field, provision, and dataset commands; project abbreviation is a positional argument.
- The `project set-merge` command now takes in short-form strings for field source: sample, dataset, both.
- The `project dataset add` command will now retreive and print the details of validation or other errors if there is an error during dataset upload or processing.

## [0.50.1] - 2024-02-14
### Added
- Added new commands to support the concept of Project Metadata.
- Added `project metadata` commands.
- Added `project field` commands.
- Added `project provision` commands.
- Added `project dataset` commands.

## [0.40.0] - 2024-02-09
### Changed
- Disabled httpx client timeout to support large file upload.

## [0.39.1] - 2023-12-05
### Changed
- Minor change to optimise the Finalisation stage of the `seq sync` command.

## [0.39.0] - 2023-11-28
### Fixed
- Unauthorised responses are correctly displayed.
- `40x` responses return an exit code of `1`.

## [0.38.0] - 2023-11-23
### Changed
- The `metadata append` command has been renamed to `metadata update`. Options 
`--is-append/--not-append` have been renamed to `--is-update/--not-update`.

## [0.37.1] - 2023-11-22
### Changed
- Fixed bug in `sync get` command where re-running the "finalise" step doesn't recognise previously "Done" checks.

## [0.37.0] - 2023-11-20
### Changed
- `analysis list` now requires a `--project`.

## [0.36.0] - 2023-11-07
### Added
- `sample groups` command.

### Changed
- `user add` and `user update` to handle Trakka process accounts.

## [0.35.1] - 2023-09-18
### Changed
- The `seq get` command will now accept `-s` flags to download sequences by Seq_ID.

## [0.35.0] - 2023-09-06
### Changed
- `seq add` commands will now provide a summary at the end of a bulk upload, including the number of sequences uploaded, and which sequences failed upload.
- Sequence list and download commands no longer take the deprecated --sub-query-type flag. 
A CLI update to this version will be required to support download from the updated Trakka server.

### Fixed
- `proforma attach` command options --file-path and --n-previous are now correctly mutually exclusive

## [0.34.0] - 2023-08-30
### Added
- `seq purge` command for admins only.
- `proforma attach` command for admins to attach xlsx templates to a given proforma.

## [0.33.0] - 2023-08-07
### Added
- `project update` command.

### Security
- Removed unused dependencies.

## [0.32.5] - 2023-07-31
### Changed
- Performance improvements for `seq sync get`

### Fixed
- Fixed bug in `seq sync get` where some deleted files were not being moved to .trash

## [0.32.4] - 2023-07-26
- `seq sync get` performance improvement and minor bug fixes.

## [0.32.3] - 2023-07-22
- Added FASTA concatenation functionality to `seq sync get`

## [0.32.2] - 2023-07-21
- Added batch size option and default CSV batching for `metadata add`

## [0.32.1] - 2023-07-19
### Changed
- Added batch size option for `seq sync get` to optimise saving of state.
- Allow metadata list command to take field names
- Refactor of process auth

## [0.32.0] - 2023-07-17
### Changed
- `seq sync get` with options to use cached hashes.
- `metadata add` will ignore blank cells by default. Previous default behaviour was to delete the cell content.

## [0.31.0] - 2023-07-10
### Changed
- Changed `seq add` to accept --skip and --force for dealing with samples which already have sequences.

## [0.30.2] - 2023-07-07
### Changed
- Updated installation and usage instructions.

## [0.30.1] - 2023-07-03
### Changed
- Upgraded package dependencies.

## [0.30.0] - 2023-06-29
### Added
- `seq sync get` to support hash-based download of sequences. Resume on failure, repair drifted files, and soft-purge files no longer shared with the project.

## [0.29.1] - 2023-05-25
### Changed
- `seq get` and `seq list` accepts optional flag to get sequences by IsActive flag rather than most recent.

## [0.29.0] - 2023-05-14
### Changed
- `seq add` now split into subcommands `seq add fastq` and `seq add fasta`, intended for Illumina FASTQ and single-contig FASTA consensus sequences respectively
- `seq add` commands now carry out a hash check to ensure correctness of upload
- `seq add fasta` requires only a FASTA file as input; FASTA IDs must match known Seq_IDs
- `seq add fasta` now uploads sequences individually to separate Seq_IDs

### Added
- plot subcommands
- Parameter `project add --org` parameter to specify requesting org for a project

## [0.28.1] - 2023-05-03
### Changed
- seq add -t fastq command now verifies file hashes after upload, comparing server hash with the local file.

## [0.28.0] - 2023-05-01
### Added
- Metadata list command.

### Removed
- seq list -a option
- seq get -a option

### Changed
- Upgraded some cryptography dependency to 39.0.1

## [0.27.3] - 2023-04-14
### Fixed
- Error sending file upload requests.

## [0.27.2] - 2023-04-05
### Added
- Optional HTTP2 support.

## [0.27.1] - 2023-03-30
### Fixed
- Error running CLI.

## [0.27.0] - 2023-03-30
### Added
- Notify users if CLI is outdated.

### Security
- Strict host verification.

## [0.26.0] - 2023-03-28
### Changed
- Changed `seq get -t fastq` command to save files with a different name format.
- Make country optional for Organisations, to match endpoint change.
- Fixed org retrieval for PUT.

## [0.25.1] - 2023-03-15
### Changed
- Changed `seq add -t fastq` command to retry once on any errors.

## [0.25.0] - 2023-03-02
### Added
- Added `proforma listgroups` command to show ProFormaEditors and TrakkaAdmins what group has access to a given pro forma.

## [0.24.1] - 2023-02-23
### Changed
- Updates to facilitate process auth

## [0.24.0] - 2023-02-16
### Added
- Added `sample share` and `sample unshare` commands to change sharing outside of uploads.

## [0.23.2] - 2023-02-10
### Changed
- Rename `metadata check` command to `metadata validate`

## [0.23.1] - 2023-02-06
### Changed
- Changes to CI for updating work items.

## [0.23.0] - 2023-01-19
### Changed
- Added `sample enable` command to re-enable samples which are currently disabled.
- Updated readme with installation and login instructions.
- Fixed poor error reporting when server-side infra occasionally fails.

## [0.22.0] - 2022-12-22
### Changed
- Added `metadata check` command to validate upload without commiting.
- Added `metadata append` command to append more metadata without having to specify Owner_group.

## [0.21.1] - 2022-12-19
### Changed
- Updated production pipeline to release to public PyPI index.

## [0.21.0] - 2022-12-19
### Added
- Added Analysis and Group filters for `seq get`.
- Added `seq list` command.

## [0.20.1] - 2022-12-01
### Fixed
- The `seq add` command will treat all Seq_IDs as strings and not try to deduce the CSV column type

## [0.20.0] - 2022-11-11
### Added
- Added commands to restrict fields per group.

## [0.19.0] - 2022-11-07
### Removed
- All Species related commands. Species is now managed as a regular metadata field.

## [0.18.3] - 2022-11-03
### Added
- Command for uploaders to disable samples which they have authority to manage.

### Changed
- Indent JSON output
- Added object format option
- Add format to user list command
- linting
- --state flag for org add is no longer required
- Remove species job def add and update
- Support for disabling samples

## [0.18.2] - 2022-10-07
### Changed
- More helpful messaging when user has not signed in or the token is expired.
- Drop need for org parameter when creating projects.

## [0.18.1] - 2022-10-03
### Fixed
- Broken `user list` command.

## [0.18.0] - 2022-10-03
### Changed
- `user add` now uses `object-id` as the identifier rather than email.

## [0.17.0] - 2022-09-29
### Changed
- Simplified usage of the `seq add` command.

## [0.16.0] - 2022-09-29
### Added
- Added `fieldtype value add` command.
- Added `fieldtype value remove` command.
- Added `fieldtype update` command.

### Changed
- `user update -gr` user server-side role name validation.

## [0.15.0] - 2022-09-27
### Added
- `project field add` to add fields that a project should see.
- `project field remove` to remove fields that a project should see.
- `project field list` to list fields that a project should see.

## [0.14.0] - 2022-09-15
### Changed
- `proforma list` restricted to only proformas shared with the user
- `analysis add` no longer need filter-str

### Added
- `proforma share` command to share a proforma with a given group
- `proforma unshare` command to unshare a proforma with a given group
- `analysis definition list` command

## [0.13.5] - 2022-09-12
### Fixed
- `user list` fixed table row truncation and formatting.

## [0.13.4] - 2022-09-07
### Changed
- `user update` to use user id instead of email
- `user list` fixed formatting for an easier read

## [0.13.3] - 2022-09-06
### Fixed
- `proforma list` and `proforma show` commands fixed to handle suggested species correctly
- `proforma add` fixed to set the newly-created project to active

## [0.13.2] - 2022-09-02
### Fixed
- The `seq add -t fastq` command now explicitly requires the sample-to-file CSV, and does not expect the user to specify OwnerOrg or Species, since these must already have been provided in a minimal metadata upload

## [0.13.1] - 2022-08-29
### Added
- Added `group assign` command
- Added `group unassign` command

- Fixed build pipeline breakage due to pipenv lock -r option deprecation

## [0.12.2] - 2022-08-11
### Fixed
- Fixed `user add` and `user update` commands crash due to backend API change.

## [0.12.1] - 2022-08-11
### Fixed
- Fixed a bug where the group table formatting drops the organisation column after normalization, even though it is there only some of the time. This used to cause a crash.

## [0.12.0] - 2022-08-10
### Added
- Added `group list` command
- Added `group add` command
- Added `group update` command

### Changed
- Normalized output of tables that contain json data, turning nested object properties into columns.

## [0.11.0] - 2022-08-03
### Changed
- `org update` now accepts an organisation abbreviation.

## [0.10.1] - 2022-08-03
### Fixed
- Fixed a bug where the `description` option was hidden on `fieldtype add`.

## [0.10.0] - 2022-07-21
### Added
- Added `user add` command.
- Added `user update` command.
- Added `species add` command.
- Added `species update` command.
- Added `analysis definition add` command.
- Added `analysis definition update` command.
- Added `analysis instance list` command.

## [0.9.0] - 2022-07-18
### Added
- Added `fieldtype add` command.

## [0.8.0] - 2022-07-08
### Added
- Added `org add` command.
- Added `org update` command.
- Added support for enabling and disabling pro formas.
- Added support for fields minWidth.

## [0.7.0] - 2022-06-27
### Added
- Added `proforma list` command.
- Added `proforma add` command.
- Added `proforma show` command.
- Added `field list` command.
- Added `field add` command.
- Added `field update` command.
- Added `project add` command.
- Added `species add` command.

### Changed
- `metadata add` using unique key for Proforma.

### Removed
- Removed `species` from `metadata add`.

### Fixed
- Linting for print statements.

## [0.6.0] - 2022-05-16
### Added
- `seq get` command for retrieval of FASTQ/FASTA sequences.

### Changed
- `tree add` command now uses Analysis abbreviation.
- `metadata add` command now uses Species abbreviation.

## [0.5.3] - 2022-05-10
### Fixed
- Fixed broken build.

## [0.5.2] - 2022-05-10
### Changes
- CI/CD upgrades.

## [0.5.1] - 2022-05-04
### Changes
- CI/CD upgrades.

## [0.5.0] - 2022-04-20
### Fixed
- Unauthorised calls are not displayed correctly.

### Changed
- Uploading a tree no longer requires a Species ID.

## [0.4.1] - 2022-04-01
### Fixed
- Response indentation was not uniform.
- Call to updated tree upload endpoint

## [0.4.0] - 2022-03-30
### Changed
- Added fastq submission endpoint.

## [0.3.0] - 2022-03-15
### Changed
- Updated to use sequence submission endpoint.
- Changes to how API responses are printed.

## [0.2.1] - 2022-03-09
### Changed
- Metadata commands to use updated endpoint.

## [0.2.0] - 2022-03-07
### Added
- Sequence submission command.

### Changed
- Moved metadata commands from `submission` to `metadata`.

## [0.1.5] - 2022-03-07
### Fixed
- A bug where `species list` would include Analysis Definition information.

## [0.1.4] - 2022-02-28
### Fixed
- A bug that would cause failed tree uploads.

## [0.1.3] - 2022-02-01
### Fixed
- No longer sending empty request body with GET requests; this would cause rejections from the application firewall.

## [0.1.2] - 2022-01-12
### Added
- Added project and org commands sections.

## [0.1.1] - 2021-12-14
### Fixed
- Imports were broken.

## [0.1.0] - 2021-11-30
### Added
- Command to create Static Table analyses.
### Changed
- Project structure for components.

## [0.0.4] - 2021-11-09
### Changed
- Project structure for components.

### Added
- Updated readme with project structure information.

## [0.0.3] - 2021-11-09
### Fixed
- Fixed imports.

## [0.0.2] - 2021-11-08
### Fixed
- Fixed build.

## [0.0.1] - 2021-10-25
- Initial release.

<!-- Links -->
[keep a changelog]: https://keepachangelog.com/en/1.0.0/
[semantic versioning]: https://semver.org/spec/v2.0.0.html

<!-- Versions -->
[0.0.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.0.1
[0.0.2]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.0.2
[0.0.3]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.0.3
[0.0.4]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.0.4
[0.1.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.1.0
[0.1.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.1.1
[0.1.2]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.1.2
[0.1.3]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.1.3
[0.1.4]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.1.4
[0.1.5]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.1.5
[0.2.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.2.0
[0.2.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.2.1
[0.3.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.3.0
[0.4.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.4.0
[0.4.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.4.1
[0.5.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.5.0
[0.5.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.5.1
[0.5.2]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.5.2
[0.5.3]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.5.3
[0.6.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.6.0
[0.7.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.7.0
[0.8.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.8.0
[0.9.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.9.0
[0.10.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.10.0
[0.10.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.10.1
[0.11.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.11.0
[0.12.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.12.0
[0.12.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.12.1
[0.12.2]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.12.2
[0.13.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.13.1
[0.13.2]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.13.2
[0.13.3]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.13.3
[0.13.4]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.13.4
[0.13.5]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.13.5
[0.14.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.14.0
[0.15.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.15.0
[0.16.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.16.0
[0.17.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.17.0
[0.18.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.18.0
[0.18.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.18.1
[0.18.2]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.18.2
[0.18.3]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.18.3
[0.19.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.19.0
[0.20.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.20.0
[0.20.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.20.1
[0.21.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.21.0
[0.21.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.21.1
[0.22.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.22.0
[0.23.0]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.23.0
[0.23.1]: https://github.com/AusTrakka/austrakka2-cli/releases/tag/0.23.1
