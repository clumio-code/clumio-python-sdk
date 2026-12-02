#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, Sequence, TypeVar

from clumioapi import api_helper
from clumioapi.models import gcs_restore_pitr_timestamps as gcs_restore_pitr_timestamps_
from clumioapi.models import gcs_source_object_filters as gcs_source_object_filters_
import requests

T = TypeVar('T', bound='PreviewGcsProtectionGroupV1Request')


@dataclasses.dataclass
class PreviewGcsProtectionGroupV1Request:
    """Implementation of the 'PreviewGcsProtectionGroupV1Request' model.

    Attributes:
        BackupId:
            The clumio-assigned id of the protection group backup to be restored. use the
            [get /backups/gcp/protection-groups](#operation/list-backup-gcp-protection-
            groups)
            endpoint to fetch valid values.
            note that only one of `backup_id` or `pitr` must be given.

        GcsAssetIds:
            A list of clumio-assigned ids of gcs assets, representing the buckets
            within the protection group to restore from. use the
            [get /datasources/gcp/gcs-assets](#operation/list-gcp-gcs-assets)
            endpoint to fetch valid values.
            if given, every listed asset must belong to the protection group and be
            within your organizational unit, and the request is rejected otherwise. if
            omitted, every asset in the backup or protection group must be available and
            within your organizational unit; clumio rejects the preview rather than
            previewing only part of the protection group.
            at most 50 assets can be previewed in one request, whether listed here
            or resolved from the protection group. this is lower than the restore
            limit because the preview workflow fans out one step per asset.

        ObjectFilters:
            Search for or restore only objects that pass the source object filter.

        Pitr:
            Time bounds shared by restore and preview endpoints. restore endpoints
            embed this with a resource id; preview endpoints use it as-is (the resource
            id lives in the url path).

    """

    BackupId: str | None = None
    GcsAssetIds: Sequence[str] | None = None
    ObjectFilters: gcs_source_object_filters_.GCSSourceObjectFilters | None = None
    Pitr: gcs_restore_pitr_timestamps_.GCSRestorePitrTimestamps | None = None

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
        val = dictionary.get('backup_id', None)
        val_backup_id = val

        val = dictionary.get('gcs_asset_ids', None)
        val_gcs_asset_ids = val

        val = dictionary.get('object_filters', None)
        val_object_filters = gcs_source_object_filters_.GCSSourceObjectFilters.from_dictionary(val)

        val = dictionary.get('pitr', None)
        val_pitr = gcs_restore_pitr_timestamps_.GCSRestorePitrTimestamps.from_dictionary(val)

        # Return an object of this model
        return cls(
            val_backup_id,
            val_gcs_asset_ids,
            val_object_filters,
            val_pitr,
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
