screen gallerymenu():
    style_group "gallery_menu"
    frame xsize 600:
        yfill True
        xalign .5
        vbox:
            xfill True ypos 200
            spacing 2
            label _("Extras") xoffset 20
            textbutton _("Illustrations") action Jump("cgviewer") default_focus True
            if not renpy.variant("web"):
                if renpy.variant("pc"):
                    textbutton _("Concept Art") action Jump("conceptart") sensitive not persistent.nilending and not persistent.spaceending
                textbutton _("Photo Studio") action Jump("photostudio")

    button align (0,1.0):
        action [Stop("music", fadeout=1), Return()]
        style_prefix "return"
        keysym "button_alternate"
        hbox:
            xalign .5
            if GamepadExists():
                add "gp_o" yalign .5
            text _("Return")
    button align (1.0,1.0):
        action ShowMenu("preferences")
        style_prefix "return"
        keysym "help"
        hbox:
            xalign .5
            if GamepadExists():
                add "gp_tri" yalign .5
            text _("Menu")

style gallery_menu_frame:
    background Solid("#3365")

style gallery_menu_button is help_button:
    size_group "gallery_menu"
    xfill True
style gallery_menu_button_text is help_button_text:
    xalign .5

##new feature!!!
define photobg = [
    "cg wanderingb",
    "cg starsb",
    "cg cryingb",
    "cg relaxb",
    "bg light",
    "cg handholdsb",
    "bg hugs",
    "cg togetherb",
    "menubg1",
    "bg dire",
    "bg spotted",
    "bg seized",
    "cg nilkissb",
    "cg trueendb",
    "bg extra"
    ]

define photostars = [
    "stardust stars",
    "stardust rise1",
    "stardust rise3",
    "stardust drift",
    "stardust drift2",
    "stardust drift3"
    ]

image photo time4:
    "cg starsa"
    xpos 200

define charatime =[
    "photo time4",
    "photo time3",
    "photo time5",
    "photo time2",
    "photo time1",
    "photo time7",
    "photo time6",
    "photo time8",
    ]
define charaspace =[
    "photo space4",
    "photo space3",
    "photo space5",
    "photo space2",
    "photo space1",
    "cg cryinga",
    "photo space6",
    "photo space8",
    ]
define charanil =[
    "photo nil4",
    "photo nil3",
    "photo nil5",
    "photo nil2",
    "photo nil1",
    "photo nil7",
    "photo nil6",
    "photo nil8",
    ]

