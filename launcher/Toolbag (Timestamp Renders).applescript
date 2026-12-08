set pluginPath to (POSIX path of (path to home folder)) & "Library/Application Support/Marmoset Toolbag 5/plugins/Timestamp Renders.py"
set binPath to "/Applications/Marmoset Toolbag 5/Marmoset Toolbag 5.app/Contents/MacOS/Marmoset Toolbag 5"
set isRunning to (do shell script "pgrep -f " & quoted form of binPath & " >/dev/null && echo yes || echo no")
if isRunning is "yes" then
	display dialog "Marmoset Toolbag is already running. Quit it first, then open this launcher again so the Timestamp Renders plugin can start with it." buttons {"OK"} default button "OK" with icon caution
	return
end if
do shell script "cd '/Applications/Marmoset Toolbag 5' && nohup " & quoted form of binPath & " " & quoted form of pluginPath & " >/dev/null 2>&1 &"
