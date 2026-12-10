[app]
title = JARVIS de Martin
package.name = jarvismartin
package.domain = org.martin.jarvis
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy,plyer,pyjnius
orientation = portrait
fullscreen = 0
android.permissions = RECORD_AUDIO, INTERNET, CAMERA, FLASHLIGHT, ACCESS_WIFI_STATE, CHANGE_WIFI_STATE, WRITE_SETTINGS, FOREGROUND_SERVICE, POST_NOTIFICATIONS
android.api = 31
android.minapi = 24
android.ndk = 23b
android.sdk = 31
android.build_tools = 30.0.3
android.accept_sdk_license = True
p4a.branch = master
[buildozer]
log_level = 2
warn_on_root = 0
