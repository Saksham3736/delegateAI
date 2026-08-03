from database import tasks_collection
from database import contacts_collection
import datetime


def execute_pending_calls():
    result = []
    # first we extracted tasks which are pending 
    # then extracted the contact  which is in task using the name (name is unique here)
    for task in tasks_collection.find( # query find() to fetch from db with condtition
        {'status':'pending'},
        {'action':'call'}
        ):
        contact = contacts_collection.find_one({'name':task['name'].lower()})
        
        if not contact:
            tasks_collection.update_one(
                {'_id': task['_id']},
                {'$set': {'status':'failed', 'error': 'contact not found'}}
            )
            result.append(f"Call Failed for {task['title']}. Contact not found {task['name']}")
        
        else:
            # response = elevenlabs_client.conversational_ai.twilio.outbound_call(
            #     agent_id=ELEVENLABS_AGENT_ID,
            #     agent_phone_number_id=ELEVENLABS_PHONE_NUMBER_ID,
            #     to_number=contact['phone'],
            #     conversation_initiation_client_data={
            #         'dynamic_variables':{
            #             'contact_name':task['name'],
            #             'task_summary':task['description'],
            #         }
            #     }
            # )
            
            print('Task is updating to calling without elevenlabs integration')

            tasks_collection.update_one(
                            {'_id': task['_id']},
                            {
                                '$set': {
                                    'status': 'calling',
                                    'called_at': datetime.datetime.now(),
                                    'conversation_id': response.conversation_id
                                }
                            }
                        )
            result.append(f"Call Placed for {task['title']} to {task['name']}")
            
            
    return result if result else ["No Pending Calls"]