screen photostudio():
    
    key "hide_windows" action [ Hide("notify"), ToggleVariable("photomenu"), ToggleVariable("showmusicplayer")]

    default whichbg = 0
    default timepose = 0
    default spacepose = 0
    default nilpose = 0
    default whichstars = 0

    default showtime = True

    if persistent.spaceending or persistent.allclear:
        default showspace = True
    else:
        default showspace = False

    if not persistent.nilending:
        default showbg = True
        default showstars = True
    else:
        default showbg = False
        default showstars = False

    if persistent.nilending or persistent.allclear:
        default shownil = True
    else:
        default shownil = False

    if showbg:
        add photobg[whichbg]
    else:
        if persistent.spaceending:
            add "white"
        else:
            add "black"

    if showstars:
        add photostars[whichstars]

    if shownil:
        add charanil[nilpose]
    if showspace:
        add charaspace[spacepose]
    if showtime:
        add charatime[timepose]

    style_group "photo_menu"

    if photomenu:
        textbutton ">":
            action ToggleVariable("photomenu") xalign 1.0 xoffset -300
            keysym "help" activate_sound None

        frame:
            xsize 300 yfill True
            xalign 1.0
            has vbox
            spacing 2
            textbutton _("Background") style "photo_menu_check_button":
                action ToggleScreenVariable("showbg")
                sensitive not persistent.nilending

            if showbg:
                hbox:
                    spacing 0
                    button style "photo_menu_nav_button":
                        add "l_arrow"
                        if whichbg==0:
                            action SetScreenVariable("whichbg", len(photobg)-1)
                        else:
                            action SetScreenVariable("whichbg", whichbg-1)
                    frame style "photo_menu_num_frame":
                        text str(whichbg+1) + "/15" align (.5,.5)
                    button style "photo_menu_nav_button":
                        add "r_arrow"
                        if whichbg==len(photobg)-1:
                            action SetScreenVariable("whichbg", 0)
                        else:
                            action SetScreenVariable("whichbg", whichbg+1)

            # hbox:
                # style_prefix "radio"
            textbutton _("Stardust") style "photo_menu_check_button":
                action ToggleScreenVariable("showstars")
                sensitive not persistent.nilending
                # null width 10
                # textbutton _("ON") action SetScreenVariable("showstars", True) text_size 20 yalign .5 #sensitive not showstars
                # textbutton _("OFF") action SetScreenVariable("showstars", False) text_size 20 yalign .5 #sensitive showstars
            if showstars:
                hbox:
                    button style "photo_menu_nav_button":
                        add "l_arrow"
                        if whichstars==0:
                            action SetScreenVariable("whichstars", len(photostars)-1)
                        else:
                            action SetScreenVariable("whichstars", whichstars-1)
                    frame style "photo_menu_num_frame":
                        text str(whichstars+1) + "/6" align (.5,.5)
                    button style "photo_menu_nav_button":
                        add "r_arrow"
                        if whichstars==len(photostars)-1:
                            action SetScreenVariable("whichstars", 0)
                        else:
                            action SetScreenVariable("whichstars", whichstars+1)

            # label _("Characters")
            # vbox:
            textbutton _("Time") style "photo_menu_check_button":
                action ToggleScreenVariable("showtime")
            if showtime:
                hbox:
                    spacing 0
                    button style "photo_menu_nav_button":
                        add "l_arrow"
                        if timepose==0:
                            action SetScreenVariable("timepose", len(charatime)-1)
                        else:
                            action SetScreenVariable("timepose", timepose-1)
                    frame style "photo_menu_num_frame":
                        text str(timepose+1) + "/8" align (.5,.5)
                    button style "photo_menu_nav_button":
                        add "r_arrow"
                        if timepose==len(charatime)-1:
                            action SetScreenVariable("timepose", 0)
                        else:
                            action SetScreenVariable("timepose", timepose+1)
            textbutton _("Space") style "photo_menu_check_button":
                action ToggleScreenVariable("showspace")
                sensitive not persistent.nilending
            if showspace:
                hbox:
                    spacing 0
                    button style "photo_menu_nav_button":
                        add "l_arrow"
                        if spacepose==0:
                            action SetScreenVariable("spacepose", len(charaspace)-1)
                        else:
                            action SetScreenVariable("spacepose", spacepose-1)
                    frame style "photo_menu_num_frame":
                        text str(spacepose+1) + "/8" align (.5,.5)
                    button style "photo_menu_nav_button":
                        add "r_arrow"
                        if spacepose==len(charaspace)-1:
                            action SetScreenVariable("spacepose", 0)
                        else:
                            action SetScreenVariable("spacepose", spacepose+1)
            textbutton _("Nil") style "photo_menu_check_button":
                action ToggleScreenVariable("shownil")
                sensitive not persistent.spaceending
            if shownil:
                hbox:
                    spacing 0
                    button style "photo_menu_nav_button":
                        add "l_arrow"
                        if nilpose==0:
                            action SetScreenVariable("nilpose", len(charanil)-1)
                        else:
                            action SetScreenVariable("nilpose", nilpose-1)
                    frame style "photo_menu_num_frame":
                        text str(nilpose+1) + "/8" align (.5,.5)
                    button style "photo_menu_nav_button":
                        add "r_arrow"
                        if nilpose==len(charanil)-1:
                            action SetScreenVariable("nilpose", 0)
                        else:
                            action SetScreenVariable("nilpose", nilpose+1)

        button align (1.0,1.0):
            action [ Hide("notify"), SetVariable("photomenu", False), SetVariable("showmusicplayer", False), ShowTransient("takepic") ]
            style_prefix "return" xsize 300
            keysym "toggle_afm" activate_sound "music/takepic.wav"
            hbox:
                xalign .5
                if GamepadExists():
                    add "gp_sq" yalign .5
                text _("Take Photo")

    else:
        if showmusicplayer:
            textbutton "<":
                action ToggleVariable("photomenu") xalign 1.0
                keysym "help" activate_sound None

    if showmusicplayer:
        button align (0,1.0):
            action [Hide(transition=fade), Return()]
            style_prefix "return"
            keysym "button_alternate"
            hbox:
                xalign .5
                if GamepadExists():
                    add "gp_o" yalign .5
                text _("Return")

