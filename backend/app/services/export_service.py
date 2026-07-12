
class ExportService:
    @staticmethod
    def to_markdown(chat_history: list):
        md = "# Chat Export\n\n"
        for msg in chat_history:
            role = "User" if msg["role"] == "user" else "AI"
            md += f"### {role}\n{msg['content']}\n\n"
        return md

    @staticmethod
    def to_text(chat_history: list):
        txt = "Chat Export\n" + "="*20 + "\n\n"
        for msg in chat_history:
            role = "User" if msg["role"] == "user" else "AI"
            txt += f"{role}: {msg['content']}\n\n"
        return txt
