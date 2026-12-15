"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class ItchioClient(CrawloraClient):
    """Synchronous itch.io API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-itchio-python/0.1.0')
        super().__init__(*args, **kwargs)

    def browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    def browse_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-browse-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def bundle(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-bundle', params, response_type=response_type, timeout=timeout, headers=headers)

    def catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def creator(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-creator', params, response_type=response_type, timeout=timeout, headers=headers)

    def devlogs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-devlogs', params, response_type=response_type, timeout=timeout, headers=headers)

    def top_rated(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-top-rated', params, response_type=response_type, timeout=timeout, headers=headers)

    def jams_browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-jams-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    def jam_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-jam-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def jams_entries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-jams-entries', params, response_type=response_type, timeout=timeout, headers=headers)

    def jams_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-jams-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def jams_overview(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-jams-overview', params, response_type=response_type, timeout=timeout, headers=headers)

    def jams_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-jams-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def jams_results_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-jams-results-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def jams_submission(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-jams-submission', params, response_type=response_type, timeout=timeout, headers=headers)

    def project(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-project', params, response_type=response_type, timeout=timeout, headers=headers)

    def project_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-project-data', params, response_type=response_type, timeout=timeout, headers=headers)

    def project_devlog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-project-devlog', params, response_type=response_type, timeout=timeout, headers=headers)

    def sale(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-sale', params, response_type=response_type, timeout=timeout, headers=headers)

    def sales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-sales', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('itchio-tags', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncItchioClient(AsyncCrawloraClient):
    """Asynchronous itch.io API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-itchio-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    async def browse_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-browse-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def bundle(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-bundle', params, response_type=response_type, timeout=timeout, headers=headers)

    async def catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def creator(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-creator', params, response_type=response_type, timeout=timeout, headers=headers)

    async def devlogs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-devlogs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def top_rated(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-top-rated', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jams_browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-jams-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jam_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-jam-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jams_entries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-jams-entries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jams_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-jams-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jams_overview(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-jams-overview', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jams_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-jams-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jams_results_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-jams-results-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jams_submission(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-jams-submission', params, response_type=response_type, timeout=timeout, headers=headers)

    async def project(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-project', params, response_type=response_type, timeout=timeout, headers=headers)

    async def project_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-project-data', params, response_type=response_type, timeout=timeout, headers=headers)

    async def project_devlog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-project-devlog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sale(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-sale', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-sales', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('itchio-tags', params, response_type=response_type, timeout=timeout, headers=headers)
