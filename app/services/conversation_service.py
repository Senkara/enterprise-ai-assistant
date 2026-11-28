import uuid
conversations={}

def create_conversation():
    conversation_id=str(uuid.uuid4())
    conversations[conversation_id]=[]
    return conversation_id
def add_message(conversation_id,role,content):
    conversations[conversation_id].append({
        "role":role,
        "content":content
    })

def get_history(conversation_id):
    return conversations[conversation_id]
def conversation_exists(conversation_id):
    return conversation_id in conversations
def delete_conversation(conversation_id):
    del conversations[conversation_id]