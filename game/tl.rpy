
define all_translations = [ (None, None, "{font=tl/None/Mitr-Regular.ttf}{size=32}English{/size}{/font}"),
    ("esla", "José Jil Tudela, Gabriel Fiallegas Medina", "{font=tl/None/Mitr-Regular.ttf}{size=32}Español (LATAM){/size}{/font}"),
    ("ess", "Gabriel Fiallegas Medina\n(Basajaun Games)", "{font=tl/None/Mitr-Regular.ttf}{size=32}Español (ES){/size}{/font}"),
    ("fr", "LaChouette", "{font=tl/None/Mitr-Regular.ttf}{size=32}Français{/size}{/font}"),
    ("german", "Lisa Wollesen\nAntonio Moss", "{font=tl/None/Mitr-Regular.ttf}{size=32}Deutsch{/size}{/font}"),
    ("ptbr", "Fah Braccini", "{font=tl/None/Mitr-Regular.ttf}{size=32}Português (BR){/size}{/font}"),
    ("ptpt", "Raquel Espada", "{font=tl/None/Mitr-Regular.ttf}{size=32}Português (EU){/size}{/font}"),
    ("pl", "Nika Klag", "{font=tl/None/Mitr-Regular.ttf}{size=32}Polski{/size}{/font}"),
    ("italian", "Robin O. Longobardi Zingerelli", "{font=tl/None/Mitr-Regular.ttf}{size=32}Italiano{/size}{/font}"),
    ("rus", "tinenmi (Tuna Std.), River, Zweelee", "{font=tl/rus/ComicJensFreePro-Regular.ttf}{size=34}Pусский{/size}{/font}"),
    ("ukr", "storyteller613", "{font=tl/rus/ComicJensFreePro-Regular.ttf}{size=34}Українська{/size}{/font}"),
    ("tur", "hasanh, kivi", "{font=tl/None/Mitr-Regular.ttf}{size=32}Türkçe{/size}{/font}"),
    ("heb", "Blawnode", "gui/button/hebrew_%s.png"),
    ###("heb", "Blawnode", "{font=tl/heb/VarelaRound-Regular.ttf}{size=32}עברית"),
    ("chs", "HomYvan, Yuriatelier", "{font=tl/chs/DroidSansFallbackFull.ttf}{size=36}简体中文{/size}{/font}"),
    ("cht", "HomYvan, LydianChord   校對：Sikv", "{font=tl/chs/DroidSansFallbackFull.ttf}{size=36}繁體中文{/size}{/font}"),
    ("kor", "KyleHeren", "{font=tl/kor/dovemayo_bold.otf}{size=36}한국어{/size}{/font}"),
    ("jp", "Yuki Yoshida", "{font=tl/jp/ResourceHanRoundedJP-Medium.ttf}{size=32}日本語{/size}{/font}"),
    ("vn", "minhvipkk", "{font=tl/None/Mitr-Regular.ttf}{size=32}Tiếng Việt{/size}{/font}"),
    ("th", "ProtoFriend", "{font=tl/th/Cloud-Bold.otf}{size=36}ภาษาไทย{/size}{/font}"),
    ("cs", "Ella", "{font=tl/None/Mitr-Regular.ttf}{size=32}Čeština{/size}{/font}"),
    ("dut", "Demi", "{font=tl/None/Mitr-Regular.ttf}{size=32}Nederlands{/size}{/font}"),
    ("hu", "Diemond", "{font=tl/None/Mitr-Regular.ttf}{size=32}Magyar{/size}{/font}"),
    ("eus", "Gabriel Fiallegas Medina\n(Basajaun Games)", "{font=tl/None/Mitr-Regular.ttf}{size=32}Euskara{/size}{/font}"),
    ("malay", "Nora Park", "{font=tl/None/Mitr-Regular.ttf}{size=32}Bahasa Melayu{/size}{/font}"),
    ("indonesian", "Aryo Keren", "{font=tl/None/Mitr-Regular.ttf}{size=32}Bahasa Indonesia{/size}{/font}"),
    ]
    # ("sv", "", "{font=tl/None/Mitr-Regular.ttf}{size=32}svenska{/size}{/font}"),

