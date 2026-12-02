#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, Sequence, TypeVar

from clumioapi import api_helper
from clumioapi.models import policy_operation_input as policy_operation_input_
import requests

T = TypeVar('T', bound='CreatePolicyDefinitionV1Request')


@dataclasses.dataclass
class CreatePolicyDefinitionV1Request:
    """Implementation of the 'CreatePolicyDefinitionV1Request' model.

    Attributes:
        ActivationStatus:
            The status of the policy.
            refer to the policy activation status table for a complete list of policy
            statuses.

        Name:
            The user-provided name of the policy.

        Operations:
            A set of service level agreements (sla) for the policy. a policy can include
            one or more sla sets that span across various operations.

        OrganizationalUnitId:
            The clumio-assigned id of the organizational unit associated with the policy.

        Timezone:
            The policy-level timezone is deprecated, as the operation-level timezone should
            be used instead.
            the timezone must be a valid location name from the iana time zone database.
            for instance, "america/new_york", "us/central", "utc".

    """

    ActivationStatus: str | None = None
    Name: str | None = None
    Operations: Sequence[policy_operation_input_.PolicyOperationInput] | None = None
    OrganizationalUnitId: str | None = None
    Timezone: str | None = None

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
        val = dictionary.get('activation_status', None)
        val_activation_status = val

        val = dictionary.get('name', None)
        val_name = val

        val = dictionary.get('operations', None)

        val_operations = []
        if val:
            for value in val:
                val_operations.append(
                    policy_operation_input_.PolicyOperationInput.from_dictionary(value)
                )

        val = dictionary.get('organizational_unit_id', None)
        val_organizational_unit_id = val

        val = dictionary.get('timezone', None)
        val_timezone = val

        # Return an object of this model
        return cls(
            val_activation_status,
            val_name,
            val_operations,
            val_organizational_unit_id,
            val_timezone,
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