style photo_menu_frame is about_frame
style photo_menu_button is help_button
style photo_menu_nav_button is memories_button:
    # xysize (72,72)
    padding (0,0)
    activate_sound "music/nav1.wav"
style photo_menu_num_frame is photo_menu_frame:
    xsize 192 ysize 48
style photo_menu_check_button is check_button:
    xsize 288
style photo_menu_check_button_text is check_button_text:
    outlines [(2,"#000",0,0)]
style photo_menu_label_text is concept_text
style photo_menu_text is gui_text:
    outlines [(2,"#000",0,0)]

screen takepic():
    if renpy.variant("pc"):
        timer .1 action Screenshot()
        timer 1.0 action [ SetVariable("photomenu", True), SetVariable("showmusicplayer", True), Hide() ]
    else:
        dismiss action [ SetVariable("photomenu", True), SetVariable("showmusicplayer", True), Hide() ]

screen exitgallery():
    # imagebutton idle "gui/button/exitgal_idle.png" action MainMenu(confirm=False) align (.99,.02) at slowappear
    key "help" action ShowMenu("preferences")
    button align (0,1.0):
        action Jump("cgviewer_end")
        style_prefix "return"
        keysym "button_alternate"
        hbox:
            xalign .5
            if GamepadExists():
                add "gp_o" yalign .5
            text _("Return")
    button align (1.0,1.0):
        action Return()
        style_prefix "return"
        hbox:
            xalign .5
            if GamepadExists():
                add "gp_x" yalign .5
            text _("Next")

transform cuemusic_appear(delay):
    xalign 1.0 ypos 6
    alpha 0 xoffset 30
    pause delay
    easein .5 alpha 1.0 xoffset 0
    on hide:
        easein .5 alpha 0 xoffset 30

screen cuemusic(song, delay=0):

    zorder 100
    style_prefix "notify"

    if persistent.showmusiccues:
        frame at cuemusic_appear(delay):
            has hbox
            spacing 12
            add "gui/songnote.png" yalign .5
            text "[song!tq]" color "#fff"

    timer 3.0 action Hide('cuemusic')

define tracklist = [
    "<silence 10.0>",
    "music/title.ogg",
    "music/space.ogg",
    "music/nil.ogg",
    "music/happy_end.ogg",
    "music/time_battle.ogg",
    "music/space_battle.ogg",
    "music/nil_battle.ogg",
    "music/space_ft_eleanor_forte.ogg",
    "music/htwml_namiver.ogg"]

