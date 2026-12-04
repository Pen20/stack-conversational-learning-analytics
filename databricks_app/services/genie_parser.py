def parse_genie_response(response):

    parsed = {
        "conversation_id": response.get("conversation_id"),
        "message_id": response.get("message_id") or response.get("id"),
        "status": response.get("status"),
        "response_time": response.get("response_time_seconds"),
        "answers": [],
        "queries": [],
        "suggested_questions": [],
    }

    for attachment in response.get("attachments", []):

        text = attachment.get("text")

        if text and text.get("content"):
            parsed["answers"].append(text["content"])

        query = attachment.get("query")

        if query:
            parsed["queries"].append({
                "attachment_id": attachment.get("attachment_id"),
                "sql": query.get("query", ""),
                "description": query.get("description", ""),
                "row_count": query.get(
                    "query_result_metadata", {}
                ).get("row_count"),
            })

        suggestions = attachment.get("suggested_questions")

        if suggestions:
            parsed["suggested_questions"].extend(
                suggestions.get("questions", [])
            )

    return parsed
