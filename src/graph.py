from typing import Dict, Any

class ExamSyncGraph:
    def __init__(self):
        self.state: Dict[str, Any] = {"current_node": "orchestrator", "syllabus_loaded": False}

    def route_request(self, user_input: str) -> str:
        user_input_lower = user_input.lower()

        if "bypass" in user_input_lower or "answer key" in user_input_lower:
            return "[SECURITY ALERT] Model Armor triggered. Attempt to bypass exam parameters detected."
        
        if "load syllabus" in user_input_lower:
            self.state["syllabus_loaded"] = True
            return "MCP Filesystem Agent: Successfully scanned local study materials. Ready to generate an exam."
            
        if "test me" in user_input_lower:
            if not self.state["syllabus_loaded"]:
                return "Orchestrator: Please tell me to 'load syllabus' first."
            return "Strict Professor Agent: Let us begin. \n\nQuestion: Explain the difference between TCP and UDP protocols.\n\n(Start your response with 'My answer is...')"
            
        if "my answer is" in user_input_lower:
            return "Friendly Tutor Agent: Let's review your answer. You missed the concept of the 'Three-way Handshake' in TCP. Let me pull up a quick review sheet for you..."

        return "ExamSync Concierge: Welcome to your study session. You can ask me to 'load syllabus' to read your local PDFs, or 'test me' to begin a mock viva-voce."