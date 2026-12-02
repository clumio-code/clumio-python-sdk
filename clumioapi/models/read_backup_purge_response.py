#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, ClassVar, Dict, Mapping, Optional, overload, Sequence, TypeVar

from clumioapi import api_helper
from clumioapi.models import backup_purge_approver as backup_purge_approver_
from clumioapi.models import backup_purge_info_links as backup_purge_info_links_
import requests

T = TypeVar('T', bound='ReadBackupPurgeResponse')


@dataclasses.dataclass
class ReadBackupPurgeResponse:
    """Implementation of the 'ReadBackupPurgeResponse' model.

    ReadBackupPurgeResponse Success

    Attributes:
        Etag:
            The etag value.

        Links:
            Urls to pages related to the resource.

        Approvers:
            The approvers of the backup deletion request, including the requestor,
            who is flagged by is_requestor.

        AssetCount:
            Count of assets that will be deleted with these filters.

        BackupCount:
            Count of backups that will be deleted with these filters.

        BackupListZipPassword:
            Password to unlock the backup list zip file.

        BackupListZipUrl:
            Url to download the zip file listing the backups selected for deletion.

        CreatedByUserEmail:
            Email of the clumio user who created the backup deletion request.

        DeletionCompletionTimestamp:
            Time at which this backup deletion was executed, represented in rfc-3339 format.

        DeletionStatus:
            Deletion status for the created backup deletion.

        Id:
            Id for the created backup deletion.

        Name:
            Name for the created backup deletion.

        SignatureCompletionTimestamp:
            Time at which the signature request was fully signed, represented in rfc-3339
            format.

        SignatureRequestSentTimestamp:
            Time at which the signature request was sent out for signing, represented in
            rfc-3339 format.

        SignatureStatus:
            The signature status of the backup deletion request.

        SubmitTaskId:
            Created task id when backup purge request is submitted.

        SubmittedTimestamp:
            Time at which this backup deletion was submitted, represented in rfc-3339
            format.

    """

    # Maps Python attribute names to API keys that cannot be recovered from the
    # attribute name, so serialization round-trips correctly. E.g. attribute
    # ``Eq`` <-> key ``$eq``, ``Links`` <-> ``_links``, ``Type`` <-> ``@type``.
    _names: ClassVar[Dict[str, str]] = {
        'Etag': '_etag',
        'Links': '_links',
    }

    Etag: str | None = None
    Links: backup_purge_info_links_.BackupPurgeInfoLinks | None = None
    Approvers: Sequence[backup_purge_approver_.BackupPurgeApprover] | None = None
    AssetCount: int | None = None
    BackupCount: int | None = None
    BackupListZipPassword: str | None = None
    BackupListZipUrl: str | None = None
    CreatedByUserEmail: str | None = None
    DeletionCompletionTimestamp: str | None = None
    DeletionStatus: str | None = None
    Id: str | None = None
    Name: str | None = None
    SignatureCompletionTimestamp: str | None = None
    SignatureRequestSentTimestamp: str | None = None
    SignatureStatus: str | None = None
    SubmitTaskId: str | None = None
    SubmittedTimestamp: str | None = None
    raw_response: Optional[requests.Response] = None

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
        val = dictionary.get('_etag', None)
        val_etag = val

        val = dictionary.get('_links', None)
        val_links = backup_purge_info_links_.BackupPurgeInfoLinks.from_dictionary(val)

        val = dictionary.get('approvers', None)

        val_approvers = []
        if val:
            for value in val:
                val_approvers.append(
                    backup_purge_approver_.BackupPurgeApprover.from_dictionary(value)
                )

        val = dictionary.get('asset_count', None)
        val_asset_count = val

        val = dictionary.get('backup_count', None)
        val_backup_count = val

        val = dictionary.get('backup_list_zip_password', None)
        val_backup_list_zip_password = val

        val = dictionary.get('backup_list_zip_url', None)
        val_backup_list_zip_url = val

        val = dictionary.get('created_by_user_email', None)
        val_created_by_user_email = val

        val = dictionary.get('deletion_completion_timestamp', None)
        val_deletion_completion_timestamp = val

        val = dictionary.get('deletion_status', None)
        val_deletion_status = val

        val = dictionary.get('id', None)
        val_id = val

        val = dictionary.get('name', None)
        val_name = val

        val = dictionary.get('signature_completion_timestamp', None)
        val_signature_completion_timestamp = val

        val = dictionary.get('signature_request_sent_timestamp', None)
        val_signature_request_sent_timestamp = val

        val = dictionary.get('signature_status', None)
        val_signature_status = val

        val = dictionary.get('submit_task_id', None)
        val_submit_task_id = val

        val = dictionary.get('submitted_timestamp', None)
        val_submitted_timestamp = val

        # Return an object of this model
        return cls(
            val_etag,
            val_links,
            val_approvers,
            val_asset_count,
            val_backup_count,
            val_backup_list_zip_password,
            val_backup_list_zip_url,
            val_created_by_user_email,
            val_deletion_completion_timestamp,
            val_deletion_status,
            val_id,
            val_name,
            val_signature_completion_timestamp,
            val_signature_request_sent_timestamp,
            val_signature_status,
            val_submit_task_id,
            val_submitted_timestamp,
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
        model_instance.raw_response = response
        return model_instance
