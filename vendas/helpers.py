from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

def send_channel_message(group_name:str,data_info:dict):
    channel_layer = get_channel_layer()

    async_to_sync(channel_layer.group_send)(
        group_name,
        {
            "type": "chat_message",
            **data_info
        }
    )

# send_channel_message('chat', {'username': "Tercio Brelaz", 'message': "Eai Beleza"})
