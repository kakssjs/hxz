init python:
    def new_game_state():
        store.ke_left = 12
        store.exposed_this_act = False
        store.exposed_reason = ""

    # 跨幕persistent的线索与标记，开局清空一次
    def reset_all_state():
        store.clues = set()
        store.clue_order = []
        store.flags = {}
        store.gave_flower_set = set()
        store.has_flower = False
        store.chuangta_click_count = {1: 0, 3: 0}
        store.busted_count = 0
        store.act1_elapsed = 0
        store.act2_elapsed = 0
        store.act3_elapsed = 0
        store.pinghou_visits = 0
        new_game_state()

init python:
    def spend_time(n):
        store.ke_left = max(0, store.ke_left - n)

    def elapsed():
        return 12 - store.ke_left

    def learn_clue(key, label):
        if key not in store.clues:
            store.clues.add(key)
            store.clue_order.append(label)
            renpy.show_screen("clue_popup", label_text=label, img=gallery_card_image(key))

    def has_clue(key):
        return key in store.clues

    def set_flag(key, value=True):
        store.flags[key] = value

    def flag(key):
        return store.flags.get(key, False)

    def mark_exposed(reason):
        store.exposed_this_act = True
        store.exposed_reason = reason
        store.busted_count += 1
