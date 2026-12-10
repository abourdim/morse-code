/**
 * micro:bit Morse firmware - BLUETOOTH VERSION (MakeCode, micro:bit V2)
 *
 * MicroPython on the micro:bit has no Bluetooth, so the app's BLE connection
 * needs a MakeCode program like this one.
 *
 * How to use:
 *  1. Open https://makecode.microbit.org -> New project -> switch to JavaScript.
 *  2. Extensions -> add "bluetooth" (accept removing "radio").
 *  3. Paste this whole file.
 *  4. Project Settings (gear) -> "No Pairing Required: Anyone can connect via Bluetooth".
 *  5. Download and drag the .hex onto the MICROBIT drive.
 *
 * Protocol (same as the app):
 *  - app -> micro:bit: one line of Morse, ending with a newline, e.g. "... --- ..."
 *      "."  short beep + small diamond
 *      "-"  long beep + big diamond
 *      " "  gap between letters,  "/"  gap between words
 *  - micro:bit -> app: button A sends ".", button B sends "-"
 */

const DOT_MS = 200
const DASH_MS = 600
const FREQ = 800

bluetooth.startUartService()
basic.showIcon(IconNames.Asleep)

bluetooth.onBluetoothConnected(function () {
    basic.showIcon(IconNames.Happy)
    basic.pause(500)
    basic.clearScreen()
})
bluetooth.onBluetoothDisconnected(function () {
    basic.showIcon(IconNames.Asleep)
})

function playSymbol(c: string) {
    if (c == ".") {
        basic.showIcon(IconNames.SmallDiamond, 0)
        music.ringTone(FREQ)
        basic.pause(DOT_MS)
        music.rest(1)
        basic.clearScreen()
        basic.pause(DOT_MS)
    } else if (c == "-") {
        basic.showIcon(IconNames.Diamond, 0)
        music.ringTone(FREQ)
        basic.pause(DASH_MS)
        music.rest(1)
        basic.clearScreen()
        basic.pause(DOT_MS)
    } else if (c == " ") {
        basic.pause(DASH_MS)
    } else if (c == "/") {
        basic.pause(DASH_MS * 2)
    }
    // other characters (like "HELLO") are ignored
}

const NL = serial.delimiters(Delimiters.NewLine)
bluetooth.onUartDataReceived(NL, function () {
    const line = bluetooth.uartReadUntil(NL)
    for (let i = 0; i < line.length; i++) {
        playSymbol(line.charAt(i))
    }
})

input.onButtonPressed(Button.A, function () {
    bluetooth.uartWriteString(".")
    basic.showIcon(IconNames.SmallDiamond, 0)
    basic.pause(150)
    basic.clearScreen()
})
input.onButtonPressed(Button.B, function () {
    bluetooth.uartWriteString("-")
    basic.showIcon(IconNames.Diamond, 0)
    basic.pause(150)
    basic.clearScreen()
})
