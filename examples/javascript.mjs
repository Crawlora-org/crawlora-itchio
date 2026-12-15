import { ItchioClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ItchioClient({ apiKey });

  const search = await client.search({ q: "Celeste" });
  console.log("search", search);
  const topRated = await client.topRated({ page: 1 });
  console.log("topRated", topRated);