screen musicplayer():
    zorder 99
    default currentsong = 0
    style_group "music"

    if currentsong==9:
        key "toggle_skip" action [ SetScreenVariable("currentsong",0), Stop("music", fadeout=1) ]
    else:
        key "toggle_skip" action [ SetScreenVariable("currentsong",currentsong+1), Play("music", tracklist[currentsong+1], selected=False, loop=True) ]

    if currentsong==0:
        key "rollback" action [ SetScreenVariable("currentsong",9), Play("music", tracklist[9], selected=False, loop=True) ]
    elif currentsong==1:
        key "rollback" action [ SetScreenVariable("currentsong",0), Stop("music", fadeout=1) ]
    else:
        key "rollback" action [ SetScreenVariable("currentsong",currentsong-1), Play("music", tracklist[currentsong-1], selected=False, loop=True) ]

    if showmusicplayer:
        frame:
            # background Frame("gui/button/b_idle.png",20,20)
            # ysize 60
            xpadding 20
            align (.5,.98)
            has hbox
            yalign .5
            if GamepadExists():
                add "gp_l" yalign .5
            label _("Music:") yalign .5
            null width 10
            for c, i in enumerate(tracklist):
                if c==0:
                    pass
                else:
                    textbutton "[c]" action [ Play("music", i, selected=False, loop=True), SetScreenVariable("currentsong",c) ] keyboard_focus False
            # textbutton "1" action [ Play("music", "music/title.ogg", selected=False, loop=True), SetScreenVariable("currentsong",1) ]
            # textbutton "2" action [ Play("music", "music/space.ogg", selected=False, loop=True), SetScreenVariable("currentsong",2) ]
            # textbutton "3" action [ Play("music", "music/nil.ogg", selected=False, loop=True), SetScreenVariable("currentsong",3) ]
            # textbutton "4" action [ Play("music", "music/happy_end.ogg", selected=False, loop=True), SetScreenVariable("currentsong",4) ]
            # textbutton "5" action [ Play("music", "music/time_battle.ogg", selected=False, loop=True), SetScreenVariable("currentsong",5) ]
            # textbutton "6" action [ Play("music", "music/space_battle.ogg", selected=False, loop=True), SetScreenVariable("currentsong",6) ]
            # textbutton "7" action [ Play("music", "music/nil_battle.ogg", selected=False, loop=True), SetScreenVariable("currentsong",7) ]
            # textbutton "8" action [ Play("music", "music/space_ft_eleanor_forte.ogg", selected=False, loop=True), SetScreenVariable("currentsong",8) ]
            # textbutton "9" action [ Play("music", "music/htwml_namiver.ogg", selected=False, loop=True), SetScreenVariable("currentsong",9) ]
            textbutton _("OFF") action [ Stop("music", fadeout=1), SetScreenVariable("currentsong",0) ]:
                text_selected_hover_color gui.hover_color keyboard_focus False

            if GamepadExists():
                add "gp_r" yalign .5

        if currentsong>0:
            frame:
                background None
                align (0,.02)
                padding (40,10)
                xoffset -20
                # at smallcg
                has hbox
                # null width 20
                add "gui/songnote.png"

                style_prefix "music"

                if currentsong==1:
                    text _("Her Tears Were My Light")
                elif currentsong==2:
                    text _("Space")
                elif currentsong==3:
                    text _("Nil")
                elif currentsong==4:
                    text _("Together")
                ##BONUS TRACKS
                elif currentsong==5:
                    text _("Time's Battle Theme")
                elif currentsong==6:
                    text _("Space's Battle Theme")
                elif currentsong==7:
                    text _("Nil's Battle Theme")
                elif currentsong==8:
                    text _("Space (vocal version) feat. Eleanor Forte Lite")
                elif currentsong==9:
                    text _("Her Tears Were My Light feat. Eleanor Forte AI\n{size=-8}(by NomnomNami){/size}")
                    # text _("Space's Battle Theme (5th Anniversary GB Mix)")
                    # text _("Her Tears Were My Light (UTAU, Neko Kanochi English)")
style music_frame is about_frame
style music_label_text:
    outlines [(2,"#000", 0,0)]
style music_button_text:
    outlines [(2,"#000", 0,0)]
style music_text:
    outlines [(2,"#000", 0,0)]

