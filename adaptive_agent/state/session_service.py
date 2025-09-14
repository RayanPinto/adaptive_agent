class InMemorySessionService:
    """Simple in-memory session storage"""

    def __init__(self):
        self.sessions = {}

    def create_session(self, app_name, user_id, session_id):
        session = {
            "app_name": app_name,
            "user_id": user_id,
            "session_id": session_id,
            "state": {}
        }
        self.sessions[session_id] = session
        return session

    def get_session(self, session_id):
        return self.sessions.get(session_id)
