def on_button_pressed_a():
    basic.show_icon(IconNames.SMALL_SQUARE)
    record.start_recording(record.BlockingState.BLOCKING)
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_icon(IconNames.TRIANGLE)
    record.play_audio(record.BlockingState.BLOCKING)
    basic.clear_screen()
input.on_button_pressed(Button.B, on_button_pressed_b)