screen conceptinfo(pic, wide=False):
    style_prefix "concept"
    zorder 99
    frame:
        if wide:
            xsize gui.widenote_xsize xalign .16
            background "#000a"
            at showcomment
        else:
            xsize gui.note_xsize
            at showsidecomment
        pos (20,80)
        has vbox
        spacing 8
        if pic=="welcome":
            label _("Author's Note") xalign gui.default_text_xalign
            text _("hello! welcome to the developer commentary~")
            text _("her tears were my light was originally made for a game jam in 2016. production only took one month! wow!")
            text _("since it's now 2022 as i'm writing this, i decided to reuse a lot of my notes from the art collection i released with the game back then.")
            text _("i don't remember my thoughts from so many years ago, so i'm glad i wrote them somewhere! hope you enjoy.")
        elif pic=="note1":
            label _("Production") xalign gui.default_text_xalign
            text _("i had a really solid idea of the story in my head before i started, so the script came together fast!")
            text _("the backgrounds were some of the first art to be finished. emmit likes painting space BGs, so i enlisted their help. i think they turned out way better than i would've done!")
            text _("i was originally thinking of doing the soundtrack myself... i got as far as the title theme before i ended up hiring a composer instead. i'm really glad i did!")
            text _("the version of that song ingame is LydianChord's arrangement. it was our first time working together, and led to many more collabs.")
        elif pic=="note2":
            label _("Illustrations") xalign gui.default_text_xalign
            text _("the CGs were built in layers so i'd be able to make the stars and characters move when i wanted. compositing them together felt very rewarding :)")
            text _("as soon as i sketched out the backstory scene, i knew i had to animate it!!")
            text _("i don't get a chance to animate very often, but clip studio came out with animation tools EXACTLY when i needed to start making that part, so i was happy to have the excuse.")
            text _("the dancing part took the longest, but that's what makes it the most satisfying i think.")

        elif pic=="time":
            label _("Time") xalign gui.default_text_xalign
            text _("i didn't keep my original design notes, but i remember thinking i wanted time to have an hourglass motif.")
            text _("i considered making her skin glassy so you could see sand inside her, but that would've been too complex for my liking...")
            text _("instead she's just a cute lavender.")
        elif pic=="space":
            label _("Space") xalign gui.default_text_xalign
            text _("space was really easy... i knew exactly what i wanted with her. billowy and light!")
            text _("initially i thought she would live on a literal bed in space, but stars are so much more romantic!")
            text _("space's colors are sunrise and daylight, while nil's are sunset and night. time is a mix of both!")
        elif pic=="nil":
            label _("Nil") xalign gui.default_text_xalign
            text _("nil is basically dark space. i thought her outfit should be weathered and more revealing to be like \"hey, notice me!!\"")
            text _("her hair is tied up with some of time's ribbons.")
            text _("nil is emptiness, so i wanted to show a big hole through her body. then i decided the others have one too (you only see them during the backstory though).")

        else:
            label _("Thanks for reading!") xalign gui.default_text_xalign
            text _("i want to thank the fans for all their support over the years.")
            text _("her tears were my light was originally a free game, so many of the translations were done by volunteers.")
            text _("for the steam release, i've been able to repay everyone who's work went into this. it's a really great feeling!")
            text _("so thank you all for enjoying my self-indulgent, embarrassingly sappy love story. see you in the next one!")
            text _("- nami")

style concept_frame is about_frame:
    padding (16,8)
style concept_label_text is gui_label_text:
    outlines [(2,"#000",0,0)]
style concept_text is help_text:
    outlines [(2,"#000",0,0)]
# screen ctc(arg=None):
#
#     zorder 100
#
#     if GamepadExists():
#         add "gp_x" xalign 0.82 yalign 0.98 at ctc_transform
#
# transform ctc_transform:
#     alpha 0
#     block:
#         easein .8 alpha 1.0
#         easeout .8 alpha .5
#         repeat

label gallery:
    $ quick_menu = False
    $ timepowers = False
    $ _game_menu_screen = "preferences"
    $ photomenu = False
    $ showmusicplayer = True
    stop music fadeout 2.0
    if persistent.nilending:
        scene black with dissolve
    elif persistent.spaceending:
        scene white with dissolve
    else:
        scene menubg1 with dissolve
    show screen musicplayer()
label gallery_menu:
    call screen gallerymenu()

    hide screen musicplayer
    scene black with dissolve
    return

label photostudio:
    $ photomenu = True
    $ renpy.block_rollback()
    call screen photostudio() with fade
    jump gallery_menu

