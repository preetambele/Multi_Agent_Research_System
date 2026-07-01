from src.tools.tools import web_search,scrape_url
from src.pipelines.pipeline import run_research_pipeline

# output=web_search.invoke("Latest news on AI reserach")
# r = scrape_url.invoke({"url": "https://www.artificialintelligence-news.com"})
# print(r)



topic = "Latest news on AI reserach"
run_research_pipeline(topic)