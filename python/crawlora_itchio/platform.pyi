from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelItchioTagsResponseDoc = TypedDict('ModelItchioTagsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelItchioSearchResponseDoc = TypedDict('ModelItchioSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioSearchResult],
    'msg': NotRequired[str],
}, total=False)

ModelItchioSearchResult = TypedDict('ModelItchioSearchResult', {
    'active_facets': NotRequired[list[ModelItchioLink]],
    'facet_groups': NotRequired[list[ModelItchioSearchFacetGroup]],
    'facets': NotRequired[str],
    'items': NotRequired[list[ModelItchioItem]],
    'jam_state': NotRequired[str],
    'jam_states': NotRequired[list[ModelItchioBrowseOption]],
    'jams': NotRequired[list[ModelItchioJamCard]],
    'num_items': NotRequired[int],
    'query': NotRequired[str],
    'stats_text': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelItchioJamCard = TypedDict('ModelItchioJamCard', {
    'cover_url': NotRequired[str],
    'dates': NotRequired[list[ModelItchioJamDate]],
    'duration': NotRequired[str],
    'featured': NotRequired[bool],
    'hosted_by_text': NotRequired[str],
    'hosts': NotRequired[list[ModelItchioLink]],
    'ranked': NotRequired[bool],
    'results_url': NotRequired[str],
    'stats': NotRequired[list[ModelItchioJamStat]],
    'timing_text': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioJamStat = TypedDict('ModelItchioJamStat', {
    'label': NotRequired[str],
    'url': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelItchioLink = TypedDict('ModelItchioLink', {
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioJamDate = TypedDict('ModelItchioJamDate', {
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelItchioBrowseOption = TypedDict('ModelItchioBrowseOption', {
    'action': NotRequired[str],
    'label': NotRequired[str],
    'path': NotRequired[str],
    'selected': NotRequired[bool],
}, total=False)

ModelItchioItem = TypedDict('ModelItchioItem', {
    'creator': NotRequired[str],
    'creator_url': NotRequired[str],
    'description': NotRequired[str],
    'genre': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'price': NotRequired[str],
    'rating': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioSearchFacetGroup = TypedDict('ModelItchioSearchFacetGroup', {
    'label': NotRequired[str],
    'values': NotRequired[list[ModelItchioSearchFacetValue]],
}, total=False)

ModelItchioSearchFacetValue = TypedDict('ModelItchioSearchFacetValue', {
    'active': NotRequired[bool],
    'count': NotRequired[str],
    'facets': NotRequired[str],
    'login_required': NotRequired[bool],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioSalesResponseDoc = TypedDict('ModelItchioSalesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioSalesListing],
    'msg': NotRequired[str],
}, total=False)

ModelItchioSalesListing = TypedDict('ModelItchioSalesListing', {
    'editors_picks': NotRequired[list[dict[str, Any]]],
    'event': NotRequired[ModelItchioSaleEvent],
    'games': NotRequired[list[ModelItchioSaleGame]],
    'heading': NotRequired[str],
    'items': NotRequired[list[ModelItchioSaleRow]],
    'num_games': NotRequired[int],
    'num_items': NotRequired[int],
    'path': NotRequired[str],
}, total=False)

ModelItchioSaleRow = TypedDict('ModelItchioSaleRow', {
    'author': NotRequired[ModelItchioLink],
    'deal_text': NotRequired[str],
    'end_date': NotRequired[str],
    'ends_text': NotRequired[str],
    'goal': NotRequired[ModelItchioSaleGoal],
    'id': NotRequired[str],
    'original_price': NotRequired[str],
    'path': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'price': NotRequired[str],
    'rate': NotRequired[str],
    'rate_label': NotRequired[str],
    'reverse_sale': NotRequired[bool],
    'savings': NotRequired[str],
    'thumbnails': NotRequired[list[str]],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioSaleGoal = TypedDict('ModelItchioSaleGoal', {
    'progress_width': NotRequired[str],
    'stats': NotRequired[list[ModelItchioSaleStat]],
}, total=False)

ModelItchioSaleStat = TypedDict('ModelItchioSaleStat', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelItchioSaleGame = TypedDict('ModelItchioSaleGame', {
    'creator': NotRequired[str],
    'creator_url': NotRequired[str],
    'description': NotRequired[str],
    'discount': NotRequired[str],
    'genre': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'price': NotRequired[str],
    'rating': NotRequired[str],
    'sale_path': NotRequired[str],
    'sale_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioSaleEvent = TypedDict('ModelItchioSaleEvent', {
    'dates': NotRequired[str],
    'ends_text': NotRequired[str],
    'num_pages': NotRequired[int],
    'page': NotRequired[int],
    'stats': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelItchioSaleResponseDoc = TypedDict('ModelItchioSaleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioSale],
    'msg': NotRequired[str],
}, total=False)

ModelItchioSale = TypedDict('ModelItchioSale', {
    'actual_price': NotRequired[int],
    'bundle_price': NotRequired[str],
    'can_be_bought': NotRequired[bool],
    'end_date': NotRequired[str],
    'ends_text': NotRequired[str],
    'goal': NotRequired[ModelItchioSaleGoal],
    'host': NotRequired[ModelItchioLink],
    'id': NotRequired[str],
    'includes_text': NotRequired[str],
    'items': NotRequired[list[ModelItchioItem]],
    'more_sales': NotRequired[list[ModelItchioSaleRow]],
    'num_items': NotRequired[int],
    'path': NotRequired[str],
    'percent_off': NotRequired[str],
    'rate_text': NotRequired[str],
    'regular_text': NotRequired[str],
    'start_date': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioProjectDevlogResponseDoc = TypedDict('ModelItchioProjectDevlogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioProjectDevlog],
    'msg': NotRequired[str],
}, total=False)

ModelItchioProjectDevlog = TypedDict('ModelItchioProjectDevlog', {
    'num_items': NotRequired[int],
    'posts': NotRequired[list[ModelItchioProjectDevlogPost]],
    'project_url': NotRequired[str],
}, total=False)

ModelItchioProjectDevlogPost = TypedDict('ModelItchioProjectDevlogPost', {
    'author': NotRequired[ModelItchioLink],
    'date': NotRequired[str],
    'date_text': NotRequired[str],
    'image_url': NotRequired[str],
    'likes': NotRequired[str],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioProjectResponseDoc = TypedDict('ModelItchioProjectResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioProject],
    'msg': NotRequired[str],
}, total=False)

ModelItchioProject = TypedDict('ModelItchioProject', {
    'description': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'information': NotRequired[list[ModelItchioInformation]],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioInformation = TypedDict('ModelItchioInformation', {
    'label': NotRequired[str],
    'links': NotRequired[list[ModelItchioLink]],
    'value': NotRequired[str],
}, total=False)

ModelItchioJamSubmissionResponseDoc = TypedDict('ModelItchioJamSubmissionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioJamSubmission],
    'msg': NotRequired[str],
}, total=False)

ModelItchioJamSubmission = TypedDict('ModelItchioJamSubmission', {
    'creators': NotRequired[list[ModelItchioLink]],
    'game_id': NotRequired[int],
    'jam_title': NotRequired[str],
    'jam_url': NotRequired[str],
    'path': NotRequired[str],
    'project_url': NotRequired[str],
    'ranking_text': NotRequired[str],
    'results_available': NotRequired[bool],
    'results_url': NotRequired[str],
    'scores': NotRequired[list[ModelItchioJamCriterionScore]],
    'submitted_by_text': NotRequired[str],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioJamCriterionScore = TypedDict('ModelItchioJamCriterionScore', {
    'label': NotRequired[str],
    'path': NotRequired[str],
    'rank': NotRequired[str],
    'raw_score': NotRequired[str],
    'score': NotRequired[str],
}, total=False)

ModelItchioJamResultsOptionsResponseDoc = TypedDict('ModelItchioJamResultsOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioJamResultsOptions],
    'msg': NotRequired[str],
}, total=False)

ModelItchioJamResultsOptions = TypedDict('ModelItchioJamResultsOptions', {
    'criteria': NotRequired[list[ModelItchioJamResultCriterion]],
    'jam_url': NotRequired[str],
    'path': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelItchioJamResultCriterion = TypedDict('ModelItchioJamResultCriterion', {
    'label': NotRequired[str],
    'path': NotRequired[str],
    'selected': NotRequired[bool],
}, total=False)

ModelItchioJamResultsResponseDoc = TypedDict('ModelItchioJamResultsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioJamResults],
    'msg': NotRequired[str],
}, total=False)

ModelItchioJamResults = TypedDict('ModelItchioJamResults', {
    'items': NotRequired[list[ModelItchioJamRankedGame]],
    'num_items': NotRequired[int],
    'page': NotRequired[int],
    'page_label': NotRequired[str],
    'pagination': NotRequired[list[ModelItchioLink]],
    'path': NotRequired[str],
    'summary_text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelItchioJamRankedGame = TypedDict('ModelItchioJamRankedGame', {
    'cover_url': NotRequired[str],
    'creators': NotRequired[list[ModelItchioLink]],
    'rank': NotRequired[str],
    'ranking_text': NotRequired[str],
    'scores': NotRequired[list[ModelItchioJamCriterionScore]],
    'submission_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioJamOverviewResponseDoc = TypedDict('ModelItchioJamOverviewResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioJamOverview],
    'msg': NotRequired[str],
}, total=False)

ModelItchioJamOverview = TypedDict('ModelItchioJamOverview', {
    'banner_url': NotRequired[str],
    'description': NotRequired[str],
    'end_date': NotRequired[str],
    'hosting_links': NotRequired[list[ModelItchioLink]],
    'hosting_text': NotRequired[str],
    'id': NotRequired[int],
    'navigation': NotRequired[list[ModelItchioLink]],
    'path': NotRequired[str],
    'start_date': NotRequired[str],
    'stats': NotRequired[list[ModelItchioJamOverviewStat]],
    'status_text': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'voting_end_date': NotRequired[str],
}, total=False)

ModelItchioJamOverviewStat = TypedDict('ModelItchioJamOverviewStat', {
    'label': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelItchioJamBrowseOptionsResponseDoc = TypedDict('ModelItchioJamBrowseOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioJamBrowseOptions],
    'msg': NotRequired[str],
}, total=False)

ModelItchioJamBrowseOptions = TypedDict('ModelItchioJamBrowseOptions', {
    'groups': NotRequired[list[ModelItchioJamFilterGroup]],
    'links': NotRequired[list[ModelItchioBrowseOption]],
    'path': NotRequired[str],
    'sorts': NotRequired[list[ModelItchioBrowseOption]],
}, total=False)

ModelItchioJamFilterGroup = TypedDict('ModelItchioJamFilterGroup', {
    'clear_path': NotRequired[str],
    'label': NotRequired[str],
    'values': NotRequired[list[ModelItchioBrowseOption]],
}, total=False)

ModelItchioJamEntriesResponseDoc = TypedDict('ModelItchioJamEntriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioJamEntries],
    'msg': NotRequired[str],
}, total=False)

ModelItchioJamEntries = TypedDict('ModelItchioJamEntries', {
    'entries_url': NotRequired[str],
    'generated_on': NotRequired[float],
    'jam_games': NotRequired[list[ModelItchioJamEntry]],
    'path': NotRequired[str],
}, total=False)

ModelItchioJamEntry = TypedDict('ModelItchioJamEntry', {
    'contributors': NotRequired[list[ModelItchioJamEntryCredit]],
    'coolness': NotRequired[int],
    'created_at': NotRequired[str],
    'game': NotRequired[ModelItchioJamEntryGame],
    'id': NotRequired[int],
    'rating_count': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelItchioJamEntryGame = TypedDict('ModelItchioJamEntryGame', {
    'cover': NotRequired[str],
    'cover_color': NotRequired[str],
    'gif_cover': NotRequired[str],
    'id': NotRequired[int],
    'platforms': NotRequired[list[str]],
    'price': NotRequired[str],
    'short_text': NotRequired[str],
    'tags': NotRequired[list[ModelItchioJamEntryCredit]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'user': NotRequired[ModelItchioJamEntryUser],
}, total=False)

ModelItchioJamEntryUser = TypedDict('ModelItchioJamEntryUser', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioJamEntryCredit = TypedDict('ModelItchioJamEntryCredit', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioJamCalendarResponseDoc = TypedDict('ModelItchioJamCalendarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioJamCalendar],
    'msg': NotRequired[str],
}, total=False)

ModelItchioJamCalendar = TypedDict('ModelItchioJamCalendar', {
    'jams': NotRequired[list[ModelItchioCalendarJam]],
}, total=False)

ModelItchioCalendarJam = TypedDict('ModelItchioCalendarJam', {
    'end_date': NotRequired[str],
    'featured': NotRequired[int],
    'highlight': NotRequired[dict[str, Any]],
    'hue': NotRequired[int],
    'id': NotRequired[int],
    'joined': NotRequired[int],
    'start_date': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'voting_end_date': NotRequired[str],
}, total=False)

ModelItchioJamListingResponseDoc = TypedDict('ModelItchioJamListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioJamListing],
    'msg': NotRequired[str],
}, total=False)

ModelItchioJamListing = TypedDict('ModelItchioJamListing', {
    'items': NotRequired[list[ModelItchioJamCard]],
    'num_items': NotRequired[int],
    'page': NotRequired[int],
    'pagination': NotRequired[list[ModelItchioLink]],
    'path': NotRequired[str],
}, total=False)

ModelItchioListingResponseDoc = TypedDict('ModelItchioListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioListing],
    'msg': NotRequired[str],
}, total=False)

ModelItchioListing = TypedDict('ModelItchioListing', {
    'classification': NotRequired[str],
    'items': NotRequired[list[ModelItchioItem]],
    'num_items': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

ModelItchioDevlogsResponseDoc = TypedDict('ModelItchioDevlogsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioDevlogListing],
    'msg': NotRequired[str],
}, total=False)

ModelItchioDevlogListing = TypedDict('ModelItchioDevlogListing', {
    'next_page_url': NotRequired[str],
    'num_items': NotRequired[int],
    'page': NotRequired[int],
    'path': NotRequired[str],
    'posts': NotRequired[list[ModelItchioDevlogPost]],
}, total=False)

ModelItchioDevlogPost = TypedDict('ModelItchioDevlogPost', {
    'comments': NotRequired[str],
    'details': NotRequired[list[str]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'likes': NotRequired[str],
    'post_type': NotRequired[ModelItchioLink],
    'project': NotRequired[ModelItchioLink],
    'project_id': NotRequired[str],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioCreatorResponseDoc = TypedDict('ModelItchioCreatorResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioCreator],
    'msg': NotRequired[str],
}, total=False)

ModelItchioCreator = TypedDict('ModelItchioCreator', {
    'banner_url': NotRequired[str],
    'items': NotRequired[list[ModelItchioItem]],
    'links': NotRequired[list[ModelItchioLink]],
    'name': NotRequired[str],
    'num_items': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelItchioBundleResponseDoc = TypedDict('ModelItchioBundleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioBundle],
    'msg': NotRequired[str],
}, total=False)

ModelItchioBundle = TypedDict('ModelItchioBundle', {
    'actual_price': NotRequired[int],
    'can_be_bought': NotRequired[bool],
    'classification_names': NotRequired[dict[str, Any]],
    'end_date': NotRequired[str],
    'extras': NotRequired[list[str]],
    'games': NotRequired[list[dict[str, Any]]],
    'games_url': NotRequired[str],
    'goal': NotRequired[ModelItchioSaleGoal],
    'group_noun': NotRequired[str],
    'host_text': NotRequired[str],
    'hosts': NotRequired[list[ModelItchioLink]],
    'id': NotRequired[str],
    'includes_text': NotRequired[str],
    'num_items': NotRequired[int],
    'path': NotRequired[str],
    'price_text': NotRequired[str],
    'rate_text': NotRequired[str],
    'register_hit_url': NotRequired[str],
    'regular_text': NotRequired[str],
    'start_date': NotRequired[str],
    'tiers': NotRequired[list[dict[str, Any]]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelItchioBrowseOptionsResponseDoc = TypedDict('ModelItchioBrowseOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelItchioBrowseOptions],
    'msg': NotRequired[str],
}, total=False)

ModelItchioBrowseOptions = TypedDict('ModelItchioBrowseOptions', {
    'classification': NotRequired[str],
    'current_facets': NotRequired[dict[str, Any]],
    'groups': NotRequired[list[ModelItchioBrowseGroup]],
    'open_tag_vocabulary': NotRequired[bool],
    'path': NotRequired[str],
    'sorts': NotRequired[list[ModelItchioBrowseOption]],
    'tags_endpoint': NotRequired[str],
}, total=False)

ModelItchioBrowseGroup = TypedDict('ModelItchioBrowseGroup', {
    'label': NotRequired[str],
    'values': NotRequired[list[ModelItchioBrowseOption]],
}, total=False)

ItchioBrowseResponse = ModelItchioListingResponseDoc
ItchioBrowseParams = TypedDict('ItchioBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

ItchioBrowseOptionsResponse = ModelItchioBrowseOptionsResponseDoc
ItchioBrowseOptionsParams = TypedDict('ItchioBrowseOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

ItchioBundleResponse = ModelItchioBundleResponseDoc
ItchioBundleParams = TypedDict('ItchioBundleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

ItchioCatalogResponse = ModelItchioListingResponseDoc
ItchioCatalogParams = TypedDict('ItchioCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'classification': Required[Literal['games', 'tools', 'game-assets', 'comics', 'books', 'physical-games', 'soundtracks', 'game-mods', 'misc']],
}, total=False)

ItchioCreatorResponse = ModelItchioCreatorResponseDoc
ItchioCreatorParams = TypedDict('ItchioCreatorParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

ItchioDevlogsResponse = ModelItchioDevlogsResponseDoc
ItchioDevlogsParams = TypedDict('ItchioDevlogsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort': NotRequired[Literal['new-and-popular', 'most-recent', 'most-popular']],
    'project_type': NotRequired[Literal['games', 'game-assets', 'physical-games', 'tools', 'comics', 'books']],
    'post_type': NotRequired[Literal['major-update', 'postmortems', 'game-design', 'tech-discussion', 'tutorials', 'post_type-announcement', 'culture', 'marketing']],
    'page': NotRequired[int],
}, total=False)

ItchioTopRatedResponse = ModelItchioListingResponseDoc
ItchioTopRatedParams = TypedDict('ItchioTopRatedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
}, total=False)

ItchioJamsBrowseResponse = ModelItchioJamListingResponseDoc
ItchioJamsBrowseParams = TypedDict('ItchioJamsBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

ItchioJamCalendarResponse = ModelItchioJamCalendarResponseDoc
ItchioJamCalendarParams = TypedDict('ItchioJamCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

ItchioJamsEntriesResponse = ModelItchioJamEntriesResponseDoc
ItchioJamsEntriesParams = TypedDict('ItchioJamsEntriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

ItchioJamsOptionsResponse = ModelItchioJamBrowseOptionsResponseDoc
ItchioJamsOptionsParams = TypedDict('ItchioJamsOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
}, total=False)

ItchioJamsOverviewResponse = ModelItchioJamOverviewResponseDoc
ItchioJamsOverviewParams = TypedDict('ItchioJamsOverviewParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

ItchioJamsResultsResponse = ModelItchioJamResultsResponseDoc
ItchioJamsResultsParams = TypedDict('ItchioJamsResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

ItchioJamsResultsOptionsResponse = ModelItchioJamResultsOptionsResponseDoc
ItchioJamsResultsOptionsParams = TypedDict('ItchioJamsResultsOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

ItchioJamsSubmissionResponse = ModelItchioJamSubmissionResponseDoc
ItchioJamsSubmissionParams = TypedDict('ItchioJamsSubmissionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

ItchioProjectResponse = ModelItchioProjectResponseDoc
ItchioProjectParams = TypedDict('ItchioProjectParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

ItchioProjectDataResponse = ModelItchioTagsResponseDoc
ItchioProjectDataParams = TypedDict('ItchioProjectDataParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

ItchioProjectDevlogResponse = ModelItchioProjectDevlogResponseDoc
ItchioProjectDevlogParams = TypedDict('ItchioProjectDevlogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

ItchioSaleResponse = ModelItchioSaleResponseDoc
ItchioSaleParams = TypedDict('ItchioSaleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

ItchioSalesResponse = ModelItchioSalesResponseDoc
ItchioSalesParams = TypedDict('ItchioSalesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['sales', 'bundles', 'co-op']],
    'goal': NotRequired[Literal['all', 'with-goal']],
}, total=False)

ItchioSearchResponse = ModelItchioSearchResponseDoc
ItchioSearchParams = TypedDict('ItchioSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'type': NotRequired[Literal['projects', 'jams']],
    'facets': NotRequired[str],
    'jam_state': NotRequired[Literal['before', 'during_submit', 'during_voting', 'finished']],
}, total=False)

ItchioTagsResponse = ModelItchioTagsResponseDoc
ItchioTagsParams = TypedDict('ItchioTagsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'classification': Required[Literal['games', 'tools', 'game-assets', 'comics', 'books', 'physical-games', 'soundtracks', 'game-mods', 'misc']],
}, total=False)

class ItchioGroup:
    @overload
    def browse(self, **params: Unpack[ItchioBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[ItchioBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[ItchioBrowseDefaultParams]) -> ItchioBrowseResponse: ...
    @overload
    def browse_options(self, **params: Unpack[ItchioBrowseOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def browse_options(self, **params: Unpack[ItchioBrowseOptionsTextResponseParams]) -> str: ...
    @overload
    def browse_options(self, **params: Unpack[ItchioBrowseOptionsDefaultParams]) -> ItchioBrowseOptionsResponse: ...
    @overload
    def bundle(self, **params: Unpack[ItchioBundleStreamParams]) -> BinaryIO: ...
    @overload
    def bundle(self, **params: Unpack[ItchioBundleTextResponseParams]) -> str: ...
    @overload
    def bundle(self, **params: Unpack[ItchioBundleDefaultParams]) -> ItchioBundleResponse: ...
    @overload
    def catalog(self, **params: Unpack[ItchioCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def catalog(self, **params: Unpack[ItchioCatalogTextResponseParams]) -> str: ...
    @overload
    def catalog(self, **params: Unpack[ItchioCatalogDefaultParams]) -> ItchioCatalogResponse: ...
    @overload
    def creator(self, **params: Unpack[ItchioCreatorStreamParams]) -> BinaryIO: ...
    @overload
    def creator(self, **params: Unpack[ItchioCreatorTextResponseParams]) -> str: ...
    @overload
    def creator(self, **params: Unpack[ItchioCreatorDefaultParams]) -> ItchioCreatorResponse: ...
    @overload
    def devlogs(self, **params: Unpack[ItchioDevlogsStreamParams]) -> BinaryIO: ...
    @overload
    def devlogs(self, **params: Unpack[ItchioDevlogsTextResponseParams]) -> str: ...
    @overload
    def devlogs(self, **params: Unpack[ItchioDevlogsDefaultParams]) -> ItchioDevlogsResponse: ...
    @overload
    def top_rated(self, **params: Unpack[ItchioTopRatedStreamParams]) -> BinaryIO: ...
    @overload
    def top_rated(self, **params: Unpack[ItchioTopRatedTextResponseParams]) -> str: ...
    @overload
    def top_rated(self, **params: Unpack[ItchioTopRatedDefaultParams]) -> ItchioTopRatedResponse: ...
    @overload
    def jams_browse(self, **params: Unpack[ItchioJamsBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def jams_browse(self, **params: Unpack[ItchioJamsBrowseTextResponseParams]) -> str: ...
    @overload
    def jams_browse(self, **params: Unpack[ItchioJamsBrowseDefaultParams]) -> ItchioJamsBrowseResponse: ...
    @overload
    def jam_calendar(self, **params: Unpack[ItchioJamCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def jam_calendar(self, **params: Unpack[ItchioJamCalendarTextResponseParams]) -> str: ...
    @overload
    def jam_calendar(self, **params: Unpack[ItchioJamCalendarDefaultParams]) -> ItchioJamCalendarResponse: ...
    @overload
    def jams_entries(self, **params: Unpack[ItchioJamsEntriesStreamParams]) -> BinaryIO: ...
    @overload
    def jams_entries(self, **params: Unpack[ItchioJamsEntriesTextResponseParams]) -> str: ...
    @overload
    def jams_entries(self, **params: Unpack[ItchioJamsEntriesDefaultParams]) -> ItchioJamsEntriesResponse: ...
    @overload
    def jams_options(self, **params: Unpack[ItchioJamsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def jams_options(self, **params: Unpack[ItchioJamsOptionsTextResponseParams]) -> str: ...
    @overload
    def jams_options(self, **params: Unpack[ItchioJamsOptionsDefaultParams]) -> ItchioJamsOptionsResponse: ...
    @overload
    def jams_overview(self, **params: Unpack[ItchioJamsOverviewStreamParams]) -> BinaryIO: ...
    @overload
    def jams_overview(self, **params: Unpack[ItchioJamsOverviewTextResponseParams]) -> str: ...
    @overload
    def jams_overview(self, **params: Unpack[ItchioJamsOverviewDefaultParams]) -> ItchioJamsOverviewResponse: ...
    @overload
    def jams_results(self, **params: Unpack[ItchioJamsResultsStreamParams]) -> BinaryIO: ...
    @overload
    def jams_results(self, **params: Unpack[ItchioJamsResultsTextResponseParams]) -> str: ...
    @overload
    def jams_results(self, **params: Unpack[ItchioJamsResultsDefaultParams]) -> ItchioJamsResultsResponse: ...
    @overload
    def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsTextResponseParams]) -> str: ...
    @overload
    def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsDefaultParams]) -> ItchioJamsResultsOptionsResponse: ...
    @overload
    def jams_submission(self, **params: Unpack[ItchioJamsSubmissionStreamParams]) -> BinaryIO: ...
    @overload
    def jams_submission(self, **params: Unpack[ItchioJamsSubmissionTextResponseParams]) -> str: ...
    @overload
    def jams_submission(self, **params: Unpack[ItchioJamsSubmissionDefaultParams]) -> ItchioJamsSubmissionResponse: ...
    @overload
    def project(self, **params: Unpack[ItchioProjectStreamParams]) -> BinaryIO: ...
    @overload
    def project(self, **params: Unpack[ItchioProjectTextResponseParams]) -> str: ...
    @overload
    def project(self, **params: Unpack[ItchioProjectDefaultParams]) -> ItchioProjectResponse: ...
    @overload
    def project_data(self, **params: Unpack[ItchioProjectDataStreamParams]) -> BinaryIO: ...
    @overload
    def project_data(self, **params: Unpack[ItchioProjectDataTextResponseParams]) -> str: ...
    @overload
    def project_data(self, **params: Unpack[ItchioProjectDataDefaultParams]) -> ItchioProjectDataResponse: ...
    @overload
    def project_devlog(self, **params: Unpack[ItchioProjectDevlogStreamParams]) -> BinaryIO: ...
    @overload
    def project_devlog(self, **params: Unpack[ItchioProjectDevlogTextResponseParams]) -> str: ...
    @overload
    def project_devlog(self, **params: Unpack[ItchioProjectDevlogDefaultParams]) -> ItchioProjectDevlogResponse: ...
    @overload
    def sale(self, **params: Unpack[ItchioSaleStreamParams]) -> BinaryIO: ...
    @overload
    def sale(self, **params: Unpack[ItchioSaleTextResponseParams]) -> str: ...
    @overload
    def sale(self, **params: Unpack[ItchioSaleDefaultParams]) -> ItchioSaleResponse: ...
    @overload
    def sales(self, **params: Unpack[ItchioSalesStreamParams]) -> BinaryIO: ...
    @overload
    def sales(self, **params: Unpack[ItchioSalesTextResponseParams]) -> str: ...
    @overload
    def sales(self, **params: Unpack[ItchioSalesDefaultParams]) -> ItchioSalesResponse: ...
    @overload
    def search(self, **params: Unpack[ItchioSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ItchioSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ItchioSearchDefaultParams]) -> ItchioSearchResponse: ...
    @overload
    def tags(self, **params: Unpack[ItchioTagsStreamParams]) -> BinaryIO: ...
    @overload
    def tags(self, **params: Unpack[ItchioTagsTextResponseParams]) -> str: ...
    @overload
    def tags(self, **params: Unpack[ItchioTagsDefaultParams]) -> ItchioTagsResponse: ...

OperationId = Literal[
    'itchio-browse',
    'itchio-browse-options',
    'itchio-bundle',
    'itchio-catalog',
    'itchio-creator',
    'itchio-devlogs',
    'itchio-top-rated',
    'itchio-jams-browse',
    'itchio-jam-calendar',
    'itchio-jams-entries',
    'itchio-jams-options',
    'itchio-jams-overview',
    'itchio-jams-results',
    'itchio-jams-results-options',
    'itchio-jams-submission',
    'itchio-project',
    'itchio-project-data',
    'itchio-project-devlog',
    'itchio-sale',
    'itchio-sales',
    'itchio-search',
    'itchio-tags',
]

class CrawloraClient:
    itchio: ItchioGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-browse'],
        params: ItchioBrowseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-browse-options'],
        params: ItchioBrowseOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioBrowseOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-bundle'],
        params: ItchioBundleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioBundleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-catalog'],
        params: ItchioCatalogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-creator'],
        params: ItchioCreatorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioCreatorResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-devlogs'],
        params: ItchioDevlogsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioDevlogsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-top-rated'],
        params: ItchioTopRatedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioTopRatedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-jams-browse'],
        params: ItchioJamsBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-jam-calendar'],
        params: ItchioJamCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-jams-entries'],
        params: ItchioJamsEntriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsEntriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-jams-options'],
        params: ItchioJamsOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-jams-overview'],
        params: ItchioJamsOverviewParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsOverviewResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-jams-results'],
        params: ItchioJamsResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-jams-results-options'],
        params: ItchioJamsResultsOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsResultsOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-jams-submission'],
        params: ItchioJamsSubmissionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsSubmissionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-project'],
        params: ItchioProjectParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioProjectResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-project-data'],
        params: ItchioProjectDataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioProjectDataResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-project-devlog'],
        params: ItchioProjectDevlogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioProjectDevlogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-sale'],
        params: ItchioSaleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioSaleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-sales'],
        params: ItchioSalesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioSalesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-search'],
        params: ItchioSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['itchio-tags'],
        params: ItchioTagsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioTagsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-browse'],
        params: ItchioBrowseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-browse-options'],
        params: ItchioBrowseOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioBrowseOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-bundle'],
        params: ItchioBundleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioBundleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-catalog'],
        params: ItchioCatalogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-creator'],
        params: ItchioCreatorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioCreatorResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-devlogs'],
        params: ItchioDevlogsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioDevlogsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-top-rated'],
        params: ItchioTopRatedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioTopRatedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-jams-browse'],
        params: ItchioJamsBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-jam-calendar'],
        params: ItchioJamCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-jams-entries'],
        params: ItchioJamsEntriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsEntriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-jams-options'],
        params: ItchioJamsOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-jams-overview'],
        params: ItchioJamsOverviewParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsOverviewResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-jams-results'],
        params: ItchioJamsResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-jams-results-options'],
        params: ItchioJamsResultsOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsResultsOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-jams-submission'],
        params: ItchioJamsSubmissionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioJamsSubmissionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-project'],
        params: ItchioProjectParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioProjectResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-project-data'],
        params: ItchioProjectDataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioProjectDataResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-project-devlog'],
        params: ItchioProjectDevlogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioProjectDevlogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-sale'],
        params: ItchioSaleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioSaleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-sales'],
        params: ItchioSalesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioSalesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-search'],
        params: ItchioSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['itchio-tags'],
        params: ItchioTagsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ItchioTagsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ItchioClient(CrawloraClient):
    def __enter__(self) -> ItchioClient: ...
    @overload
    def browse(self, **params: Unpack[ItchioBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[ItchioBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[ItchioBrowseDefaultParams]) -> ItchioBrowseResponse: ...
    @overload
    def browse_options(self, **params: Unpack[ItchioBrowseOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def browse_options(self, **params: Unpack[ItchioBrowseOptionsTextResponseParams]) -> str: ...
    @overload
    def browse_options(self, **params: Unpack[ItchioBrowseOptionsDefaultParams]) -> ItchioBrowseOptionsResponse: ...
    @overload
    def bundle(self, **params: Unpack[ItchioBundleStreamParams]) -> BinaryIO: ...
    @overload
    def bundle(self, **params: Unpack[ItchioBundleTextResponseParams]) -> str: ...
    @overload
    def bundle(self, **params: Unpack[ItchioBundleDefaultParams]) -> ItchioBundleResponse: ...
    @overload
    def catalog(self, **params: Unpack[ItchioCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def catalog(self, **params: Unpack[ItchioCatalogTextResponseParams]) -> str: ...
    @overload
    def catalog(self, **params: Unpack[ItchioCatalogDefaultParams]) -> ItchioCatalogResponse: ...
    @overload
    def creator(self, **params: Unpack[ItchioCreatorStreamParams]) -> BinaryIO: ...
    @overload
    def creator(self, **params: Unpack[ItchioCreatorTextResponseParams]) -> str: ...
    @overload
    def creator(self, **params: Unpack[ItchioCreatorDefaultParams]) -> ItchioCreatorResponse: ...
    @overload
    def devlogs(self, **params: Unpack[ItchioDevlogsStreamParams]) -> BinaryIO: ...
    @overload
    def devlogs(self, **params: Unpack[ItchioDevlogsTextResponseParams]) -> str: ...
    @overload
    def devlogs(self, **params: Unpack[ItchioDevlogsDefaultParams]) -> ItchioDevlogsResponse: ...
    @overload
    def top_rated(self, **params: Unpack[ItchioTopRatedStreamParams]) -> BinaryIO: ...
    @overload
    def top_rated(self, **params: Unpack[ItchioTopRatedTextResponseParams]) -> str: ...
    @overload
    def top_rated(self, **params: Unpack[ItchioTopRatedDefaultParams]) -> ItchioTopRatedResponse: ...
    @overload
    def jams_browse(self, **params: Unpack[ItchioJamsBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def jams_browse(self, **params: Unpack[ItchioJamsBrowseTextResponseParams]) -> str: ...
    @overload
    def jams_browse(self, **params: Unpack[ItchioJamsBrowseDefaultParams]) -> ItchioJamsBrowseResponse: ...
    @overload
    def jam_calendar(self, **params: Unpack[ItchioJamCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def jam_calendar(self, **params: Unpack[ItchioJamCalendarTextResponseParams]) -> str: ...
    @overload
    def jam_calendar(self, **params: Unpack[ItchioJamCalendarDefaultParams]) -> ItchioJamCalendarResponse: ...
    @overload
    def jams_entries(self, **params: Unpack[ItchioJamsEntriesStreamParams]) -> BinaryIO: ...
    @overload
    def jams_entries(self, **params: Unpack[ItchioJamsEntriesTextResponseParams]) -> str: ...
    @overload
    def jams_entries(self, **params: Unpack[ItchioJamsEntriesDefaultParams]) -> ItchioJamsEntriesResponse: ...
    @overload
    def jams_options(self, **params: Unpack[ItchioJamsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def jams_options(self, **params: Unpack[ItchioJamsOptionsTextResponseParams]) -> str: ...
    @overload
    def jams_options(self, **params: Unpack[ItchioJamsOptionsDefaultParams]) -> ItchioJamsOptionsResponse: ...
    @overload
    def jams_overview(self, **params: Unpack[ItchioJamsOverviewStreamParams]) -> BinaryIO: ...
    @overload
    def jams_overview(self, **params: Unpack[ItchioJamsOverviewTextResponseParams]) -> str: ...
    @overload
    def jams_overview(self, **params: Unpack[ItchioJamsOverviewDefaultParams]) -> ItchioJamsOverviewResponse: ...
    @overload
    def jams_results(self, **params: Unpack[ItchioJamsResultsStreamParams]) -> BinaryIO: ...
    @overload
    def jams_results(self, **params: Unpack[ItchioJamsResultsTextResponseParams]) -> str: ...
    @overload
    def jams_results(self, **params: Unpack[ItchioJamsResultsDefaultParams]) -> ItchioJamsResultsResponse: ...
    @overload
    def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsTextResponseParams]) -> str: ...
    @overload
    def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsDefaultParams]) -> ItchioJamsResultsOptionsResponse: ...
    @overload
    def jams_submission(self, **params: Unpack[ItchioJamsSubmissionStreamParams]) -> BinaryIO: ...
    @overload
    def jams_submission(self, **params: Unpack[ItchioJamsSubmissionTextResponseParams]) -> str: ...
    @overload
    def jams_submission(self, **params: Unpack[ItchioJamsSubmissionDefaultParams]) -> ItchioJamsSubmissionResponse: ...
    @overload
    def project(self, **params: Unpack[ItchioProjectStreamParams]) -> BinaryIO: ...
    @overload
    def project(self, **params: Unpack[ItchioProjectTextResponseParams]) -> str: ...
    @overload
    def project(self, **params: Unpack[ItchioProjectDefaultParams]) -> ItchioProjectResponse: ...
    @overload
    def project_data(self, **params: Unpack[ItchioProjectDataStreamParams]) -> BinaryIO: ...
    @overload
    def project_data(self, **params: Unpack[ItchioProjectDataTextResponseParams]) -> str: ...
    @overload
    def project_data(self, **params: Unpack[ItchioProjectDataDefaultParams]) -> ItchioProjectDataResponse: ...
    @overload
    def project_devlog(self, **params: Unpack[ItchioProjectDevlogStreamParams]) -> BinaryIO: ...
    @overload
    def project_devlog(self, **params: Unpack[ItchioProjectDevlogTextResponseParams]) -> str: ...
    @overload
    def project_devlog(self, **params: Unpack[ItchioProjectDevlogDefaultParams]) -> ItchioProjectDevlogResponse: ...
    @overload
    def sale(self, **params: Unpack[ItchioSaleStreamParams]) -> BinaryIO: ...
    @overload
    def sale(self, **params: Unpack[ItchioSaleTextResponseParams]) -> str: ...
    @overload
    def sale(self, **params: Unpack[ItchioSaleDefaultParams]) -> ItchioSaleResponse: ...
    @overload
    def sales(self, **params: Unpack[ItchioSalesStreamParams]) -> BinaryIO: ...
    @overload
    def sales(self, **params: Unpack[ItchioSalesTextResponseParams]) -> str: ...
    @overload
    def sales(self, **params: Unpack[ItchioSalesDefaultParams]) -> ItchioSalesResponse: ...
    @overload
    def search(self, **params: Unpack[ItchioSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ItchioSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ItchioSearchDefaultParams]) -> ItchioSearchResponse: ...
    @overload
    def tags(self, **params: Unpack[ItchioTagsStreamParams]) -> BinaryIO: ...
    @overload
    def tags(self, **params: Unpack[ItchioTagsTextResponseParams]) -> str: ...
    @overload
    def tags(self, **params: Unpack[ItchioTagsDefaultParams]) -> ItchioTagsResponse: ...

class AsyncItchioClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncItchioClient: ...
    itchio: _AsyncItchioGroup
    @overload
    async def browse(self, **params: Unpack[ItchioBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[ItchioBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[ItchioBrowseDefaultParams]) -> ItchioBrowseResponse: ...
    @overload
    async def browse_options(self, **params: Unpack[ItchioBrowseOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def browse_options(self, **params: Unpack[ItchioBrowseOptionsTextResponseParams]) -> str: ...
    @overload
    async def browse_options(self, **params: Unpack[ItchioBrowseOptionsDefaultParams]) -> ItchioBrowseOptionsResponse: ...
    @overload
    async def bundle(self, **params: Unpack[ItchioBundleStreamParams]) -> BinaryIO: ...
    @overload
    async def bundle(self, **params: Unpack[ItchioBundleTextResponseParams]) -> str: ...
    @overload
    async def bundle(self, **params: Unpack[ItchioBundleDefaultParams]) -> ItchioBundleResponse: ...
    @overload
    async def catalog(self, **params: Unpack[ItchioCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog(self, **params: Unpack[ItchioCatalogTextResponseParams]) -> str: ...
    @overload
    async def catalog(self, **params: Unpack[ItchioCatalogDefaultParams]) -> ItchioCatalogResponse: ...
    @overload
    async def creator(self, **params: Unpack[ItchioCreatorStreamParams]) -> BinaryIO: ...
    @overload
    async def creator(self, **params: Unpack[ItchioCreatorTextResponseParams]) -> str: ...
    @overload
    async def creator(self, **params: Unpack[ItchioCreatorDefaultParams]) -> ItchioCreatorResponse: ...
    @overload
    async def devlogs(self, **params: Unpack[ItchioDevlogsStreamParams]) -> BinaryIO: ...
    @overload
    async def devlogs(self, **params: Unpack[ItchioDevlogsTextResponseParams]) -> str: ...
    @overload
    async def devlogs(self, **params: Unpack[ItchioDevlogsDefaultParams]) -> ItchioDevlogsResponse: ...
    @overload
    async def top_rated(self, **params: Unpack[ItchioTopRatedStreamParams]) -> BinaryIO: ...
    @overload
    async def top_rated(self, **params: Unpack[ItchioTopRatedTextResponseParams]) -> str: ...
    @overload
    async def top_rated(self, **params: Unpack[ItchioTopRatedDefaultParams]) -> ItchioTopRatedResponse: ...
    @overload
    async def jams_browse(self, **params: Unpack[ItchioJamsBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_browse(self, **params: Unpack[ItchioJamsBrowseTextResponseParams]) -> str: ...
    @overload
    async def jams_browse(self, **params: Unpack[ItchioJamsBrowseDefaultParams]) -> ItchioJamsBrowseResponse: ...
    @overload
    async def jam_calendar(self, **params: Unpack[ItchioJamCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def jam_calendar(self, **params: Unpack[ItchioJamCalendarTextResponseParams]) -> str: ...
    @overload
    async def jam_calendar(self, **params: Unpack[ItchioJamCalendarDefaultParams]) -> ItchioJamCalendarResponse: ...
    @overload
    async def jams_entries(self, **params: Unpack[ItchioJamsEntriesStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_entries(self, **params: Unpack[ItchioJamsEntriesTextResponseParams]) -> str: ...
    @overload
    async def jams_entries(self, **params: Unpack[ItchioJamsEntriesDefaultParams]) -> ItchioJamsEntriesResponse: ...
    @overload
    async def jams_options(self, **params: Unpack[ItchioJamsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_options(self, **params: Unpack[ItchioJamsOptionsTextResponseParams]) -> str: ...
    @overload
    async def jams_options(self, **params: Unpack[ItchioJamsOptionsDefaultParams]) -> ItchioJamsOptionsResponse: ...
    @overload
    async def jams_overview(self, **params: Unpack[ItchioJamsOverviewStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_overview(self, **params: Unpack[ItchioJamsOverviewTextResponseParams]) -> str: ...
    @overload
    async def jams_overview(self, **params: Unpack[ItchioJamsOverviewDefaultParams]) -> ItchioJamsOverviewResponse: ...
    @overload
    async def jams_results(self, **params: Unpack[ItchioJamsResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_results(self, **params: Unpack[ItchioJamsResultsTextResponseParams]) -> str: ...
    @overload
    async def jams_results(self, **params: Unpack[ItchioJamsResultsDefaultParams]) -> ItchioJamsResultsResponse: ...
    @overload
    async def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsTextResponseParams]) -> str: ...
    @overload
    async def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsDefaultParams]) -> ItchioJamsResultsOptionsResponse: ...
    @overload
    async def jams_submission(self, **params: Unpack[ItchioJamsSubmissionStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_submission(self, **params: Unpack[ItchioJamsSubmissionTextResponseParams]) -> str: ...
    @overload
    async def jams_submission(self, **params: Unpack[ItchioJamsSubmissionDefaultParams]) -> ItchioJamsSubmissionResponse: ...
    @overload
    async def project(self, **params: Unpack[ItchioProjectStreamParams]) -> BinaryIO: ...
    @overload
    async def project(self, **params: Unpack[ItchioProjectTextResponseParams]) -> str: ...
    @overload
    async def project(self, **params: Unpack[ItchioProjectDefaultParams]) -> ItchioProjectResponse: ...
    @overload
    async def project_data(self, **params: Unpack[ItchioProjectDataStreamParams]) -> BinaryIO: ...
    @overload
    async def project_data(self, **params: Unpack[ItchioProjectDataTextResponseParams]) -> str: ...
    @overload
    async def project_data(self, **params: Unpack[ItchioProjectDataDefaultParams]) -> ItchioProjectDataResponse: ...
    @overload
    async def project_devlog(self, **params: Unpack[ItchioProjectDevlogStreamParams]) -> BinaryIO: ...
    @overload
    async def project_devlog(self, **params: Unpack[ItchioProjectDevlogTextResponseParams]) -> str: ...
    @overload
    async def project_devlog(self, **params: Unpack[ItchioProjectDevlogDefaultParams]) -> ItchioProjectDevlogResponse: ...
    @overload
    async def sale(self, **params: Unpack[ItchioSaleStreamParams]) -> BinaryIO: ...
    @overload
    async def sale(self, **params: Unpack[ItchioSaleTextResponseParams]) -> str: ...
    @overload
    async def sale(self, **params: Unpack[ItchioSaleDefaultParams]) -> ItchioSaleResponse: ...
    @overload
    async def sales(self, **params: Unpack[ItchioSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def sales(self, **params: Unpack[ItchioSalesTextResponseParams]) -> str: ...
    @overload
    async def sales(self, **params: Unpack[ItchioSalesDefaultParams]) -> ItchioSalesResponse: ...
    @overload
    async def search(self, **params: Unpack[ItchioSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ItchioSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ItchioSearchDefaultParams]) -> ItchioSearchResponse: ...
    @overload
    async def tags(self, **params: Unpack[ItchioTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def tags(self, **params: Unpack[ItchioTagsTextResponseParams]) -> str: ...
    @overload
    async def tags(self, **params: Unpack[ItchioTagsDefaultParams]) -> ItchioTagsResponse: ...

class _AsyncItchioGroup:
    @overload
    async def browse(self, **params: Unpack[ItchioBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[ItchioBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[ItchioBrowseDefaultParams]) -> ItchioBrowseResponse: ...
    @overload
    async def browse_options(self, **params: Unpack[ItchioBrowseOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def browse_options(self, **params: Unpack[ItchioBrowseOptionsTextResponseParams]) -> str: ...
    @overload
    async def browse_options(self, **params: Unpack[ItchioBrowseOptionsDefaultParams]) -> ItchioBrowseOptionsResponse: ...
    @overload
    async def bundle(self, **params: Unpack[ItchioBundleStreamParams]) -> BinaryIO: ...
    @overload
    async def bundle(self, **params: Unpack[ItchioBundleTextResponseParams]) -> str: ...
    @overload
    async def bundle(self, **params: Unpack[ItchioBundleDefaultParams]) -> ItchioBundleResponse: ...
    @overload
    async def catalog(self, **params: Unpack[ItchioCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog(self, **params: Unpack[ItchioCatalogTextResponseParams]) -> str: ...
    @overload
    async def catalog(self, **params: Unpack[ItchioCatalogDefaultParams]) -> ItchioCatalogResponse: ...
    @overload
    async def creator(self, **params: Unpack[ItchioCreatorStreamParams]) -> BinaryIO: ...
    @overload
    async def creator(self, **params: Unpack[ItchioCreatorTextResponseParams]) -> str: ...
    @overload
    async def creator(self, **params: Unpack[ItchioCreatorDefaultParams]) -> ItchioCreatorResponse: ...
    @overload
    async def devlogs(self, **params: Unpack[ItchioDevlogsStreamParams]) -> BinaryIO: ...
    @overload
    async def devlogs(self, **params: Unpack[ItchioDevlogsTextResponseParams]) -> str: ...
    @overload
    async def devlogs(self, **params: Unpack[ItchioDevlogsDefaultParams]) -> ItchioDevlogsResponse: ...
    @overload
    async def top_rated(self, **params: Unpack[ItchioTopRatedStreamParams]) -> BinaryIO: ...
    @overload
    async def top_rated(self, **params: Unpack[ItchioTopRatedTextResponseParams]) -> str: ...
    @overload
    async def top_rated(self, **params: Unpack[ItchioTopRatedDefaultParams]) -> ItchioTopRatedResponse: ...
    @overload
    async def jams_browse(self, **params: Unpack[ItchioJamsBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_browse(self, **params: Unpack[ItchioJamsBrowseTextResponseParams]) -> str: ...
    @overload
    async def jams_browse(self, **params: Unpack[ItchioJamsBrowseDefaultParams]) -> ItchioJamsBrowseResponse: ...
    @overload
    async def jam_calendar(self, **params: Unpack[ItchioJamCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def jam_calendar(self, **params: Unpack[ItchioJamCalendarTextResponseParams]) -> str: ...
    @overload
    async def jam_calendar(self, **params: Unpack[ItchioJamCalendarDefaultParams]) -> ItchioJamCalendarResponse: ...
    @overload
    async def jams_entries(self, **params: Unpack[ItchioJamsEntriesStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_entries(self, **params: Unpack[ItchioJamsEntriesTextResponseParams]) -> str: ...
    @overload
    async def jams_entries(self, **params: Unpack[ItchioJamsEntriesDefaultParams]) -> ItchioJamsEntriesResponse: ...
    @overload
    async def jams_options(self, **params: Unpack[ItchioJamsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_options(self, **params: Unpack[ItchioJamsOptionsTextResponseParams]) -> str: ...
    @overload
    async def jams_options(self, **params: Unpack[ItchioJamsOptionsDefaultParams]) -> ItchioJamsOptionsResponse: ...
    @overload
    async def jams_overview(self, **params: Unpack[ItchioJamsOverviewStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_overview(self, **params: Unpack[ItchioJamsOverviewTextResponseParams]) -> str: ...
    @overload
    async def jams_overview(self, **params: Unpack[ItchioJamsOverviewDefaultParams]) -> ItchioJamsOverviewResponse: ...
    @overload
    async def jams_results(self, **params: Unpack[ItchioJamsResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_results(self, **params: Unpack[ItchioJamsResultsTextResponseParams]) -> str: ...
    @overload
    async def jams_results(self, **params: Unpack[ItchioJamsResultsDefaultParams]) -> ItchioJamsResultsResponse: ...
    @overload
    async def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsTextResponseParams]) -> str: ...
    @overload
    async def jams_results_options(self, **params: Unpack[ItchioJamsResultsOptionsDefaultParams]) -> ItchioJamsResultsOptionsResponse: ...
    @overload
    async def jams_submission(self, **params: Unpack[ItchioJamsSubmissionStreamParams]) -> BinaryIO: ...
    @overload
    async def jams_submission(self, **params: Unpack[ItchioJamsSubmissionTextResponseParams]) -> str: ...
    @overload
    async def jams_submission(self, **params: Unpack[ItchioJamsSubmissionDefaultParams]) -> ItchioJamsSubmissionResponse: ...
    @overload
    async def project(self, **params: Unpack[ItchioProjectStreamParams]) -> BinaryIO: ...
    @overload
    async def project(self, **params: Unpack[ItchioProjectTextResponseParams]) -> str: ...
    @overload
    async def project(self, **params: Unpack[ItchioProjectDefaultParams]) -> ItchioProjectResponse: ...
    @overload
    async def project_data(self, **params: Unpack[ItchioProjectDataStreamParams]) -> BinaryIO: ...
    @overload
    async def project_data(self, **params: Unpack[ItchioProjectDataTextResponseParams]) -> str: ...
    @overload
    async def project_data(self, **params: Unpack[ItchioProjectDataDefaultParams]) -> ItchioProjectDataResponse: ...
    @overload
    async def project_devlog(self, **params: Unpack[ItchioProjectDevlogStreamParams]) -> BinaryIO: ...
    @overload
    async def project_devlog(self, **params: Unpack[ItchioProjectDevlogTextResponseParams]) -> str: ...
    @overload
    async def project_devlog(self, **params: Unpack[ItchioProjectDevlogDefaultParams]) -> ItchioProjectDevlogResponse: ...
    @overload
    async def sale(self, **params: Unpack[ItchioSaleStreamParams]) -> BinaryIO: ...
    @overload
    async def sale(self, **params: Unpack[ItchioSaleTextResponseParams]) -> str: ...
    @overload
    async def sale(self, **params: Unpack[ItchioSaleDefaultParams]) -> ItchioSaleResponse: ...
    @overload
    async def sales(self, **params: Unpack[ItchioSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def sales(self, **params: Unpack[ItchioSalesTextResponseParams]) -> str: ...
    @overload
    async def sales(self, **params: Unpack[ItchioSalesDefaultParams]) -> ItchioSalesResponse: ...
    @overload
    async def search(self, **params: Unpack[ItchioSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ItchioSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ItchioSearchDefaultParams]) -> ItchioSearchResponse: ...
    @overload
    async def tags(self, **params: Unpack[ItchioTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def tags(self, **params: Unpack[ItchioTagsTextResponseParams]) -> str: ...
    @overload
    async def tags(self, **params: Unpack[ItchioTagsDefaultParams]) -> ItchioTagsResponse: ...

ItchioBrowseDefaultParams = TypedDict('ItchioBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

ItchioBrowseTextResponseParams = TypedDict('ItchioBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

ItchioBrowseStreamParams = TypedDict('ItchioBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

ItchioBrowseOptionsDefaultParams = TypedDict('ItchioBrowseOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

ItchioBrowseOptionsTextResponseParams = TypedDict('ItchioBrowseOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

ItchioBrowseOptionsStreamParams = TypedDict('ItchioBrowseOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

ItchioBundleDefaultParams = TypedDict('ItchioBundleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

ItchioBundleTextResponseParams = TypedDict('ItchioBundleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

ItchioBundleStreamParams = TypedDict('ItchioBundleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

ItchioCatalogDefaultParams = TypedDict('ItchioCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'classification': Required[Literal['games', 'tools', 'game-assets', 'comics', 'books', 'physical-games', 'soundtracks', 'game-mods', 'misc']],
}, total=False)

ItchioCatalogTextResponseParams = TypedDict('ItchioCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'classification': Required[Literal['games', 'tools', 'game-assets', 'comics', 'books', 'physical-games', 'soundtracks', 'game-mods', 'misc']],
}, total=False)

ItchioCatalogStreamParams = TypedDict('ItchioCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'classification': Required[Literal['games', 'tools', 'game-assets', 'comics', 'books', 'physical-games', 'soundtracks', 'game-mods', 'misc']],
}, total=False)

ItchioCreatorDefaultParams = TypedDict('ItchioCreatorDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

ItchioCreatorTextResponseParams = TypedDict('ItchioCreatorTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

ItchioCreatorStreamParams = TypedDict('ItchioCreatorStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

ItchioDevlogsDefaultParams = TypedDict('ItchioDevlogsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort': NotRequired[Literal['new-and-popular', 'most-recent', 'most-popular']],
    'project_type': NotRequired[Literal['games', 'game-assets', 'physical-games', 'tools', 'comics', 'books']],
    'post_type': NotRequired[Literal['major-update', 'postmortems', 'game-design', 'tech-discussion', 'tutorials', 'post_type-announcement', 'culture', 'marketing']],
    'page': NotRequired[int],
}, total=False)

ItchioDevlogsTextResponseParams = TypedDict('ItchioDevlogsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort': NotRequired[Literal['new-and-popular', 'most-recent', 'most-popular']],
    'project_type': NotRequired[Literal['games', 'game-assets', 'physical-games', 'tools', 'comics', 'books']],
    'post_type': NotRequired[Literal['major-update', 'postmortems', 'game-design', 'tech-discussion', 'tutorials', 'post_type-announcement', 'culture', 'marketing']],
    'page': NotRequired[int],
}, total=False)

ItchioDevlogsStreamParams = TypedDict('ItchioDevlogsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort': NotRequired[Literal['new-and-popular', 'most-recent', 'most-popular']],
    'project_type': NotRequired[Literal['games', 'game-assets', 'physical-games', 'tools', 'comics', 'books']],
    'post_type': NotRequired[Literal['major-update', 'postmortems', 'game-design', 'tech-discussion', 'tutorials', 'post_type-announcement', 'culture', 'marketing']],
    'page': NotRequired[int],
}, total=False)

ItchioTopRatedDefaultParams = TypedDict('ItchioTopRatedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
}, total=False)

ItchioTopRatedTextResponseParams = TypedDict('ItchioTopRatedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
}, total=False)

ItchioTopRatedStreamParams = TypedDict('ItchioTopRatedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
}, total=False)

ItchioJamsBrowseDefaultParams = TypedDict('ItchioJamsBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

ItchioJamsBrowseTextResponseParams = TypedDict('ItchioJamsBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

ItchioJamsBrowseStreamParams = TypedDict('ItchioJamsBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

ItchioJamCalendarDefaultParams = TypedDict('ItchioJamCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

ItchioJamCalendarTextResponseParams = TypedDict('ItchioJamCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

ItchioJamCalendarStreamParams = TypedDict('ItchioJamCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

ItchioJamsEntriesDefaultParams = TypedDict('ItchioJamsEntriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

ItchioJamsEntriesTextResponseParams = TypedDict('ItchioJamsEntriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

ItchioJamsEntriesStreamParams = TypedDict('ItchioJamsEntriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

ItchioJamsOptionsDefaultParams = TypedDict('ItchioJamsOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
}, total=False)

ItchioJamsOptionsTextResponseParams = TypedDict('ItchioJamsOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
}, total=False)

ItchioJamsOptionsStreamParams = TypedDict('ItchioJamsOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
}, total=False)

ItchioJamsOverviewDefaultParams = TypedDict('ItchioJamsOverviewDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

ItchioJamsOverviewTextResponseParams = TypedDict('ItchioJamsOverviewTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

ItchioJamsOverviewStreamParams = TypedDict('ItchioJamsOverviewStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

ItchioJamsResultsDefaultParams = TypedDict('ItchioJamsResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

ItchioJamsResultsTextResponseParams = TypedDict('ItchioJamsResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

ItchioJamsResultsStreamParams = TypedDict('ItchioJamsResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

ItchioJamsResultsOptionsDefaultParams = TypedDict('ItchioJamsResultsOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

ItchioJamsResultsOptionsTextResponseParams = TypedDict('ItchioJamsResultsOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

ItchioJamsResultsOptionsStreamParams = TypedDict('ItchioJamsResultsOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

ItchioJamsSubmissionDefaultParams = TypedDict('ItchioJamsSubmissionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

ItchioJamsSubmissionTextResponseParams = TypedDict('ItchioJamsSubmissionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

ItchioJamsSubmissionStreamParams = TypedDict('ItchioJamsSubmissionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

ItchioProjectDefaultParams = TypedDict('ItchioProjectDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

ItchioProjectTextResponseParams = TypedDict('ItchioProjectTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

ItchioProjectStreamParams = TypedDict('ItchioProjectStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

ItchioProjectDataDefaultParams = TypedDict('ItchioProjectDataDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

ItchioProjectDataTextResponseParams = TypedDict('ItchioProjectDataTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

ItchioProjectDataStreamParams = TypedDict('ItchioProjectDataStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

ItchioProjectDevlogDefaultParams = TypedDict('ItchioProjectDevlogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

ItchioProjectDevlogTextResponseParams = TypedDict('ItchioProjectDevlogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

ItchioProjectDevlogStreamParams = TypedDict('ItchioProjectDevlogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

ItchioSaleDefaultParams = TypedDict('ItchioSaleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

ItchioSaleTextResponseParams = TypedDict('ItchioSaleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

ItchioSaleStreamParams = TypedDict('ItchioSaleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

ItchioSalesDefaultParams = TypedDict('ItchioSalesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['sales', 'bundles', 'co-op']],
    'goal': NotRequired[Literal['all', 'with-goal']],
}, total=False)

ItchioSalesTextResponseParams = TypedDict('ItchioSalesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['sales', 'bundles', 'co-op']],
    'goal': NotRequired[Literal['all', 'with-goal']],
}, total=False)

ItchioSalesStreamParams = TypedDict('ItchioSalesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['sales', 'bundles', 'co-op']],
    'goal': NotRequired[Literal['all', 'with-goal']],
}, total=False)

ItchioSearchDefaultParams = TypedDict('ItchioSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'type': NotRequired[Literal['projects', 'jams']],
    'facets': NotRequired[str],
    'jam_state': NotRequired[Literal['before', 'during_submit', 'during_voting', 'finished']],
}, total=False)

ItchioSearchTextResponseParams = TypedDict('ItchioSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'type': NotRequired[Literal['projects', 'jams']],
    'facets': NotRequired[str],
    'jam_state': NotRequired[Literal['before', 'during_submit', 'during_voting', 'finished']],
}, total=False)

ItchioSearchStreamParams = TypedDict('ItchioSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'type': NotRequired[Literal['projects', 'jams']],
    'facets': NotRequired[str],
    'jam_state': NotRequired[Literal['before', 'during_submit', 'during_voting', 'finished']],
}, total=False)

ItchioTagsDefaultParams = TypedDict('ItchioTagsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'classification': Required[Literal['games', 'tools', 'game-assets', 'comics', 'books', 'physical-games', 'soundtracks', 'game-mods', 'misc']],
}, total=False)

ItchioTagsTextResponseParams = TypedDict('ItchioTagsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'classification': Required[Literal['games', 'tools', 'game-assets', 'comics', 'books', 'physical-games', 'soundtracks', 'game-mods', 'misc']],
}, total=False)

ItchioTagsStreamParams = TypedDict('ItchioTagsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'classification': Required[Literal['games', 'tools', 'game-assets', 'comics', 'books', 'physical-games', 'soundtracks', 'game-mods', 'misc']],
}, total=False)
