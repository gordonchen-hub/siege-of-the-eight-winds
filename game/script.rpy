label start:
    window hide
    $ td_migrate_save()
    if not renpy.session.get("td_opening_sequence_shown", False):
        $ td_frontend_lock()
        $ renpy.session["td_opening_sequence_shown"] = True
        call td_play_opening_sequence
        call screen td_frontend_menu
        $ td_frontend_unlock()
    else:
        $ td_frontend_unlock()
    $ td_set_menu_music()
    call screen td_title_menu
    return

label td_play:
    window hide
    call screen tower_defence_game
    if td_game is not None and td_game.victory:
        $ td_victory_scene = TD_LEVELS.get(td_game.chapter, {}).get("aftermath")
        if td_victory_scene:
            jump expression td_victory_scene
    jump start


label td_begin_endless:
    window hide
    $ td_game = TDGame(15, endless=True)
    $ td_set_ambient(15)
    jump td_play
