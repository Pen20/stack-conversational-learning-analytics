import os
import time
from pathlib import Path
from datetime import timedelta

from dotenv import load_dotenv
from databricks.sdk import WorkspaceClient

load_dotenv(Path(__file__).resolve().parents[1] / ".env")


class GenieService:

    def __init__(self):
        self.client = WorkspaceClient()
        self.space_id = os.environ["DATABRICKS_GENIE_SPACE_ID"]

    def ask(self, question, conversation_id=None):

        start_time = time.perf_counter()

        if conversation_id is None:
            message = self.client.genie.start_conversation_and_wait(
                space_id=self.space_id,
                content=question,
                timeout=timedelta(minutes=5),
            )
        else:
            message = self.client.genie.create_message_and_wait(
                space_id=self.space_id,
                conversation_id=conversation_id,
                content=question,
                timeout=timedelta(minutes=5),
            )

        result = message.as_dict()

        result["response_time_seconds"] = round(
            time.perf_counter() - start_time, 2
        )

        return result

    def get_query_result(
        self,
        conversation_id,
        message_id,
        attachment_id,
    ):
        result = (
            self.client.genie
            .get_message_attachment_query_result(
                space_id=self.space_id,
                conversation_id=conversation_id,
                message_id=message_id,
                attachment_id=attachment_id,
            )
        )

        return result.as_dict()
