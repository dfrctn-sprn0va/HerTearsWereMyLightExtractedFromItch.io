##############################################################################
screen memories():
    tag menu

    use game_menu(_("Memories")):

        style_group "memories"
        default memories = "time"

        # label _("Memories")
        hbox:
            style_prefix "help"
            if GamepadExists():
                add "gp_l" yalign .5
                null width 12
            textbutton _("Time's Memories") action SetScreenVariable("memories", "time") keysym "rollback"
            textbutton _("All Memories") action SetScreenVariable("memories", "all") keysym "toggle_skip"
            if GamepadExists():
                null width 12
                add "gp_r" yalign .5
            # spacing 10
            # use memorylist()

        vpgrid:
            # xysize (800,320)
            ysize 500
            cols 1
            yinitial 0
            xfill True

            scrollbars "vertical"
            mousewheel True
            if not GamepadExists():
                draggable True
            pagekeys True

            side_yfill True

            frame:
                background None
                # xsize 760
                has vbox
                xfill True
                spacing 0
                if memories=="time":
                    use memorylist()
                else:
                    use allmemorylist()

        if persistent.round3clear:
            vbox:
                spacing 10
                textbutton _("Partially erase memories...") action Start("partialreset")
                textbutton _("Completely erase all memories...") action Start("resetdata")

    # if not main_menu:
    #     textbutton _("Backlog") action ShowMenu("history") xalign .95 yalign .05

screen memorylist():

    if persistent.metspace:
        text _("Someone's here") color gui.selected_color
        text _("I met a girl in the void.")
    if persistent.loop1:
        text _("She's going to cry") color gui.selected_color
        text _("I wanted to stop her from crying.")
    if persistent.lostspace:
        text _("She's gone...") color gui.selected_color
        text _("When I opened my eyes, her light was gone.")
    if persistent.triedrewind:
        text _("Her demise") color gui.selected_color
        text _("Such a horrible thing happened to Space...! How can I change this?")
    if persistent.round1clear:
        text _("An ending") color gui.selected_color
        text _("Nil locked me in a loop after taking Space away....")
    if persistent.round2clear:
        text _("Another ending") color gui.selected_color
        text _("We fell asleep together... I lost her again.")
    if persistent.round3clear:
        text _("Again and again") color gui.selected_color
        text _("There was just nothing I could do for Space on my own.")

#page2
    if persistent.round3clear:
        if persistent.nilstory:
            text _("Nil's story") color gui.selected_color
            text _("I listened to what Nil had gone through.")
        if persistent.promise:
            text _("You promised") color gui.selected_color
            text _("I promised to find Nil first.")
        if persistent.firstkiss:
            text _("We kissed") color gui.selected_color
            text _("...and Space's light washed away all the darkness.")

    if persistent.spaceending:
        text _("Space Ending") color gui.selected_color
        text _("Nil never bothered us again. But... was it okay to leave her all alone?")
    if persistent.nilending:
        text _("Nil Ending") color gui.selected_color
        text _("I didn't go back for Space... would she forgive me?")
    if persistent.allclear:
        text _("True Beginning") color gui.selected_color
        text _("Nil, Space, and I were able to live together happily for all eternity.")

screen allmemorylist():

    if persistent.metspacememory:
        text _("Someone's here") color gui.selected_color
        text _("I met a girl in the void.")
    else:
        text _("(memory locked)") color gui.muted_color
    if persistent.loop1memory:
        text _("She's going to cry") color gui.selected_color
        text _("I wanted to stop her from crying.")
    else:
        text _("(memory locked)") color gui.muted_color
    if persistent.lostspacememory:
        text _("She's gone...") color gui.selected_color
        text _("When I opened my eyes, her light was gone.")
    else:
        text _("(memory locked)") color gui.muted_color

    if persistent.a_triedrewind:
        text _("Her demise") color gui.selected_color
        text _("Such a horrible thing happened to Space...! How can I change this?")
    else:
        text _("(memory locked)") color gui.muted_color
    if persistent.round1memory:
        text _("An ending") color gui.selected_color
        text _("Nil locked me in a loop after taking Space away....")
    else:
        text _("(memory locked)") color gui.muted_color
    if persistent.round2memory:
        text _("Another ending") color gui.selected_color
        text _("We fell asleep together... I lost her again.")
    else:
        text _("(memory locked)") color gui.muted_color
    if persistent.round3memory:
        text _("Again and again") color gui.selected_color
        text _("There was just nothing I could do for Space on my own.")
    else:
        text _("(memory locked)") color gui.muted_color

    if persistent.a_nilstory:
        text _("Nil's story") color gui.selected_color
        text _("I listened to what Nil had gone through.")
    else:
        text _("(memory locked)") color gui.muted_color
    if persistent.promisememory:
        text _("You promised") color gui.selected_color
        text _("I promised to find Nil first.")
    else:
        text _("(memory locked)") color gui.muted_color
    if persistent.a_firstkiss:
        text _("We kissed") color gui.selected_color
        text _("...and Space's light washed away all the darkness.")
    else:
        text _("(memory locked)") color gui.muted_color

    if persistent.spacememory:
        text _("Space Ending") color gui.selected_color
        text _("Nil never bothered us again. But... was it okay to leave her all alone?")
    else:
        text _("(ending locked)") color gui.muted_color
    if persistent.nilmemory:
        text _("Nil Ending") color gui.selected_color
        text _("I didn't go back for Space... would she forgive me?")
    else:
        text _("(ending locked)") color gui.muted_color

    if persistent.clearmemory:
        text _("True Beginning") color gui.selected_color
        text _("Nil, Space, and I were able to live together happily for all eternity.")
    else:
        text _("(ending locked)") color gui.muted_color

style memories_label_text:
    color "#fff"
style memories_frame:
    background Solid("#3365")
    xfill True
    xsize 800
    xalign .3
    yalign .5
style memories_button is gui_button:
    idle_background Solid("#3365")
    hover_background Solid("#FFF4")
style memories_text is help_text#:
    # xalign gui.default_text_xalign
    # text_align gui.default_text_xalign
