import time
from adafruit_macropad import MacroPad
from rainbowio import colorwheel

macropad = MacroPad()

text_lines = macropad.display_text()
text_lines[0].text = "Ben's Pad"

is_frame_1 = True

tones = [196, 220, 246, 262, 294, 330, 349, 392, 440, 494, 523, 587]

is_mouse_x_axis = True
last_encoder_position = macropad.encoder

while True:
    event = macropad.keys.events.get()

    # KEYBOARD AND MOUSE
    if event and event.pressed:
        if event.key_number == 0:
            macropad.keyboard.send(macropad.Keycode.A)
        if event.key_number == 1:
            macropad.keyboard.press(macropad.Keycode.SHIFT, macropad.Keycode.B)
            macropad.keyboard.release_all()
        if event.key_number == 2:
            macropad.keyboard_layout.write("Ben was here")
        if event.key_number == 3:
            macropad.consumer_control.send(macropad.ConsumerControlCode.VOLUME_DECREMENT)

    macropad.encoder_switch_debounced.update()

    if macropad.encoder_switch_debounced.pressed:
        is_mouse_x_axis = not is_mouse_x_axis

    print(f"encoder: {macropad.encoder}, last: {last_encoder_position}")
    if macropad.encoder != last_encoder_position:
        delta = (macropad.encoder - last_encoder_position) * 10
        print(delta)

        if is_mouse_x_axis:
            macropad.mouse.move(x=delta)
        else:
            macropad.mouse.move(y=delta)

        last_encoder_position = macropad.encoder

    # # LIGHT UP LED
    if event and event.pressed:
        macropad.pixels[event.key_number] = colorwheel(int(255/12) * macropad.encoder)
        macropad.start_tone(tones[event.key_number])
    else:
        macropad.pixels.fill((0, 0, 0))
        macropad.stop_tone()

    # SHOW ANIMATION
    if event and event.pressed and event.key_number == 1:
        macropad.display_image("images/bonk/frame-1.bmp")
        time.sleep(0.4)
        macropad.display_image("images/bonk/frame-2.bmp")
        time.sleep(0.4)

    if is_frame_1:
        macropad.display_image("images/bob/frame-1.bmp")
        is_frame_1 = False
    else:
        macropad.display_image("images/bob/frame-2.bmp")
        is_frame_1 = True

    # SHOW METRICS
    if event and event.pressed:
        text_lines[1].text = f"{event.key_number}"

    text_lines[2].text = f"Encoder: {macropad.encoder}"
    text_lines[3].text = f"Switch: {macropad.encoder_switch}"

    text_lines.show()
    time.sleep(0.4)
