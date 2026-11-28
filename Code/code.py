import board                                        # Haven't installed KMK files yet
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners.keypad import KeysScanner
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.RGB import RGB


keyboard = KMKKeyboard()

# --- PINOUT (From Schematic) ---
SWITCH_PINS = [                       # MX Switches
    board.GP0, board.GP1, board.GP2,  # S1, S2, S3
    board.GP3, board.GP4, board.GP5,  # S4, S5, S6
    board.GP6, board.GP7, board.GP8,  # S7, S8, S9
]

BTN1_PIN = board.GP26                 # E1 Switch
BTN2_PIN = board.GP29                 # E2 Switch

E1_PINS = (board.GP14, board.GP15)    # Potentiometer E1 (EC1A, EC1B)
E2_PINS = (board.GP27, board.GP28)    # Potentiometer E2 (EC2A, EC2B)

ARGB_PIN = board.GP9                  # U2 ARGB Ring
NUM_LEDS = 12                         # Update when ring attatched
# --- HARDWARE INIT ---
keyboard.matrix = KeysScanner(
    pins=SWITCH_PINS + [BTN1_PIN, BTN2_PIN],
    value_when_pressed=False,
    pull=True,
)

encoder_handler = EncoderHandler()
encoder_handler.pins = (
    (E1_PINS[0], E1_PINS[1], None, False),
    (E2_PINS[0], E2_PINS[1], None, False),
)
keyboard.modules.append(encoder_handler)

rgb = RGB(pixel_pin=ARGB_PIN, num_pixels=NUM_LEDS)      # Can add specific values later for colours
keyboard.extensions.append(rgb)

# --- EMPTY KEYMAPS ---
keyboard.keymap = [
    [
        KC.NO, KC.NO, KC.NO,  # S1, S2, S3
        KC.NO, KC.NO, KC.NO,  # S4, S5, S6
        KC.NO, KC.NO, KC.NO,  # S7, S8, S9
        KC.NO, KC.NO,         # BTN1, BTN2
    ]
]

encoder_handler.map = [
    (
        (KC.NO, KC.NO),       # E1 (Left, Right)
        (KC.NO, KC.NO),       # E2 (Left, Right)
    )
]

# KC.NO is No Opertation in KMK, can be replaced with KC.VOLU (volume up) but unsure which keys to map where.

if __name__ == '__main__':
    keyboard.go()
