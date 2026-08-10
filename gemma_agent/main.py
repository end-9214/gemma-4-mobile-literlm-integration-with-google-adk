from .config import model_config
from .agent import root_agent
from .tools import fetch_system_metrics, compute_addition, compute_multiplication


def main() -> None:
    print("=== Google ADK Agent Startup ===")
    print(f"Agent Name : {root_agent.name}")
    print(f"Description: {root_agent.description}")
    print(f"Model Repo : {model_config.huggingface_repo}")
    print(f"Model File : {model_config.model_filename}")
    print(f"Tools      : {[t.__name__ for t in root_agent.tools]}")
    
    print("\n--- Dry Run Tools Execution ---")
    print(f"Metrics    : {fetch_system_metrics()}")
    print(f"Addition   : 15 + 27 = {compute_addition(15, 27)}")
    print(f"Multiply   : 6 * 7 = {compute_multiplication(6, 7)}")


if __name__ == "__main__":
    main()
