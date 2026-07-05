from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import (
    YoutubeChannelSearchTool,
    YoutubeVideoSearchTool,
    SeleniumScrapingTool,
    ScrapeWebsiteTool,
    ArxivPaperTool,
    FileReadTool,
    PDFSearchTool,
    TXTSearchTool,
    MDXSearchTool
)
import os
from crewai import LLM
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model=os.getenv("MODEL"),
    api_key=os.getenv("OPENAI_API_KEY"),
)


@CrewBase
class ResearchCrew():
    """ResearchCrew crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    agents_config="config/agents.yaml"
    tasks_config="config/tasks.yaml"

    
    yt_channel_search_tool=YoutubeChannelSearchTool()
    yt_video_search_tool=YoutubeVideoSearchTool()

    web_scraping_tool=ScrapeWebsiteTool()
    selenium_search_tool=SeleniumScrapingTool()

    arxiv_search_tool=ArxivPaperTool(download_pdfs= False,
                                    use_title_as_filename=False
                                    )

    file_search_tool=FileReadTool()

    pdf_search_tool=PDFSearchTool()
    text_search_tool=TXTSearchTool()
    markdown_search_tool=MDXSearchTool()

    @agent 
    def research_manager(self) -> Agent:
        return Agent(
            config=self.agents_config["research_manager"],
            llm=llm
        )

    @agent 
    def youtube_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["youtube_specialist"],
            tools=[self.yt_channel_search_tool,self.yt_video_search_tool],
            llm=llm
        )
    
    @agent 
    def web_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["web_specialist"],
            tools=[self.web_scraping_tool,self.selenium_search_tool],
            llm=llm
        )
    
    @agent 
    def arxiv_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["arxiv_specialist"],
            tools=[self.arxiv_search_tool],
            llm=llm
        )
    
    @agent 
    def document_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["document_specialist"],
            tools=[self.file_search_tool,
                   self.pdf_search_tool,
                   self.text_search_tool,
                   self.markdown_search_tool
                   ],
            llm=llm
        )
    
    @task 
    def research_compilation(self) -> Task:
        return Task(
            config=self.tasks_config["research_compilation"]
        )
    

    @crew 
    def crew(self) -> Crew:
        return Crew(
            agents=[self.youtube_specialist(),
                    self.web_specialist(),
                    self.document_specialist(),
                    self.arxiv_specialist()
                    ],
            tasks=[self.research_compilation()],
            process=Process.hierarchical,
            planning=True,
            manager_agent=self.research_manager(),
            verbose=True,
            memory=True,
            cache=True
        )
