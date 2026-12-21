#Requires AutoHotkey v2.0

RunWait("C:\Users\ipetrash\PycharmProjects\ChronoTrigger-MaXVeeL-Fix\scripts\create_patch_ctp.py")

targetWin := "ahk_exe CTExplore.exe"
if !WinWait(targetWin, , 15) { ; Ждем до 15 секунд
    MsgBox("Окно приложения не появилось!")
    ExitApp()
}
WinActivate(targetWin)
WinWaitActive(targetWin)

; NOTE: Не работает MenuSelect(targetWin, , "Patch", "Open Patch")
Send("{Alt}")
Sleep(150)
Send("{Right 2}") ; Двойное нажатие вправо
Sleep(150)
Send("{Down}")
Sleep(100)
Send("{Enter}")

; Выбор файла в диалоге
; NOTE: #32770 - это системный класс всех стандартных диалоговых окон Windows (включая окна «Открыть», «Сохранить как», сообщения об ошибках и окна свойств)
if !WinWaitActive("ahk_class #32770", , 10) {
    MsgBox("Файловый диалог не открылся!")
    ExitApp()
}

Sleep(300)
SendText("patch.ctp")
Send("{Enter}")

; Подтверждение о том, что нужно переписать патчем
Sleep(100)
Send("{Enter}")

; Вызов сохранения
WinWaitActive(targetWin)
Sleep(500)
Send("^s")
Sleep(1000)
