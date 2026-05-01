import time
from adafruit_macropad import MacroPad
from rainbowio import colorwheel

macropad = MacroPad()

text_lines = macropad.display_text()
text_lines[0].text = "Ben's Pad"

is_frame_1 = True
wack_count = 0

while True:
    event = macropad.keys.events.get()

    still_frame_1 = ""
    still_frame_2 = ""
    still_bonk_frame_1 = ""
    still_bonk_frame_2 = ""

    if wack_count < 1:
        still_frame_1 = "images/Good_Frame_1.bmp"
        still_frame_2 = "images/Good_Frame_2.bmp"
        still_bonk_frame_1 = "images/Good_Wack_Frame_1.bmp"
        still_bonk_frame_2 = "images/Good_Wack_Frame_2.bmp"
    elif wack_count < 2:
        still_frame_1 = "images/Okay_Frame_1.bmp"
        still_frame_2 = "images/Okay_Frame_2.bmp"
        still_bonk_frame_1 = "images/Okay_Wack_Frame_1.bmp"
        still_bonk_frame_2 = "images/Okay_Wack_Frame_2.bmp"
    elif wack_count < 3:
        still_frame_1 = "images/Bad_Frame_1.bmp"
        still_frame_2 = "images/Bad_Frame_2.bmp"
        still_bonk_frame_1 = "images/Bad_Wack_Frame_1.bmp"
        still_bonk_frame_2 = "images/Bad_Wack_Frame_2.bmp"
    else:
        still_frame_1 = "images/Dead_Frame_1.bmp"
        still_frame_2 = "images/Dead_Frame_2.bmp"
        still_bonk_frame_1 = "images/Dead_Wack_Frame_1.bmp"
        still_bonk_frame_2 = "images/Dead_Wack_Frame_2.bmp"

    if is_frame_1:
        macropad.display_image(still_frame_1)
    else:
        macropad.display_image(still_frame_2)

    if event and event.pressed:
        if event.key_number == 1:
            macropad.display_image(still_bonk_frame_1)
            time.sleep(0.4)

            macropad.display_image(still_bonk_frame_2)
            time.sleep(0.4)

            wack_count += 1
        if event.key_number == 0:
            wack_count = 0

    is_frame_1 = not is_frame_1
    time.sleep(0.4)
