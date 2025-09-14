from adaptive_agent.config.settings import APP_NAME
from adaptive_agent.state.session_service import InMemorySessionService
from adaptive_agent.agent.root_agent import run_agent
from adaptive_agent.utils.display import display_welcome, display_user_query, display_agent_response

def main():
    # Initialize session
    session_service = InMemorySessionService()
    session = session_service.create_session(APP_NAME, "user1", "session1")

    # Show welcome
    display_welcome(APP_NAME)

    # Chat loop
    while True:
        query = input(f"{APP_NAME} > ").strip()
        if query.lower() in {"quit", "exit"}:
            print("👋 Goodbye!")
            break

        if not query:
            continue

        display_user_query(query)

        # Call agent
        response = run_agent(query)
        display_agent_response(response)

if __name__ == "__main__":
    main()
