input.onButtonPressed(Button.A, function () {
    basic.showIcon(IconNames.SmallSquare)
    record.startRecording(record.BlockingState.Blocking)
    basic.clearScreen()
})
input.onButtonPressed(Button.B, function () {
    basic.showIcon(IconNames.Triangle)
    record.playAudio(record.BlockingState.Blocking)
    basic.clearScreen()
})
