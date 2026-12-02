#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, Sequence, TypeVar

from clumioapi import api_helper
from clumioapi.models import backup_sla as backup_sla_
from clumioapi.models import backup_window as backup_window_
from clumioapi.models import policy_advanced_settings as policy_advanced_settings_
import requests

T = TypeVar('T', bound='PolicyOperation')


@dataclasses.dataclass
class PolicyOperation:
    """Implementation of the 'PolicyOperation' model.

    Attributes:
        ActionSetting:
            Determines whether the protection policy should take action now or during the
            specified backup window.
            if set to `immediate`, clumio starts the backup process right away. if set to
            `window`, clumio starts the backup process when the backup window
            (`backup_window_tz`) opens.
            if set to `window` and `operation in ("aws_rds_resource_aws_snapshot",
            "mssql_log_backup", "ec2_mssql_log_backup")`,
            the backup window will not be determined by clumio's backup window.
            for `aws_rds_resource_aws_snapshot` with
            `advanced_settings.aws_rds_config_sync`, set this to `immediate`.
            the `apply` value of that setting decides when aws applies the change.

        ActivationStatus:
            The activation status of this individual operation. the operation runs only if
            both this and the policy-level `activation_status` are `"activated"`.
            if the policy-level `activation_status` is `"deactivated"`, every operation is
            set to `"deactivated"`, even if this field is `"activated"`.
            if the request activates a deactivated policy, where an omitted policy-level
            `activation_status` counts as `"activated"`, every operation is set to
            `"activated"`, even if this field is `"deactivated"`.
            otherwise, an omitted value leaves the stored status unchanged.
            refer to the policy activation status table for a complete list of policy
            activation statuses.

        AdvancedSettings:
            Additional operation-specific policy settings. for operation types which do not
            support additional settings, this field is `null`.

        BackupAwsRegion:
            `us-east-1`, `us-west-2`, ...
            if no value is provided, it defaults to in-region (the asset's source region).

        BackupWindow:
            The start and end times of the customized backup window. use of `backup_window`
            is deprecated, use `backup_window_tz` instead.

        BackupWindowTz:
            The start and end times of the customized backup window. use of `backup_window`
            is deprecated, use `backup_window_tz` instead.

        NextStartTime:
            The next start time of this operation in unix time. it is not included while the
            cloud that pays for this operation's backups cannot be billed.

        PreviousStartTime:
            The previous start time of this operation in unix time.

        Slas:
            The service level agreement (sla) for the policy. a policy can include one or
            more slas. for example, a policy can retain daily backups for a month each, and
            monthly backups for a year each.

        ThreatDetect:
            Determines whether threat detection is performed for each backup taken by this
            operation. threat detection is supported for a subset of policy operations only.
            refer to the threat detection operation table
            for a complete list of policy operations that support threat detection.
            responses omit the field when threat detection is not available for the
            operation or is not enabled for the organization.

        ThreatDetectDisabledTime:
            The time at which `threat_detect` was last turned off for this operation, in
            unix
            time. omitted when threat detection has never been turned off. this field is
            stamped
            by clumio and cannot be set by the caller.

        Timezone:
            The timezone for the operation. the timezone must be a valid location name from
            the iana time zone database.
            for instance, "america/new_york", "us/central", "utc".

        Type:
            The operation to be performed for this sla set. each sla set corresponds to one
            and only one operation.
            refer to the policy operation table for a complete list of policy operations.

    """

    ActionSetting: str | None = None
    ActivationStatus: str | None = None
    AdvancedSettings: policy_advanced_settings_.PolicyAdvancedSettings | None = None
    BackupAwsRegion: str | None = None
    BackupWindow: backup_window_.BackupWindow | None = None
    BackupWindowTz: backup_window_.BackupWindow | None = None
    NextStartTime: int | None = None
    PreviousStartTime: int | None = None
    Slas: Sequence[backup_sla_.BackupSLA] | None = None
    ThreatDetect: bool | None = None
    ThreatDetectDisabledTime: int | None = None
    Timezone: str | None = None
    Type: str | None = None

    def dict(self) -> Dict[str, Any]:
        """Returns the dictionary representation of the model."""
        return api_helper.to_dictionary(self)

    @overload
    @classmethod
    def from_dictionary(
        cls: type[T],
        dictionary: Mapping[str, Any],
    ) -> T: ...
    @overload
    @classmethod
    def from_dictionary(
        cls: type[T],
        dictionary: None = None,
    ) -> None: ...

    @classmethod
    def from_dictionary(
        cls: type[T],
        dictionary: Optional[Mapping[str, Any]] = None,
    ) -> T | None:
        """Creates an instance of this model from a dictionary

        Args:
            dictionary: A dictionary representation of the object as obtained
                from the deserialization of the server's response. The keys
                MUST match property names in the API description.

        Returns:
            object: An instance of this structure class.
        """
        if not dictionary:
            return None
        # Extract variables from the dictionary
        val = dictionary.get('action_setting', None)
        val_action_setting = val

        val = dictionary.get('activation_status', None)
        val_activation_status = val

        val = dictionary.get('advanced_settings', None)
        val_advanced_settings = policy_advanced_settings_.PolicyAdvancedSettings.from_dictionary(
            val
        )

        val = dictionary.get('backup_aws_region', None)
        val_backup_aws_region = val

        val = dictionary.get('backup_window', None)
        val_backup_window = backup_window_.BackupWindow.from_dictionary(val)

        val = dictionary.get('backup_window_tz', None)
        val_backup_window_tz = backup_window_.BackupWindow.from_dictionary(val)

        val = dictionary.get('next_start_time', None)
        val_next_start_time = val

        val = dictionary.get('previous_start_time', None)
        val_previous_start_time = val

        val = dictionary.get('slas', None)

        val_slas = []
        if val:
            for value in val:
                val_slas.append(backup_sla_.BackupSLA.from_dictionary(value))

        val = dictionary.get('threat_detect', None)
        val_threat_detect = val

        val = dictionary.get('threat_detect_disabled_time', None)
        val_threat_detect_disabled_time = val

        val = dictionary.get('timezone', None)
        val_timezone = val

        val = dictionary.get('type', None)
        val_type = val

        # Return an object of this model
        return cls(
            val_action_setting,
            val_activation_status,
            val_advanced_settings,
            val_backup_aws_region,
            val_backup_window,
            val_backup_window_tz,
            val_next_start_time,
            val_previous_start_time,
            val_slas,
            val_threat_detect,
            val_threat_detect_disabled_time,
            val_timezone,
            val_type,
        )

    @classmethod
    def from_response(
        cls: type[T],
        response: requests.Response,
    ) -> T:
        """Creates an instance of this model from a response object.

        Args:
            response: The response object from which the model is to be created.

        Returns:
            object: An instance of this structure class.
        """
        model_instance = cls.from_dictionary(response.json())
        return model_instance
