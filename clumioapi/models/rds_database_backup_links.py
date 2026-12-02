#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, ClassVar, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import hateoas_link as hateoas_link_
from clumioapi.models import hateoas_self_link as hateoas_self_link_
import requests

T = TypeVar('T', bound='RdsDatabaseBackupLinks')


@dataclasses.dataclass
class RdsDatabaseBackupLinks:
    """Implementation of the 'RdsDatabaseBackupLinks' model.

    URLs to pages related to the resource.

    Attributes:
        Self:
            The hateoas link to this resource.

        ListAwsRdsResourcesOptionGroups:
            A resource-specific hateoas link.

        RestoreAwsRdsResource:
            A resource-specific hateoas link.

        RestoreRdsRecord:
            A resource-specific hateoas link.

    """

    # Maps Python attribute names to API keys that cannot be recovered from the
    # attribute name, so serialization round-trips correctly. E.g. attribute
    # ``Eq`` <-> key ``$eq``, ``Links`` <-> ``_links``, ``Type`` <-> ``@type``.
    _names: ClassVar[Dict[str, str]] = {
        'Self': '_self',
        'ListAwsRdsResourcesOptionGroups': 'list-aws-rds-resources-option-groups',
        'RestoreAwsRdsResource': 'restore-aws-rds-resource',
        'RestoreRdsRecord': 'restore-rds-record',
    }

    Self: hateoas_self_link_.HateoasSelfLink | None = None
    ListAwsRdsResourcesOptionGroups: hateoas_link_.HateoasLink | None = None
    RestoreAwsRdsResource: hateoas_link_.HateoasLink | None = None
    RestoreRdsRecord: hateoas_link_.HateoasLink | None = None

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
        val = dictionary.get('_self', None)
        val_self = hateoas_self_link_.HateoasSelfLink.from_dictionary(val)

        val = dictionary.get('list-aws-rds-resources-option-groups', None)
        val_list_aws_rds_resources_option_groups = hateoas_link_.HateoasLink.from_dictionary(val)

        val = dictionary.get('restore-aws-rds-resource', None)
        val_restore_aws_rds_resource = hateoas_link_.HateoasLink.from_dictionary(val)

        val = dictionary.get('restore-rds-record', None)
        val_restore_rds_record = hateoas_link_.HateoasLink.from_dictionary(val)

        # Return an object of this model
        return cls(
            val_self,
            val_list_aws_rds_resources_option_groups,
            val_restore_aws_rds_resource,
            val_restore_rds_record,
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
