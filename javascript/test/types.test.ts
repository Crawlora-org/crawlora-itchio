import { ItchioClient } from "../src/index.js";

const client = new ItchioClient({ apiKey: "test-key" });
void client.browse({"path": "sample"});
void client.request("itchio-browse", {"path": "sample"});
const streamResponse: Promise<Response> = client.request("itchio-browse", {"path": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("itchio-browse", {"path": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.browse({"path": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("itchio-browse", {"path": "sample", "page": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("itchio-browse", {"path": "sample"}, { responseType: "text" });
void rawText;


void client.devlogs();
void client.request("itchio-devlogs");
// @ts-expect-error The selected operation requires its documented params.
void client.browse();
