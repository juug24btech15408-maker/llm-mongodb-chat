import os
os.environ["MONGODB_DB"] = "chatapp_test"
from backend.app import db

def test_conversation_crud():
    db.db.drop_collection("conversations")
    db.db.drop_collection("messages")
    conversation_id = db.create_conversation("Test chat")
    assert db.list_conversations()
    message_id = db.add_message(conversation_id, "user", "Hello", "ollama:test")
    assert message_id
    assert len(db.get_messages(conversation_id)) == 1
    assert db.delete_conversation(conversation_id) == 1
    assert db.get_messages(conversation_id) == []
