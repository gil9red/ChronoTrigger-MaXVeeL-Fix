#Requires AutoHotkey v2.0


targetFile := "C:\Users\ipetrash\Downloads\CT_Explore v1.4.zip-29-1-4-1714538134\CT_Explore v1.4\resources.bin"
if !FileExist(targetFile) {
    MsgBox("Отслеживаемый файл не найден:`n" targetFile, "Ошибка", "Iconx")
    ExitApp()
}

; Получаем время последнего изменения файла до запуска (формат YYYYMMDDHH24MISS)
timeBefore := FileGetTime(targetFile, "M")

Run("1. CTExplore-create-patch-and-apply.ahk", A_ScriptDir)

isChanged := false
startTime := A_TickCount

; Ожидаем изменения файла максимум 10 секунд (10000 мс)
while (A_TickCount - startTime < 10000) {
    Sleep(200)
    
    ; При перезаписи файл на мгновение исчезнет
    if (!FileExist(targetFile)) {
        continue
    }

    timeAfter := FileGetTime(targetFile, "M")
    if (timeAfter != "" && timeAfter != timeBefore) {
        isChanged := true
        break
    }
}

if (isChanged) {
    RunWait("2. CTExplore-copy-resources-and-run-game.ahk", A_ScriptDir)
    ExitApp()
}

; Прошло 10 секунд, но файл так и не изменился
MsgBox("Файл не был изменён за 10 секунд.", "Информация", "Iconi T5")
