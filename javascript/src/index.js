import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ItchioClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-itchio-js/0.1.0" });
    this["browse"] = (...args) => this.request("itchio-browse", ...args);
    this["browseOptions"] = (...args) => this.request("itchio-browse-options", ...args);
    this["bundle"] = (...args) => this.request("itchio-bundle", ...args);
    this["catalog"] = (...args) => this.request("itchio-catalog", ...args);
    this["creator"] = (...args) => this.request("itchio-creator", ...args);
    this["devlogs"] = (...args) => this.request("itchio-devlogs", ...args);
    this["topRated"] = (...args) => this.request("itchio-top-rated", ...args);
    this["jamsBrowse"] = (...args) => this.request("itchio-jams-browse", ...args);
    this["jamCalendar"] = (...args) => this.request("itchio-jam-calendar", ...args);
    this["jamsEntries"] = (...args) => this.request("itchio-jams-entries", ...args);
    this["jamsOptions"] = (...args) => this.request("itchio-jams-options", ...args);
    this["jamsOverview"] = (...args) => this.request("itchio-jams-overview", ...args);
    this["jamsResults"] = (...args) => this.request("itchio-jams-results", ...args);
    this["jamsResultsOptions"] = (...args) => this.request("itchio-jams-results-options", ...args);
    this["jamsSubmission"] = (...args) => this.request("itchio-jams-submission", ...args);
    this["project"] = (...args) => this.request("itchio-project", ...args);
    this["projectData"] = (...args) => this.request("itchio-project-data", ...args);
    this["projectDevlog"] = (...args) => this.request("itchio-project-devlog", ...args);
    this["sale"] = (...args) => this.request("itchio-sale", ...args);
    this["sales"] = (...args) => this.request("itchio-sales", ...args);
    this["search"] = (...args) => this.request("itchio-search", ...args);
    this["tags"] = (...args) => this.request("itchio-tags", ...args);
  }
}

export { ItchioClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ItchioClient;
