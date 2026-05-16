from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import SerperDevTool

import os 
from dotenv import load_dotenv

load_dotenv(override=True)

@CrewBase
class FinancialResearcher():
    """FinancialResearcher crew"""

    agents_config='config/agents.yaml'
    tasks_config='config/tasks.yaml'

    @agent
    def researcher(self) -> Agent:
        return Agent(config=self.agents_config['researcher'],tools=[SerperDevTool()] ,verbose=True)


    @agent
    def analyst(self) -> Agent:
        return Agent(config=self.agents_config['analyst'], verbose=True)


    @task
    def research_task(self) -> Agent:
        return Task(config=self.tasks_config['research_task'])
    
    @task
    def analysis_task(self) -> Agent:
        return Task(config=self.tasks_config['analysis_task'])

    @crew
    def crew(self) -> Crew:
        return Crew(agents= self.agents, tasks=self.tasks, process= Process.sequential, verbose=True)
    