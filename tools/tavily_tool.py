from dotenv import load_dotenv
load_dotenv()
from tavily import TavilyClient
import os

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def tavily_search(query:str)->str:
    response = client.search(
        query=query,
        max_results=5
        
        )
    results = []
    for i, r in enumerate(response["results"],1):
        title = r.get("title","Unknown")
        url = r.get("url", "")
        content = r.get("content", "").strip()
        
        if len(content)>400:
            content = content[:400].rsplit(" ",1)[0] + "..."
        results.append(f"{i}. **{title}**\n {url}\n {content}")
        
    return "\n\n".join(results)


    

