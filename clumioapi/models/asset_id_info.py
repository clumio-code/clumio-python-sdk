#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import parent_info as parent_info_
import requests

T = TypeVar('T', bound='AssetIdInfo')


@dataclasses.dataclass
class AssetIdInfo:
    """Implementation of the 'AssetIdInfo' model.

    AssetIdInfo is list of assetId and assetMetadataMetadata is provided by UI

    Attributes:
        Id:
            The clumio-assigned id of the asset.

        Name:
            The name of the asset.

        NativeId:
            The native id of the asset.

        ParentEntity:
            Parentinfo is metadata of parent connection of asset provided by ui.

    """

    Id: str | None = None
    Name: str | None = None
    NativeId: str | None = None
    ParentEntity: parent_info_.ParentInfo | None = None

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
        val = dictionary.get('id', None)
        val_id = val

        val = dictionary.get('name', None)
        val_name = val

        val = dictionary.get('native_id', None)
        val_native_id = val

        val = dictionary.get('parent_entity', None)
        val_parent_entity = parent_info_.ParentInfo.from_dictionary(val)

        # Return an object of this model
        return cls(
            val_id,
            val_name,
            val_native_id,
            val_parent_entity,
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
