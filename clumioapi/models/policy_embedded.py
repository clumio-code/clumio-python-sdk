#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, ClassVar, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='PolicyEmbedded')


@dataclasses.dataclass
class PolicyEmbedded:
    """Implementation of the 'PolicyEmbedded' model.

    If the `embed` query parameter is set, displays the responses of the related
    resource,as defined by the embeddable link specified.

    Attributes:
        ReadPolicyAwsDocumentdbProtectionStats:
            Embeds the documentdb protection statistics into the response.

        ReadPolicyAwsDynamodbTablesProtectionStats:
            Embeds the dynamodb protection statistics into the response.

        ReadPolicyAwsEbsVolumesProtectionStats:
            Embeds the ebs protection statistics into the response.

        ReadPolicyAwsEc2InstancesProtectionStats:
            Embeds the ec2 protection statistics into the response.

        ReadPolicyAwsIcebergTablesProtectionStats:
            Embeds the iceberg protection statistics into the response.

        ReadPolicyAwsNeptuneProtectionStats:
            Embeds the neptune protection statistics into the response.

        ReadPolicyAwsRdsResourcesProtectionStats:
            Embeds the rds protection statistics into the response.

        ReadPolicyBackupStatusStats:
            Embeds the backup status statistics into the response.

    """

    # Maps Python attribute names to API keys that cannot be recovered from the
    # attribute name, so serialization round-trips correctly. E.g. attribute
    # ``Eq`` <-> key ``$eq``, ``Links`` <-> ``_links``, ``Type`` <-> ``@type``.
    _names: ClassVar[Dict[str, str]] = {
        'ReadPolicyAwsDocumentdbProtectionStats': 'read-policy-aws-documentdb-protection-stats',
        'ReadPolicyAwsDynamodbTablesProtectionStats': 'read-policy-aws-dynamodb-tables-protection-stats',
        'ReadPolicyAwsEbsVolumesProtectionStats': 'read-policy-aws-ebs-volumes-protection-stats',
        'ReadPolicyAwsEc2InstancesProtectionStats': 'read-policy-aws-ec2-instances-protection-stats',
        'ReadPolicyAwsIcebergTablesProtectionStats': 'read-policy-aws-iceberg-tables-protection-stats',
        'ReadPolicyAwsNeptuneProtectionStats': 'read-policy-aws-neptune-protection-stats',
        'ReadPolicyAwsRdsResourcesProtectionStats': 'read-policy-aws-rds-resources-protection-stats',
        'ReadPolicyBackupStatusStats': 'read-policy-backup-status-stats',
    }

    ReadPolicyAwsDocumentdbProtectionStats: object | None = None
    ReadPolicyAwsDynamodbTablesProtectionStats: object | None = None
    ReadPolicyAwsEbsVolumesProtectionStats: object | None = None
    ReadPolicyAwsEc2InstancesProtectionStats: object | None = None
    ReadPolicyAwsIcebergTablesProtectionStats: object | None = None
    ReadPolicyAwsNeptuneProtectionStats: object | None = None
    ReadPolicyAwsRdsResourcesProtectionStats: object | None = None
    ReadPolicyBackupStatusStats: object | None = None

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
        val = dictionary.get('read-policy-aws-documentdb-protection-stats', None)
        val_read_policy_aws_documentdb_protection_stats = val

        val = dictionary.get('read-policy-aws-dynamodb-tables-protection-stats', None)
        val_read_policy_aws_dynamodb_tables_protection_stats = val

        val = dictionary.get('read-policy-aws-ebs-volumes-protection-stats', None)
        val_read_policy_aws_ebs_volumes_protection_stats = val

        val = dictionary.get('read-policy-aws-ec2-instances-protection-stats', None)
        val_read_policy_aws_ec2_instances_protection_stats = val

        val = dictionary.get('read-policy-aws-iceberg-tables-protection-stats', None)
        val_read_policy_aws_iceberg_tables_protection_stats = val

        val = dictionary.get('read-policy-aws-neptune-protection-stats', None)
        val_read_policy_aws_neptune_protection_stats = val

        val = dictionary.get('read-policy-aws-rds-resources-protection-stats', None)
        val_read_policy_aws_rds_resources_protection_stats = val

        val = dictionary.get('read-policy-backup-status-stats', None)
        val_read_policy_backup_status_stats = val

        # Return an object of this model
        return cls(
            val_read_policy_aws_documentdb_protection_stats,
            val_read_policy_aws_dynamodb_tables_protection_stats,
            val_read_policy_aws_ebs_volumes_protection_stats,
            val_read_policy_aws_ec2_instances_protection_stats,
            val_read_policy_aws_iceberg_tables_protection_stats,
            val_read_policy_aws_neptune_protection_stats,
            val_read_policy_aws_rds_resources_protection_stats,
            val_read_policy_backup_status_stats,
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
