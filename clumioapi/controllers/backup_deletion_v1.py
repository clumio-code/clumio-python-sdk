#
# Copyright 2023. Clumio, A Commvault Company.
#

import re
from typing import Any, Iterator
import urllib.parse

from clumioapi import api_helper
from clumioapi import sdk_version
from clumioapi.controllers import base_controller
from clumioapi.controllers.types import backup_deletion_types
from clumioapi.exceptions import clumio_exception
from clumioapi.models import create_backup_deletion_items_preview_v1_request
from clumioapi.models import create_backup_deletion_items_v1_request
from clumioapi.models import create_backup_deletion_v1_request
from clumioapi.models import create_backup_purge_items_preview_response
from clumioapi.models import create_backup_purge_items_response
from clumioapi.models import create_backup_purge_response
from clumioapi.models import delete_backup_purge_response
from clumioapi.models import list_backup_purge_items_preview_response
from clumioapi.models import list_backup_purge_items_response
from clumioapi.models import list_backup_purge_response
from clumioapi.models import read_backup_purge_response
from clumioapi.models import remove_backup_purge_item_response
from clumioapi.models import update_backup_deletion_v1_request
from clumioapi.models import update_backup_purge_response
import requests
import retrying


class BackupDeletionV1Controller:
    """A Controller to access Endpoints for backup-deletion resource."""

    def __init__(self, controller: base_controller.BaseController) -> None:
        self.controller = controller
        self.client = self.controller.client
        self.headers = {
            'accept': 'application/api.clumio.backup-deletion=v1+json',
            'x-clumio-organizationalunit-context': self.controller.config.organizational_unit_context,
            'x-clumio-api-client': 'clumio-python-sdk',
            'x-clumio-sdk-version': f'clumio-python-sdk:{sdk_version}',
        }
        if self.controller.config.custom_headers != None:
            self.headers.update(self.controller.config.custom_headers)

    def list_backup_deletions(
        self,
        limit: int | None = None,
        start: str | None = None,
        filter: (
            backup_deletion_types.ListBackupDeletionsV1FilterT
            | backup_deletion_types.ListBackupDeletionsV1FilterTypeDef
            | None
        ) = None,
        **kwargs,
    ) -> list_backup_purge_response.ListBackupPurgeResponse:
        """Lists all Backup Deletion Requests

        Args:
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page number used to browse the collection.
                Pages are indexed starting from 1 (i.e., `start=1`).
            filter:
                Narrows down the results to only the items that satisfy the filter criteria. The
                following table lists
                the supported filter fields for this resource and the filter conditions that can
                be applied on those fields:

                +-----------------+------------------+-----------------------------------------+
                |      Field      | Filter Condition |               Description               |
                +=================+==================+=========================================+
                | deletion_status | $in              | Denotes the deletion status of the      |
                |                 |                  | backup deletion request                 |
                |                 |                  | with other filters still applied. For   |
                |                 |                  | example,                                |
                |                 |                  | filter={"deletion_status":{"$in":["subm |
                |                 |                  | itted", "completed"]}}                  |
                +-----------------+------------------+-----------------------------------------+

        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return list_backup_purge_response.ListBackupPurgeResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/backup-deletions'

        _query_parameters: dict[str, Any] = {}
        _query_parameters = {
            'limit': limit,
            'start': start,
            'filter': api_helper.to_filter_query_str(
                filter, backup_deletion_types.ListBackupDeletionsV1FilterT
            ),
        }

        resp_instance: list_backup_purge_response.ListBackupPurgeResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.get(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = f'list_backup_deletions for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def create_backup_deletion(
        self,
        body: create_backup_deletion_v1_request.CreateBackupDeletionV1Request | None = None,
        **kwargs,
    ) -> create_backup_purge_response.CreateBackupPurgeResponse:
        """Creates a backup deletion request in draft state. Add the backups to delete with
        POST /backup-deletions/{backup_deletion_id}/items. An organization may hold only
        one draft request at a time.

        Args:
            body:

        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return create_backup_purge_response.CreateBackupPurgeResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/backup-deletions'

        _query_parameters: dict[str, Any] = {}

        resp_instance: create_backup_purge_response.CreateBackupPurgeResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.post(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                json=body.dict() if body else None,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = f'create_backup_deletion for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def read_backup_deletion(
        self, backup_deletion_id: str | None = None, **kwargs
    ) -> read_backup_purge_response.ReadBackupPurgeResponse:
        """Returns a representation of the specified backup deletion request

        Args:
            backup_deletion_id:
                Gets backup deletion request with the specified backup deletion requestor ID.
        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return read_backup_purge_response.ReadBackupPurgeResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/backup-deletions/{backup_deletion_id}'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path, {'backup_deletion_id': backup_deletion_id}
        )

        _query_parameters: dict[str, Any] = {}

        resp_instance: read_backup_purge_response.ReadBackupPurgeResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.get(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = f'read_backup_deletion for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def delete_backup_deletion(
        self, backup_deletion_id: str | None = None, **kwargs
    ) -> delete_backup_purge_response.DeleteBackupPurgeResponse:
        """Deletes a draft backup deletion request

        Args:
            backup_deletion_id:
                Deletes a draft backup deletion with the specified backup deletion request ID.
        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return delete_backup_purge_response.DeleteBackupPurgeResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/backup-deletions/{backup_deletion_id}'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path, {'backup_deletion_id': backup_deletion_id}
        )

        _query_parameters: dict[str, Any] = {}

        resp_instance: delete_backup_purge_response.DeleteBackupPurgeResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.delete(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = f'delete_backup_deletion for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def update_backup_deletion(
        self,
        backup_deletion_id: str | None = None,
        body: update_backup_deletion_v1_request.UpdateBackupDeletionV1Request | None = None,
        **kwargs,
    ) -> update_backup_purge_response.UpdateBackupPurgeResponse:
        """Edits a draft backup deletion request, or submits it for signature.

        Send deletion_status "submitted" to submit the request for signature, or
        "cancelled" to abandon it; both are allowed only from draft. Omit
        deletion_status
        to edit the draft's name, requestor or approver.

        Args:
            backup_deletion_id:
                Creates backup deletion items with the specified backup deletion requestor ID.
            body:

        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return update_backup_purge_response.UpdateBackupPurgeResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/backup-deletions/{backup_deletion_id}'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path, {'backup_deletion_id': backup_deletion_id}
        )

        _query_parameters: dict[str, Any] = {}

        resp_instance: update_backup_purge_response.UpdateBackupPurgeResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.patch(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                json=body.dict() if body else None,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = f'update_backup_deletion for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def list_backup_deletion_items(
        self,
        backup_deletion_id: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        **kwargs,
    ) -> list_backup_purge_items_response.ListBackupPurgeItemsResponse:
        """List items in backup deletion request

        Args:
            backup_deletion_id:
                Performs the operation on the backup deletion request with the specified ID.
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page number used to browse the collection.
                Pages are indexed starting from 1 (i.e., `start=1`).
        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return list_backup_purge_items_response.ListBackupPurgeItemsResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/backup-deletions/{backup_deletion_id}/items'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path, {'backup_deletion_id': backup_deletion_id}
        )

        _query_parameters: dict[str, Any] = {}
        _query_parameters = {
            'limit': limit,
            'start': start,
        }

        resp_instance: list_backup_purge_items_response.ListBackupPurgeItemsResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.get(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = (
                f'list_backup_deletion_items for url {urllib.parse.unquote(resp.url)} failed.'
            )
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def create_backup_deletion_items(
        self,
        backup_deletion_id: str | None = None,
        body: (
            create_backup_deletion_items_v1_request.CreateBackupDeletionItemsV1Request | None
        ) = None,
        **kwargs,
    ) -> create_backup_purge_items_response.CreateBackupPurgeItemsResponse:
        """Create a backup deletion item and add to the backup deletion request

        Args:
            backup_deletion_id:
                Creates backup deletion items with the specified backup deletion ID.
            body:

        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return create_backup_purge_items_response.CreateBackupPurgeItemsResponse.from_response(
                resp
            )

        # Prepare query URL
        _url_path = '/backup-deletions/{backup_deletion_id}/items'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path, {'backup_deletion_id': backup_deletion_id}
        )

        _query_parameters: dict[str, Any] = {}

        resp_instance: create_backup_purge_items_response.CreateBackupPurgeItemsResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.post(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                json=body.dict() if body else None,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = (
                f'create_backup_deletion_items for url {urllib.parse.unquote(resp.url)} failed.'
            )
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def create_backup_deletion_items_preview(
        self,
        backup_deletion_id: str | None = None,
        body: (
            create_backup_deletion_items_preview_v1_request.CreateBackupDeletionItemsPreviewV1Request
            | None
        ) = None,
        **kwargs,
    ) -> create_backup_purge_items_preview_response.CreateBackupPurgeItemsPreviewResponse:
        """Create a backup deletion items preview and returns the taskId for each item

        Args:
            backup_deletion_id:
                Creates backup deletion items preview with the specified backup deletion ID.
            body:

        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return create_backup_purge_items_preview_response.CreateBackupPurgeItemsPreviewResponse.from_response(
                resp
            )

        # Prepare query URL
        _url_path = '/backup-deletions/{backup_deletion_id}/items/preview'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path, {'backup_deletion_id': backup_deletion_id}
        )

        _query_parameters: dict[str, Any] = {}

        resp_instance: (
            create_backup_purge_items_preview_response.CreateBackupPurgeItemsPreviewResponse
        )
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.post(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                json=body.dict() if body else None,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = f'create_backup_deletion_items_preview for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def delete_backup_deletion_item(
        self,
        backup_deletion_id: str | None = None,
        backup_deletion_item_id: str | None = None,
        **kwargs,
    ) -> remove_backup_purge_item_response.RemoveBackupPurgeItemResponse:
        """Remove a backup deletion item from backup deletion request

        Args:
            backup_deletion_id:
                Removes backup deletion item with the specified backup deletion ID.
            backup_deletion_item_id:
                Removes backup deletion item with the specified backup deletion item ID.
        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return remove_backup_purge_item_response.RemoveBackupPurgeItemResponse.from_response(
                resp
            )

        # Prepare query URL
        _url_path = '/backup-deletions/{backup_deletion_id}/items/{backup_deletion_item_id}'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path,
            {
                'backup_deletion_id': backup_deletion_id,
                'backup_deletion_item_id': backup_deletion_item_id,
            },
        )

        _query_parameters: dict[str, Any] = {}

        resp_instance: remove_backup_purge_item_response.RemoveBackupPurgeItemResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.delete(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = (
                f'delete_backup_deletion_item for url {urllib.parse.unquote(resp.url)} failed.'
            )
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def list_backup_deletion_items_preview(
        self,
        backup_deletion_id: str | None = None,
        backup_deletion_item_id: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        **kwargs,
    ) -> list_backup_purge_items_preview_response.ListBackupPurgeItemsPreviewResponse:
        """Returns a representation of the specified backup deletion item preview

        Args:
            backup_deletion_id:
                Lists backup deletion items preview with the specified backup deletion ID.
            backup_deletion_item_id:
                Lists backup deletion items preview with the specified backup deletion item ID.
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page number used to browse the collection.
                Pages are indexed starting from 1 (i.e., `start=1`).
        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return list_backup_purge_items_preview_response.ListBackupPurgeItemsPreviewResponse.from_response(
                resp
            )

        # Prepare query URL
        _url_path = '/backup-deletions/{backup_deletion_id}/items/{backup_deletion_item_id}/preview'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path,
            {
                'backup_deletion_id': backup_deletion_id,
                'backup_deletion_item_id': backup_deletion_item_id,
            },
        )

        _query_parameters: dict[str, Any] = {}
        _query_parameters = {
            'limit': limit,
            'start': start,
        }

        resp_instance: list_backup_purge_items_preview_response.ListBackupPurgeItemsPreviewResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.get(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = f'list_backup_deletion_items_preview for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance


class BackupDeletionV1ControllerPaginator:
    """A Controller to access Endpoints for backup-deletion resource with pagination."""

    def __init__(self, controller: base_controller.BaseController) -> None:
        self.controller = controller

    @retrying.retry(
        retry_on_exception=requests.exceptions.ConnectionError,
        wait_exponential_multiplier=2000,
        stop_max_attempt_number=5,
    )
    def list_backup_deletions(
        self,
        limit: int | None = None,
        start: str | None = None,
        filter: (
            backup_deletion_types.ListBackupDeletionsV1FilterT
            | backup_deletion_types.ListBackupDeletionsV1FilterTypeDef
            | None
        ) = None,
        **kwargs,
    ) -> Iterator[list_backup_purge_response.ListBackupPurgeResponse]:
        """Lists all Backup Deletion Requests

        Args:
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page number used to browse the collection.
                Pages are indexed starting from 1 (i.e., `start=1`).
            filter:
                Narrows down the results to only the items that satisfy the filter criteria. The
                following table lists
                the supported filter fields for this resource and the filter conditions that can
                be applied on those fields:

                +-----------------+------------------+-----------------------------------------+
                |      Field      | Filter Condition |               Description               |
                +=================+==================+=========================================+
                | deletion_status | $in              | Denotes the deletion status of the      |
                |                 |                  | backup deletion request                 |
                |                 |                  | with other filters still applied. For   |
                |                 |                  | example,                                |
                |                 |                  | filter={"deletion_status":{"$in":["subm |
                |                 |                  | itted", "completed"]}}                  |
                +-----------------+------------------+-----------------------------------------+

        """
        controller = BackupDeletionV1Controller(self.controller)
        while True:
            response = controller.list_backup_deletions(
                limit=limit, start=start, filter=filter, **kwargs
            )
            yield response
            next_link = response.Links.Next  # type: ignore
            if not next_link:
                break
            next_link = next_link.Href
            if match := re.search(r'start=([^&]+)', next_link):  # type: ignore
                start = match.group(1)
            else:
                raise clumio_exception.ClumioException(
                    'Next link is malformed. Please contact clumio support.'
                )

    @retrying.retry(
        retry_on_exception=requests.exceptions.ConnectionError,
        wait_exponential_multiplier=2000,
        stop_max_attempt_number=5,
    )
    def list_backup_deletion_items(
        self,
        backup_deletion_id: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        **kwargs,
    ) -> Iterator[list_backup_purge_items_response.ListBackupPurgeItemsResponse]:
        """List items in backup deletion request

        Args:
            backup_deletion_id:
                Performs the operation on the backup deletion request with the specified ID.
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page number used to browse the collection.
                Pages are indexed starting from 1 (i.e., `start=1`).
        """
        controller = BackupDeletionV1Controller(self.controller)
        while True:
            response = controller.list_backup_deletion_items(
                backup_deletion_id=backup_deletion_id, limit=limit, start=start, **kwargs
            )
            yield response
            next_link = response.Links.Next  # type: ignore
            if not next_link:
                break
            next_link = next_link.Href
            if match := re.search(r'start=([^&]+)', next_link):  # type: ignore
                start = match.group(1)
            else:
                raise clumio_exception.ClumioException(
                    'Next link is malformed. Please contact clumio support.'
                )

    @retrying.retry(
        retry_on_exception=requests.exceptions.ConnectionError,
        wait_exponential_multiplier=2000,
        stop_max_attempt_number=5,
    )
    def list_backup_deletion_items_preview(
        self,
        backup_deletion_id: str | None = None,
        backup_deletion_item_id: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        **kwargs,
    ) -> Iterator[list_backup_purge_items_preview_response.ListBackupPurgeItemsPreviewResponse]:
        """Returns a representation of the specified backup deletion item preview

        Args:
            backup_deletion_id:
                Lists backup deletion items preview with the specified backup deletion ID.
            backup_deletion_item_id:
                Lists backup deletion items preview with the specified backup deletion item ID.
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page number used to browse the collection.
                Pages are indexed starting from 1 (i.e., `start=1`).
        """
        controller = BackupDeletionV1Controller(self.controller)
        while True:
            response = controller.list_backup_deletion_items_preview(
                backup_deletion_id=backup_deletion_id,
                backup_deletion_item_id=backup_deletion_item_id,
                limit=limit,
                start=start,
                **kwargs,
            )
            yield response
            next_link = response.Links.Next  # type: ignore
            if not next_link:
                break
            next_link = next_link.Href
            if match := re.search(r'start=([^&]+)', next_link):  # type: ignore
                start = match.group(1)
            else:
                raise clumio_exception.ClumioException(
                    'Next link is malformed. Please contact clumio support.'
                )
