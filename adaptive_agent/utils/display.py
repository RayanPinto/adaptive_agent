class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'
    WHITE = '\033[97m'
    GRAY = '\033[90m'
    BG_BLUE = '\033[44m'
    BG_GREEN = '\033[42m'
    BG_RED = '\033[41m'


def display_welcome(app_name: str):
    print(f"\n{Colors.BOLD}{Colors.BG_BLUE}{Colors.WHITE} {app_name} {Colors.RESET}")
    print(f"{Colors.CYAN}{'=' * 60}{Colors.RESET}")
    print(f"{Colors.YELLOW}Welcome! Type your message below. Type 'exit' to quit.{Colors.RESET}")
    print(f"{Colors.CYAN}{'=' * 60}{Colors.RESET}\n")


def display_user_query(query: str):
    print(f"{Colors.GREEN}[User]:{Colors.RESET} {query}")


def display_agent_response(response: str):
    print(f"\n{Colors.BOLD}{Colors.BG_GREEN}{Colors.WHITE} Agent Response {Colors.RESET}")
    print(f"{Colors.CYAN}{'-' * 60}{Colors.RESET}")
    print(f"{Colors.WHITE}{response}{Colors.RESET}")
    print(f"{Colors.CYAN}{'-' * 60}{Colors.RESET}\n")
