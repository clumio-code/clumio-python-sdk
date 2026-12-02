#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, ClassVar, Dict, Mapping, Optional, overload, Sequence, TypeVar

from clumioapi import api_helper
from clumioapi.models import asset_id_info as asset_id_info_
from clumioapi.models import backup_purge_items_response_links as backup_purge_items_response_links_
import requests

T = TypeVar('T', bound='Item')


@dataclasses.dataclass
class Item:
    """Implementation of the 'Item' model.

    Backup deletion item to be deleted with given filters

    Attributes:
        Links:
            Urls to pages related to the resource.

        AssetCount:
            Preview of asset count with provided filters.

        AssetIds:
            Filter backups whose clumio asset ids is provided in list. used for bulk asset
            id upload.

        AssetStatus:
            Filter backups whose asset status is equal to the specified string.

        Assets:
            Filter backups whose asset id is provided in below interface.

        AwsAccountId:
            Filter backups whose aws account id is equal to the specified string.

        AwsRegion:
            Filter backups whose aws region is equal to the specified string.

        BackupCount:
            Preview of backup count with provided filters.

        BackupDeletionItemId:
            Unique id for this backup deletion item.

        BackupType:
            Filter backups with the given backup type. possible values are
            `aws_ebs_volume_clumio_backup`, `aws_ebs_volume_aws_snapshot`,
            `aws_ec2_instance_clumio_backup`, `aws_ec2_instance_aws_snapshot`,
            `aws_rds_resource_rolling_backup`, `aws_rds_resource_granular_backup`,
            `aws_dynamodb_snapshot`, `aws_dynamodb_backup`, `protection_group_backup`,
            `protection_group_s3_asset_backup`, `ec2_mssql_database_backup` and
            `ec2_mssql_vss_snapshot`.

        CreatedTimestamp:
            Creation time of this cart item, represented in rfc-3339 format.

        DatasourceType:
            Filter backups whose data source type is equal to the specified string. the only
            supported value is `aws`.

        EntityTypes:
            Filter backups with entity types.

        FromDate:
            Filter backups entries whose start timestamp is "greater than or equal to" a
            given timestamp.

        MssqlHostId:
            Filter backups whose mssql host id is equal to the specified string. applies to
            the
            `ec2_mssql_database` entity type.

        OlderThanInDays:
            Filter backups entries whose start timestamp is on or before the given number of
            days.

        PreviewStatus:
            Indication whether preview of 'asset_count' and 'backup_count' is available or
            still
            processing.

        PreviewTaskId:
            Task id of preview of cart item.

        ProtectionGroupId:
            Filter s3 assets whose protection group id is equal the specified string.

        ProtectionStatus:
            Filter backups whose protection status is equal to the specified string.

        ToDate:
            Filter backups entries whose start timestamp is "less than or equal to" a given
            timestamp.

    """

    # Maps Python attribute names to API keys that cannot be recovered from the
    # attribute name, so serialization round-trips correctly. E.g. attribute
    # ``Eq`` <-> key ``$eq``, ``Links`` <-> ``_links``, ``Type`` <-> ``@type``.
    _names: ClassVar[Dict[str, str]] = {
        'Links': '_links',
    }

    Links: backup_purge_items_response_links_.BackupPurgeItemsResponseLinks | None = None
    AssetCount: int | None = None
    AssetIds: Sequence[str] | None = None
    AssetStatus: str | None = None
    Assets: Sequence[asset_id_info_.AssetIdInfo] | None = None
    AwsAccountId: str | None = None
    AwsRegion: str | None = None
    BackupCount: int | None = None
    BackupDeletionItemId: str | None = None
    BackupType: str | None = None
    CreatedTimestamp: str | None = None
    DatasourceType: str | None = None
    EntityTypes: Sequence[str] | None = None
    FromDate: str | None = None
    MssqlHostId: str | None = None
    OlderThanInDays: int | None = None
    PreviewStatus: str | None = None
    PreviewTaskId: str | None = None
    ProtectionGroupId: str | None = None
    ProtectionStatus: str | None = None
    ToDate: str | None = None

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
        val = dictionary.get('_links', None)
        val_links = (
            backup_purge_items_response_links_.BackupPurgeItemsResponseLinks.from_dictionary(val)
        )

        val = dictionary.get('asset_count', None)
        val_asset_count = val

        val = dictionary.get('asset_ids', None)
        val_asset_ids = val

        val = dictionary.get('asset_status', None)
        val_asset_status = val

        val = dictionary.get('assets', None)

        val_assets = []
        if val:
            for value in val:
                val_assets.append(asset_id_info_.AssetIdInfo.from_dictionary(value))

        val = dictionary.get('aws_account_id', None)
        val_aws_account_id = val

        val = dictionary.get('aws_region', None)
        val_aws_region = val

        val = dictionary.get('backup_count', None)
        val_backup_count = val

        val = dictionary.get('backup_deletion_item_id', None)
        val_backup_deletion_item_id = val

        val = dictionary.get('backup_type', None)
        val_backup_type = val

        val = dictionary.get('created_timestamp', None)
        val_created_timestamp = val

        val = dictionary.get('datasource_type', None)
        val_datasource_type = val

        val = dictionary.get('entity_types', None)
        val_entity_types = val

        val = dictionary.get('from_date', None)
        val_from_date = val

        val = dictionary.get('mssql_host_id', None)
        val_mssql_host_id = val

        val = dictionary.get('older_than_in_days', None)
        val_older_than_in_days = val

        val = dictionary.get('preview_status', None)
        val_preview_status = val

        val = dictionary.get('preview_task_id', None)
        val_preview_task_id = val

        val = dictionary.get('protection_group_id', None)
        val_protection_group_id = val

        val = dictionary.get('protection_status', None)
        val_protection_status = val

        val = dictionary.get('to_date', None)
        val_to_date = val

        # Return an object of this model
        return cls(
            val_links,
            val_asset_count,
            val_asset_ids,
            val_asset_status,
            val_assets,
            val_aws_account_id,
            val_aws_region,
            val_backup_count,
            val_backup_deletion_item_id,
            val_backup_type,
            val_created_timestamp,
            val_datasource_type,
            val_entity_types,
            val_from_date,
            val_mssql_host_id,
            val_older_than_in_days,
            val_preview_status,
            val_preview_task_id,
            val_protection_group_id,
            val_protection_status,
            val_to_date,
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
