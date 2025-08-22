def on_button_pressed_a():
    basic.show_icon(IconNames.HAPPY)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_icon(IconNames.SURPRISED)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_gesture_shake():
    basic.show_icon(IconNames.CONFUSED)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

basic.show_string("Hello! my name is smile bot")
basic.show_icon(IconNames.HEART)

def on_forever():
    basic.show_leds("""
        . . . . .
        . # . # .
        . . . . .
        # # # # #
        . . . . .
        """)
basic.forever(on_forever)