init python:
    def get_translatorname():
        for i in all_translations:
            if preferences.language==i[0]:
                return i[1]
        return ""

    def check_titleloc():
        if preferences.language is None:
            return False
        if preferences.language=="jp":
            return False
        if preferences.language=="fr":
            return False
        if preferences.language=="ptpt":
            return False
        if preferences.language=="german":
            return False
        if preferences.language=="italian":
            return False
        if preferences.language=="dut":
            return False

        return True

    def check_dys():

        if preferences.language=="kor":
            return False
        if preferences.language=="chs" or preferences.language=="cht":
            return False
        if preferences.language=="jp":
            return False
        if preferences.language=="rus":
            return False
        if preferences.language=="ukr":
            return False
        if preferences.language=="heb":
            return False

        return True

transform showcredits:
    subpixel True
    on show:
        alpha 0 xoffset -20
        easein .75 alpha 1.0 xoffset 0
    on hide:
        alpha 1.0 xoffset 0
        easein .5 alpha 0 xoffset 20
image credit1a = Text(_("Story and Art by NomnomNami"), xpos=100, yalign=.1, outlines=[(2,"#000",0,0)])
image credit1b = Text(_("Cosmic Backgrounds by Emmit"), xpos=110, yalign=.2, outlines=[(2,"#000",0,0)])
image credit1c = Text(_("Music by Alex Huang (LydianChord)"), xpos=120, yalign=.3, outlines=[(2,"#000",0,0)])
image credit1d = Text(_("Translation by "), xpos=130, yalign=.4, outlines=[(2,"#000",0,0)])
image credit2 = Text(_("Supported by Patrons"), xalign=.1, yalign=.1, outlines=[(2,"#000",0,0)])
image credit3 = Text(_("Thanks for playing!"), xalign=.1, yalign=.1, outlines=[(2,"#000",0,0)])

screen language():

    tag menu

    use game_menu(_("Language"), scroll="viewport"):

        frame:
            # background Solid("#3365")
            style_group "langset"
            vbox:
                spacing 10
                label _("Language")
                hbox:
                    spacing 8
                    box_wrap True
                    box_wrap_spacing 8
                    for c, i in enumerate(all_translations):

                        if i[0]=="heb":
                            imagebutton auto i[2]:
                                action Language(i[0]) activate_sound "music/fileaction.wav"
                        else:
                            textbutton i[2]:
                                action Language(i[0]) activate_sound "music/fileaction.wav"
                                if c==0:
                                    default_focus True


screen langset():
    modal True
    add "black"

    default lang = None

    frame:
        xsize 1000
        xalign .5
        yalign .2
        style_group "langset"
        has vbox
        label _("Language")
        null height 10
        hbox:
            box_wrap True
            box_wrap_spacing 20
            spacing 20
            for i in all_translations:
                if i[0]=="heb":
                    imagebutton auto i[2] action SetScreenVariable("lang", i[0])
                else:
                    textbutton i[2] action SetScreenVariable("lang", i[0])

    textbutton _("OK") align (1.0,.94) action [ Language(lang), Return() ] keysym "game_menu" style "language_confirm_button"

style language_confirm_button:
    xsize 400
    padding (40,10,100,6)
    activate_sound "music/fileaction.wav"

style language_confirm_button_text:
    font "tl/None/Mitr-Regular.ttf"
    size 40
    bold True

style langset_button:
    foreground "gui/button/radio_[prefix_]foreground.png"
    idle_background Solid("#3365")
    hover_background Solid("#BBF3")
    activate_sound "music/choice.wav"
    # xminimum 260
    yminimum 80#60
    padding (22, 4, 22, 4)
style langset_button_text is radio_button_text
style langset_label_text:
    color "#fff"

screen newprompts():
    text _("Are you sure you want to delete this save point?")
    text _("Are you sure you want to overwrite this save point?")
    text _("The current timeline will be abandoned.\nAre you sure you want to warp?")
    text _("Are you sure you want to reset the timeline?")
    #achievement
    text _("Time Traveler")
    text _("Rewound and changed the future.")
