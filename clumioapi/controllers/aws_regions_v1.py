#
# Copyright 2023. Clumio, A Commvault Company.
#

import re
from typing import Any, Iterator
import urllib.parse

from clumioapi import sdk_version
from clumioapi.controllers import base_controller
from clumioapi.exceptions import clumio_exception
from clumioapi.models import list_aws_regions_response
import requests
import retrying


class AwsRegionsV1Controller:
    """A Controller to access Endpoints for aws-regions resource."""

    def __init__(self, controller: base_controller.BaseController) -> None:
        self.controller = controller
        self.client = self.controller.client
        self.headers = {
            'accept': 'application/api.clumio.aws-regions=v1+json',
            'x-clumio-organizationalunit-context': self.controller.config.organizational_unit_context,
            'x-clumio-api-client': 'clumio-python-sdk',
            'x-clumio-sdk-version': f'clumio-python-sdk:{sdk_version}',
        }
        if self.controller.config.custom_headers != None:
            self.headers.update(self.controller.config.custom_headers)

    def list_connection_aws_regions(
        self, limit: int | None = None, start: str | None = None, **kwargs
    ) -> list_aws_regions_response.ListAWSRegionsResponse:
        """Returns a list of valid regions for creating AWS connections

        Args:
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page token used to browse the collection. Leave this parameter empty to
                get the first page.
                The response carries the token for the next page in its `_links._next.href`
                link; when that link
                is absent, there are no more pages.
        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return list_aws_regions_response.ListAWSRegionsResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/connections/aws/regions'

        if start:
            _url_path = f'{_url_path}?start={start}'

        _query_parameters: dict[str, Any] = {}
        _query_parameters = {
            'limit': limit,
        }

        resp_instance: list_aws_regions_response.ListAWSRegionsResponse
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
                f'list_connection_aws_regions for url {urllib.parse.unquote(resp.url)} failed.'
            )
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance


class AwsRegionsV1ControllerPaginator:
    """A Controller to access Endpoints for aws-regions resource with pagination."""

    def __init__(self, controller: base_controller.BaseController) -> None:
        self.controller = controller

    @retrying.retry(
        retry_on_exception=requests.exceptions.ConnectionError,
        wait_exponential_multiplier=2000,
        stop_max_attempt_number=5,
    )
    def list_connection_aws_regions(
        self, limit: int | None = None, start: str | None = None, **kwargs
    ) -> Iterator[list_aws_regions_response.ListAWSRegionsResponse]:
        """Returns a list of valid regions for creating AWS connections

        Args:
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page token used to browse the collection. Leave this parameter empty to
                get the first page.
                The response carries the token for the next page in its `_links._next.href`
                link; when that link
                is absent, there are no more pages.
        """
        controller = AwsRegionsV1Controller(self.controller)
        while True:
            response = controller.list_connection_aws_regions(limit=limit, start=start, **kwargs)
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
