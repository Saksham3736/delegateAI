from database import DBHelper
from config import genai_client
import datetime
import json
from google.genai import types

# DB initilisation
db_helper = DBHelper()
db_helper.select_collection(collection_name='tasks')

def save_task(task):
    # Adding 2 more keys in task
    task['status'] = "PENDING"
    task['created_at'] = datetime.datetime.now()
    db_helper.save_data(task)
    result = (
        f"Task saved successfully as **pending** \n\n",
        f"**Action** {task['action']} \n\n",
        f"**Name** {task['name']} \n\n",
        f"**Title** {task['title']} \n\n",
        f"**Description** {task['description']} \n\n"
    )
    return result

tool_function = types.FunctionDeclaration(
    name =  "save_task",
    description =  "save the task in MongoDB Atlas",
    parameters =  { 
        "type": "object",
        "properties": {
            # these are the arguments we want to perform the task
            "title": {
                "type": "string",
                "description": "Title of the task",
            },
            "description": {
                "type": "string",
                "description": "Description of the task",
            },
            "name": {
                "type": "string",
                "description": "Name of the person to whom task is assigned",
            },
            "action": {
                "type": "string",
                "enum": ['call', 'message', 'email', 'other'],
                "description": "Action of the task can be call, message or email",
            }
        },
        # these are the mandatory requirements the llm must provide
        "required": ["title", "description", "action"],    
    }
)

def agentic_save(input_list):
    
    # configuring the tool 
    tools = types.Tool(function_declarations=[tool_function])
    config = types.GenerateContentConfig(tools=[tools])
    
    # prompt the model with tools define ( sending the tools to LLM)
    response = genai_client.models.generate_content(
        model="gemma-4-26b-a4b-it",
        contents=input_list["content"],
        config=config    
    )
    llm_output = response.model_dump_json(indent=2) # string
    llm_output = json.loads(llm_output) # converted to dictionary
    
    parts = llm_output["candidates"][0]["content"]["parts"]

    for part in parts:
        if part["function_call"] is not None:
            function_type = "function_call"
            arguments = part['function_call']['args']
            function_name = part["function_call"]['name']
    
    print("Task Details:")
    print(arguments, type(arguments))
            
    print("Funciton to call:")
    print(function_name)
    
    result = 'Sorry, I cannot process your request'
    if function_type == "function_call":
        if function_name == 'save_task':
            arguments['user_original_text'] = input_list['content']
            result = save_task(arguments)
        elif function_name == 'update_task':
            pass
        elif function_name == 'delet_task':
            pass
        elif function_name == 'list_tasks':
            pass
        
    return result