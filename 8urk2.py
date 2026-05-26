import vk_api
from random import choice, randrange
from vk_api.longpoll import VkLongPoll, VkEventType
TOKEN = 'vk1.a.FN7XDxJMCBAA76VRSRjdHwp_4g5picvWuSEEyRrdkiBdOO1TJXmshb2F-zBarneDLwFECV8FAUWgdyDJqBXEbL-je-ni5kdXEVrI0eAzbiKIY9iIj-2PyItLLyUpccbGoKxzMeg18JjvSV1GIveR8g-wfB-dw_e5RRs65Q1udvFYu7_ZE-G1-rl0hFH80G8D7y29inkeaJftnWsbBuNgHA'
vk_session = vk_api.VkApi(token=TOKEN)
longpool = VkLongPoll(vk_session)
vk = vk_session.get_api()
# Варианты для игры
vars = ['камень', 'ножницы', 'бумага']
# Основной цикл игры
for event in longpool.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me and event.text:
        print(event)
        #if event.from_user:
            # answer = event.text
            # if answer == 'start':
            #     vk.messages.send(user_id = event.user_id, message = answer, random_id = random.randint(1, 1000000), attachment = ['photo185014513_324290064', 'photo185014513_344406321'])


