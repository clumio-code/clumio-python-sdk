#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import object_filter as object_filter_
import requests

T = TypeVar('T', bound='UpdateProtectionGroupV1Request')


@dataclasses.dataclass
class UpdateProtectionGroupV1Request:
    """Implementation of the 'UpdateProtectionGroupV1Request' model.

    Attributes:
        BucketRule:
            A json-encoded string describing which buckets are automatically added to the
            protection group.
            conditions on different fields are combined with and. each account or region
            condition accepts
            at most one inclusion operator (`$eq` or `$in`) and one exclusion operator
            (`$not_eq` or `$not_in`),
            also combined with and. `$eq` and `$not_eq` take a string; `$in` and `$not_in`
            take a list of strings.
            for aws tags, `$eq`, `$not_eq`, `$contains`, and `$not_contains` take a
            key/value object;
            the other operators take a list of key/value objects.
            for example, this request field excludes one account:
            "bucket_rule":"{\"aws_account_native_id\":{\"$not_eq\":\"111111111111\"}}"

            +--------------------------+-------------------------+-------------------------+
            |          field           |     rule condition      |       description       |
            +==========================+=========================+=========================+
            | aws_tag                  | $eq, $not_eq,           | supports filtering by   |
            |                          | $contains,              | aws tag(s) using the    |
            |                          | $not_contains, $all,    | following operators.    |
            |                          | $not_all, $in, $not_in  | for example,            |
            |                          |                         |                         |
            |                          |                         | {"aws_tag":{"$eq":{"key |
            |                          |                         | ":"environment",        |
            |                          |                         | "value":"prod"}}}       |
            |                          |                         |                         |
            |                          |                         |                         |
            +--------------------------+-------------------------+-------------------------+
            | aws_account_native_id    | $eq, $in, $not_eq,      | matches or excludes aws |
            |                          | $not_in                 | accounts by native      |
            |                          |                         | account id. for         |
            |                          |                         | example,                |
            |                          |                         |                         |
            |                          |                         | {"aws_account_native_id |
            |                          |                         | ":{"$not_eq":"111111111 |
            |                          |                         | 111"}}                  |
            |                          |                         |                         |
            |                          |                         |                         |
            +--------------------------+-------------------------+-------------------------+
            | account_native_iddepreca | $eq, $in, $not_eq,      | legacy alias for        |
            | ted                      | $not_in                 | aws_account_native_id   |
            |                          |                         | with identical          |
            |                          |                         | behavior.               |
            |                          |                         | specify only one        |
            |                          |                         | account field name in a |
            |                          |                         | rule. for example,      |
            |                          |                         |                         |
            |                          |                         | {"account_native_id":{" |
            |                          |                         | $not_in":["111111111111 |
            |                          |                         | "]}}                    |
            |                          |                         |                         |
            |                          |                         |                         |
            +--------------------------+-------------------------+-------------------------+
            | aws_region               | $eq, $in, $not_eq,      | matches or excludes aws |
            |                          | $not_in                 | regions. for example,   |
            |                          |                         |                         |
            |                          |                         | {"aws_region":{"$in":[" |
            |                          |                         | us-west-2","us-         |
            |                          |                         | east-1"],"$not_eq":"us- |
            |                          |                         | west-2"}}               |
            |                          |                         |                         |
            |                          |                         |                         |
            +--------------------------+-------------------------+-------------------------+

        Description:
            The user-assigned description of the protection group.

        Name:
            The user-assigned name of the protection group.

        ObjectFilter:
            Objectfilter
            defines which objects will be backed up.

    """

    BucketRule: str | None = None
    Description: str | None = None
    Name: str | None = None
    ObjectFilter: object_filter_.ObjectFilter | None = None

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
        val = dictionary.get('bucket_rule', None)
        val_bucket_rule = val

        val = dictionary.get('description', None)
        val_description = val

        val = dictionary.get('name', None)
        val_name = val

        val = dictionary.get('object_filter', None)
        val_object_filter = object_filter_.ObjectFilter.from_dictionary(val)

        # Return an object of this model
        return cls(
            val_bucket_rule,
            val_description,
            val_name,
            val_object_filter,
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
