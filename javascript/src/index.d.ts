import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class ItchioClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  browse(params: OperationParamsMap["itchio-browse"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  browseOptions(params: OperationParamsMap["itchio-browse-options"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  bundle(params: OperationParamsMap["itchio-bundle"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  catalog(params: OperationParamsMap["itchio-catalog"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  creator(params: OperationParamsMap["itchio-creator"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  devlogs(params?: OperationParamsMap["itchio-devlogs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  topRated(params?: OperationParamsMap["itchio-top-rated"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jamsBrowse(params?: OperationParamsMap["itchio-jams-browse"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jamCalendar(params?: OperationParamsMap["itchio-jam-calendar"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jamsEntries(params: OperationParamsMap["itchio-jams-entries"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jamsOptions(params?: OperationParamsMap["itchio-jams-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jamsOverview(params: OperationParamsMap["itchio-jams-overview"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jamsResults(params: OperationParamsMap["itchio-jams-results"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jamsResultsOptions(params: OperationParamsMap["itchio-jams-results-options"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jamsSubmission(params: OperationParamsMap["itchio-jams-submission"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  project(params: OperationParamsMap["itchio-project"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  projectData(params: OperationParamsMap["itchio-project-data"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  projectDevlog(params: OperationParamsMap["itchio-project-devlog"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sale(params: OperationParamsMap["itchio-sale"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sales(params?: OperationParamsMap["itchio-sales"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["itchio-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tags(params: OperationParamsMap["itchio-tags"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  browse(params: OperationParamsMap["itchio-browse"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  browseOptions(params: OperationParamsMap["itchio-browse-options"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  bundle(params: OperationParamsMap["itchio-bundle"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  catalog(params: OperationParamsMap["itchio-catalog"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  creator(params: OperationParamsMap["itchio-creator"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  devlogs(params?: OperationParamsMap["itchio-devlogs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  topRated(params?: OperationParamsMap["itchio-top-rated"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jamsBrowse(params?: OperationParamsMap["itchio-jams-browse"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jamCalendar(params?: OperationParamsMap["itchio-jam-calendar"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jamsEntries(params: OperationParamsMap["itchio-jams-entries"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jamsOptions(params?: OperationParamsMap["itchio-jams-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jamsOverview(params: OperationParamsMap["itchio-jams-overview"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jamsResults(params: OperationParamsMap["itchio-jams-results"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jamsResultsOptions(params: OperationParamsMap["itchio-jams-results-options"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jamsSubmission(params: OperationParamsMap["itchio-jams-submission"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  project(params: OperationParamsMap["itchio-project"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  projectData(params: OperationParamsMap["itchio-project-data"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  projectDevlog(params: OperationParamsMap["itchio-project-devlog"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sale(params: OperationParamsMap["itchio-sale"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sales(params?: OperationParamsMap["itchio-sales"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["itchio-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tags(params: OperationParamsMap["itchio-tags"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  browse(...args: OperationRequestArgs<"itchio-browse">): Promise<OperationResponseMap["itchio-browse"]>;
  browseOptions(...args: OperationRequestArgs<"itchio-browse-options">): Promise<OperationResponseMap["itchio-browse-options"]>;
  bundle(...args: OperationRequestArgs<"itchio-bundle">): Promise<OperationResponseMap["itchio-bundle"]>;
  catalog(...args: OperationRequestArgs<"itchio-catalog">): Promise<OperationResponseMap["itchio-catalog"]>;
  creator(...args: OperationRequestArgs<"itchio-creator">): Promise<OperationResponseMap["itchio-creator"]>;
  devlogs(...args: OperationRequestArgs<"itchio-devlogs">): Promise<OperationResponseMap["itchio-devlogs"]>;
  topRated(...args: OperationRequestArgs<"itchio-top-rated">): Promise<OperationResponseMap["itchio-top-rated"]>;
  jamsBrowse(...args: OperationRequestArgs<"itchio-jams-browse">): Promise<OperationResponseMap["itchio-jams-browse"]>;
  jamCalendar(...args: OperationRequestArgs<"itchio-jam-calendar">): Promise<OperationResponseMap["itchio-jam-calendar"]>;
  jamsEntries(...args: OperationRequestArgs<"itchio-jams-entries">): Promise<OperationResponseMap["itchio-jams-entries"]>;
  jamsOptions(...args: OperationRequestArgs<"itchio-jams-options">): Promise<OperationResponseMap["itchio-jams-options"]>;
  jamsOverview(...args: OperationRequestArgs<"itchio-jams-overview">): Promise<OperationResponseMap["itchio-jams-overview"]>;
  jamsResults(...args: OperationRequestArgs<"itchio-jams-results">): Promise<OperationResponseMap["itchio-jams-results"]>;
  jamsResultsOptions(...args: OperationRequestArgs<"itchio-jams-results-options">): Promise<OperationResponseMap["itchio-jams-results-options"]>;
  jamsSubmission(...args: OperationRequestArgs<"itchio-jams-submission">): Promise<OperationResponseMap["itchio-jams-submission"]>;
  project(...args: OperationRequestArgs<"itchio-project">): Promise<OperationResponseMap["itchio-project"]>;
  projectData(...args: OperationRequestArgs<"itchio-project-data">): Promise<OperationResponseMap["itchio-project-data"]>;
  projectDevlog(...args: OperationRequestArgs<"itchio-project-devlog">): Promise<OperationResponseMap["itchio-project-devlog"]>;
  sale(...args: OperationRequestArgs<"itchio-sale">): Promise<OperationResponseMap["itchio-sale"]>;
  sales(...args: OperationRequestArgs<"itchio-sales">): Promise<OperationResponseMap["itchio-sales"]>;
  search(...args: OperationRequestArgs<"itchio-search">): Promise<OperationResponseMap["itchio-search"]>;
  tags(...args: OperationRequestArgs<"itchio-tags">): Promise<OperationResponseMap["itchio-tags"]>;
}
export { ItchioClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default ItchioClient;
