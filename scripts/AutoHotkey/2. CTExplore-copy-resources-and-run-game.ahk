#Requires AutoHotkey v2.0

if !A_IsAdmin {
    try {
        Run('*RunAs "' A_ScriptFullPath '"')
    }
    ExitApp()
}

try {
    FileCopy(
        "C:\Users\ipetrash\Downloads\CT_Explore v1.4.zip-29-1-4-1714538134\CT_Explore v1.4\resources.bin",
        "C:\Program Files (x86)\Square Enix\Chrono Trigger Limited Edition\resources.bin",
        1, ; Перезаписать файл
    )
} catch as err {
    MsgBox("Не удалось скопировать файл: " err.Message)
}

Run(
    "C:\Program Files (x86)\Square Enix\Chrono Trigger Limited Edition\Chrono Trigger.exe",
    "C:\Program Files (x86)\Square Enix\Chrono Trigger Limited Edition",
)

; В игре пропустить заставки, выбрать Продолжить
if WinWait("ahk_exe Chrono Trigger.exe", , 15) {
    WinActivate()
} else {
    MsgBox("Окно игры не появилось!", "Ошибка", "Iconx")
    ExitApp()
}

Sleep(500)

; Переключаемся на SendEvent с удержанием клавиши 60 мс (чтобы игра точно увидела нажатие)
SendMode("Event")
SetKeyDelay(150, 60)

Send("{Enter 4}{Left}{Enter}")