label cgviewer:
    show screen exitgallery()
    $ renpy.block_rollback()

    scene cg stars with dissolve#with Fade(.5, 0.5, 1)
    pause

    if not persistent.nilending:
        scene cg crying with dissolve#with Fade(.5, 0.5, 1)
        pause
        scene cg relax with dissolve#with Fade(.5, 0.5, 1)
        pause
        scene cg wandering with dissolve#with Fade(.5, 0.5, 1)
        pause

        scene cg handholds with dissolve#with Fade(.5, 0.5, 1)
        pause
        scene cg together with dissolve#with Fade(.5, .05, 1)
        pause

        scene bg hug
        show cg hug
        with dissolve#with Fade(.5, 0.5, 1)
        pause
        show cg hugb with dissolve
        pause
        show cg question with dissolve
        pause
        show cg question1 with dissolve
        pause
        show cg question2 with dissolve
        pause

        scene cg spacekiss with dissolve#with Fade(.5, 0.5, 1)
        pause
        scene cg spaceend with dissolve#with Fade(.5, 0.5, 1)
        pause

    if not persistent.spaceending:
        scene cg consume with dissolve#with Fade(.5, 0.5, 1)
        pause

        scene bg seized
        show cg seizeda
        with dissolve#with Fade(.5, 0.5, 1)
        pause
        scene black
        show cg seizedb
        with dissolve
        pause

        scene black
        show cg origin at truecenter
        with dissolve#with Fade(.5, 0.5, 1)
        pause
        scene white
        show cg origin2 at truecenter
        with dissolve
        pause
        show cg origin3 at truecenter
        show origin3:
            xalign .95
            yalign 0
        with dissolve
        pause
        hide origin3
        show cg origin4
        with dissolve
        pause
        scene black
        show cg dance00111 at truecenter
        with dissolve
        show origin5:
            xalign .45 yalign .5 alpha 0
            easein 2.5 xalign .24 alpha 1.0
        pause 1
        show cg dance
        pause
        show cg origin7
        hide origin5
        with dissolve
        pause
        show origin7 with dissolve
        pause

        scene cg nilend with dissolve#with Fade(.5, 0.5, 1)
        pause

    if persistent.allclear:
        scene black
        show cg nilkiss
        with dissolve#with Fade(.5, 0.5, 1)
        pause

        scene cg trueend with dissolve#with Fade(.5, 0.5, 1)
        pause

label cgviewer_end:
    hide screen exitgallery
    hide screen conceptinfo
    if persistent.nilending:
        scene black with dissolve
    elif persistent.spaceending:
        scene white with dissolve
    else:
        scene menubg1 with dissolve
    jump gallery_menu

label conceptart:
    show screen exitgallery()
    $ renpy.block_rollback()
    scene gal concept1 with dissolve
    show screen conceptinfo("welcome", wide=True)
    pause
    hide screen conceptinfo with Dissolve(.3)
    scene gal concept2 with dissolve
    show screen conceptinfo("note1", wide=True)
    pause
    hide screen conceptinfo with Dissolve(.3)
    scene gal concept3 with dissolve
    show screen conceptinfo("note2", wide=True)
    pause
    hide screen conceptinfo with Dissolve(.3)

    scene cg starsb
    show gal design1:
        xalign .9
    with dissolve
    show screen conceptinfo("time")
    pause
    hide screen conceptinfo with Dissolve(.3)

    scene cg cryingb
    show gal design2:
        xalign .9
    with dissolve
    show screen conceptinfo("space")
    pause
    hide screen conceptinfo with Dissolve(.3)

    scene bg spotted
    show gal design3:
        xalign .9
    with dissolve
    show screen conceptinfo("nil")
    pause
    hide screen conceptinfo with Dissolve(.3)
    # scene gal extra1 with dissolve
    scene cg trueendb with dissolve
    show screen conceptinfo("end", wide=True)
    pause
    hide screen conceptinfo with Dissolve(.3)
    #fade instead

    jump cgviewer_end
