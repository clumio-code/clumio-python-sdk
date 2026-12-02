#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='RulePriority')


@dataclasses.dataclass
class RulePriority:
    """Implementation of the 'RulePriority' model.

    A priority relative to other rules.

    Attributes:
        BeforeRuleId:
            The rule id before which this rule should be inserted. when empty, the rule is
            placed
            at the lowest priority.

        KeepCurrent:
            If true, an update keeps the rule at its current priority. cannot be set
            together
            with `before_rule_id`.

    """

    BeforeRuleId: str | None = None
    KeepCurrent: bool | None = None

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
        val = dictionary.get('before_rule_id', None)
        val_before_rule_id = val

        val = dictionary.get('keep_current', None)
        val_keep_current = val

        # Return an object of this model
        return cls(
            val_before_rule_id,
            val_keep_current,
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
