from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from guide_generator_flow.llm import llm

@CrewBase
class WrittingCrew():
    """WrittingCrew crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    agents_config="config/agents.yaml"
    tasks_config="config/tasks.yaml"

    @agent
    def technical_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["technical_writer"],
            llm=llm
        )
    
    @agent 
    def content_editor(self) -> Agent:
        return Agent(
            config=self.agents_config["content_editor"],
            llm=llm
        )

    @task
    def technical_writing(self) -> Task:
        return Task(
            config=self.tasks_config["technical_writing"],
            markdown=True
        )
    
    @task 
    def content_editing(self) -> Task:
        return Task(
            config=self.tasks_config["content_editing"],
            output_file="output/final_learning_guide.md"
        )
    
    @crew 
    def crew(self) -> Crew:
        return Crew(
            agents=[self.technical_writer(),
                    self.content_editor(),
                    ],
            tasks=[self.technical_writing(),
                   self.content_editing()
                   ],
            process=Process.sequential,
            verbose=True,
            memory=True,
            cache=True
        )
    