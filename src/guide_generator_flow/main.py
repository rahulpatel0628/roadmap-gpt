from enum import Enum
from typing import Optional
from pydantic import BaseModel
from crewai.flow.flow import Flow, start, listen
from guide_generator_flow.crews.research_crew.research_crew import ResearchCrew
from guide_generator_flow.crews.writting_crew.writting_crew import WrittingCrew
from dotenv import load_dotenv

load_dotenv()

class FlowStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class ResearchFlowState(BaseModel):
    
    topic: str = ""

    yt_link: str = ""
    web_link: str = ""
    arxiv_link: str = ""
    doc_paths: str = ""

    research_report: Optional[str] = None
    final_guide: Optional[str] = None

    
    status: FlowStatus = FlowStatus.PENDING
    current_step: str = "Waiting"

    
    error_message: Optional[str] = None

class GuideGenerationFlow(Flow[ResearchFlowState]):

    @start()
    def run_research(self):
        """Run the Research Crew."""

        self.state.status = FlowStatus.RUNNING
        self.state.current_step = "Research Crew"

        print("\n" + "=" * 80)
        print("Starting Research Crew")
        print("=" * 80)

        try:

            result = (
                ResearchCrew()
                .crew()
                .kickoff(
                    inputs={
                        "topic": self.state.topic,
                        "youtube_link": self.state.yt_link,
                        "webpage_links": self.state.web_link,
                        "research_paper_links": self.state.arxiv_link,
                        "document_paths": self.state.doc_paths,
                    }
                )
            )

            self.state.research_report = result.raw

            print("Research completed successfully.\n")

            return result.raw

        except Exception as e:

            self.state.status = FlowStatus.FAILED
            self.state.error_message = str(e)

            raise RuntimeError(f"Research Crew failed: {e}") from e

    @listen(run_research)
    def write_guide(self, research_report: str):
        """Run the Writing Crew."""

        self.state.current_step = "Writing Crew"

        print("\n" + "=" * 80)
        print("Starting Writing Crew")
        print("=" * 80)

        try:

            result = (
                WrittingCrew()
                .crew()
                .kickoff(
                    inputs={
                        "research_report": research_report
                    }
                )
            )

            self.state.final_guide = result.raw

            print("Writing completed successfully.\n")

            return result.raw

        except Exception as e:

            self.state.status = FlowStatus.FAILED
            self.state.error_message = str(e)

            raise RuntimeError(f"Writing Crew failed: {e}") from e

    @listen(write_guide)
    def finish(self, final_guide: str):
        """Finish Flow."""

        self.state.status = FlowStatus.COMPLETED
        self.state.current_step = "Completed"

        print("\n" + "=" * 80)
        print("RoadmapGPT Completed Successfully!")
        print("=" * 80)

        return final_guide

def kickoff():

    flow = GuideGenerationFlow()

    try:

        result = flow.kickoff(
            inputs={
                "topic": input("Enter Topic: "),
                "yt_link": "",
                "web_link": "",
                "arxiv_link": "",
                "doc_paths": "",
            }
        )

        print("\n" + "=" * 80)
        print("FINAL LEARNING GUIDE")
        print("=" * 80)

        print(result)

    except KeyboardInterrupt:

        print("\nExecution cancelled by user.")

    except Exception as e:

        print("\nFlow Execution Failed!")
        print(f"Reason : {e}")

        print("\nCurrent Flow State")
        print("-" * 50)
        print(f"Status        : {flow.state.status}")
        print(f"Current Step  : {flow.state.current_step}")
        print(f"Error Message : {flow.state.error_message}")

def plot():
    """Generate Flow Visualization."""
    GuideGenerationFlow().plot()

def run_crew():
    kickoff()

def run_with_trigger():
    kickoff()

if __name__ == "__main__":
    kickoff()