#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import \
    cart_item_preview_details_parent_entity as cart_item_preview_details_parent_entity_
from clumioapi.models import \
    cart_item_preview_details_primary_entity as cart_item_preview_details_primary_entity_
import requests

T = TypeVar('T', bound='CartItemPreviewDetails')


@dataclasses.dataclass
class CartItemPreviewDetails:
    """Implementation of the 'CartItemPreviewDetails' model.

    CartItemPreviewDetails represents the details of an asset shown during preview

    Attributes:
        AssetId:
            The clumio-assigned id of the asset.

        AssetName:
            Name of the asset.

        BackupCount:
            The number of backups of this asset.

        DataSource:
            Data source of the asset.

        LatestBackupTimestamp:
            Latest backup time, represented in rfc-3339 format.

        ParentEntity:
            The parent entity associated with the preview asset.

        PrimaryEntity:
            The primary entity associated with the preview asset.

    """

    AssetId: str | None = None
    AssetName: str | None = None
    BackupCount: int | None = None
    DataSource: str | None = None
    LatestBackupTimestamp: str | None = None
    ParentEntity: (
        cart_item_preview_details_parent_entity_.CartItemPreviewDetailsParentEntity | None
    ) = None
    PrimaryEntity: (
        cart_item_preview_details_primary_entity_.CartItemPreviewDetailsPrimaryEntity | None
    ) = None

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
        val = dictionary.get('asset_id', None)
        val_asset_id = val

        val = dictionary.get('asset_name', None)
        val_asset_name = val

        val = dictionary.get('backup_count', None)
        val_backup_count = val

        val = dictionary.get('data_source', None)
        val_data_source = val

        val = dictionary.get('latest_backup_timestamp', None)
        val_latest_backup_timestamp = val

        val = dictionary.get('parent_entity', None)
        val_parent_entity = cart_item_preview_details_parent_entity_.CartItemPreviewDetailsParentEntity.from_dictionary(
            val
        )

        val = dictionary.get('primary_entity', None)
        val_primary_entity = cart_item_preview_details_primary_entity_.CartItemPreviewDetailsPrimaryEntity.from_dictionary(
            val
        )

        # Return an object of this model
        return cls(
            val_asset_id,
            val_asset_name,
            val_backup_count,
            val_data_source,
            val_latest_backup_timestamp,
            val_parent_entity,
            val_primary_entity,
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
